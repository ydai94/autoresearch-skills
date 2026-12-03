"""Literature search helper (stdlib only). Shared by research-ideation, experiment-unstuck, paper-polish, paper-analyzer.

Sources:
  1. Hugging Face paper search  (no key; ~120 hits/query with abstract, upvotes, GitHub repo + stars; ML/AI papers only)
  2. Semantic Scholar (S2)      (env S2_API_KEY; all fields of study; venue, citation counts, citation graph)
       s2_search      relevance search, <=100/page, filters year / venue / fieldsOfStudy
       s2_bulk        boolean query, sort by citationCount or publicationDate, <=1000/page, minCitationCount
       s2_citations   papers citing a seed (forward snowball);  s2_references  papers a seed cites
       s2_batch       venue + citations for up to 500 arXiv ids in one call
     Tested 2026-10-26: key accepted (a fake key gets 403), but ~50 % of keyed calls return 429 even 15 s apart,
     so every S2 call retries up to 8 times with backoff, and a host-wide daily counter stops at S2_DAILY_MAX (900).
  3. arXiv export API           (1 request / 3 s, ONE connection at a time -> host-wide lock below; newest-first gaps)
  4. OpenReview api2 search     (venue / decision string: accepted, rejected, workshop, DBLP 'CoRR' = arXiv only)

Every live call goes through a disk cache (LIT_CACHE dir, default ./lit_cache) and a host-wide rate lock
(/tmp/lit_rate_<source>.lock), so parallel sub-agents on the same machine share one queue per source.
Load from a kernel (path from host.skills.read('research-ideation','scripts/paper_search.py') written to the workspace):
    import importlib.util; spec = importlib.util.spec_from_file_location('ps', PATH); ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
    recs = ps.build_corpus(["streaming video KV cache", ...], out="corpus.jsonl")   # HF + S2 (if keyed) + newest arXiv
    hits = ps.search_corpus("corpus.jsonl", "delta rule caption memory", k=20)      # offline BM25
    ps.s2_bulk("reservoir sampling | cache replacement", sort="citationCount:desc", fields_of_study="Computer Science,Mathematics")
    ps.s2_citations("ARXIV:2401.01234", query="streaming")                          # who built on / attacked this paper
    ps.annotate_venues(recs[:40])                                                    # OpenReview + S2 quality fields
Records share one shape: id (arXiv id if known, else 'S2:<paperId>'), title, abstract, date, source, + optional
s2_id, s2_venue, year, citations, influential, doi, url.
CLI: python paper_search.py corpus queries.txt corpus.jsonl | find corpus.jsonl "query" | venue "title"
     | s2 "query" | s2bulk "query" [sort] | cites ARXIV:id | refs ARXIV:id
"""
import json, os, re, time, math, hashlib, fcntl, sys, difflib
import urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET

CACHE = os.environ.get("LIT_CACHE", "./lit_cache")
SPACING = {"hf": 1.0, "arxiv": 3.5, "openreview": 1.0, "s2": 1.1}
BACKOFF = {"s2": [2, 4, 8, 15, 20, 30, 45, 60]}          # S2 429s are frequent but short-lived
BACKOFF_DEFAULT = [10, 30, 60, 90]
S2_BASE = "https://api.semanticscholar.org/graph/v1"
S2_DAILY_MAX = int(os.environ.get("S2_DAILY_MAX", "900"))
S2_FIELDS = "title,abstract,year,venue,publicationDate,citationCount,influentialCitationCount,externalIds,url"
UA = {"User-Agent": "research-ideation-lit-search/1.0"}

def _cache_path(src, key):
    os.makedirs(os.path.join(CACHE, src), exist_ok=True)
    return os.path.join(CACHE, src, hashlib.sha1(key.encode()).hexdigest()[:20] + ".json")

def _rate(src):
    """Host-wide spacing between calls to one source (works across processes/sub-agents on one machine)."""
    lock = f"/tmp/lit_rate_{src}.lock"
    fh = open(lock, "a+")
    fcntl.flock(fh, fcntl.LOCK_EX)
    fh.seek(0); txt = fh.read().strip()
    last = float(txt) if txt else 0.0
    wait = SPACING[src] - (time.time() - last)
    if wait > 0:
        time.sleep(wait)
    return fh  # caller releases after the request (keeps 'one connection at a time' for arXiv)

def _release(fh):
    fh.seek(0); fh.truncate(); fh.write(str(time.time())); fh.flush()
    fcntl.flock(fh, fcntl.LOCK_UN); fh.close()

def _s2_budget(n=1):
    """Host-wide count of live S2 attempts today; False once S2_DAILY_MAX is reached."""
    fn = f"/tmp/lit_s2_count_{time.strftime('%Y%m%d')}"
    fh = open(fn, "a+"); fcntl.flock(fh, fcntl.LOCK_EX)
    fh.seek(0); txt = fh.read().strip(); c = int(txt) if txt else 0
    ok = c + n <= S2_DAILY_MAX
    if ok:
        fh.seek(0); fh.truncate(); fh.write(str(c + n)); fh.flush()
    fcntl.flock(fh, fcntl.LOCK_UN); fh.close()
    return ok

def s2_calls_today():
    fn = f"/tmp/lit_s2_count_{time.strftime('%Y%m%d')}"
    return int(open(fn).read().strip() or 0) if os.path.exists(fn) else 0

def _get(src, url, data=None, headers=None, key=None, tries=None):
    key = key or (url + (json.dumps(data) if data else ""))
    cp = _cache_path(src, key)
    if os.path.exists(cp):
        return json.load(open(cp))["body"]
    h = dict(UA); h.update(headers or {})
    backoff = BACKOFF.get(src, BACKOFF_DEFAULT)
    tries = tries or len(backoff)
    body, err = None, None
    for i in range(tries):
        if src == "s2" and not _s2_budget():
            err = f"S2 daily cap {S2_DAILY_MAX} reached"; break
        fh = _rate(src)
        try:
            req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=h)
            if data: req.add_header("Content-Type", "application/json")
            with urllib.request.urlopen(req, timeout=40) as r:
                body = r.read().decode("utf-8", "replace")
            _release(fh); break
        except urllib.error.HTTPError as e:
            _release(fh); err = f"HTTP {e.code}"
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(backoff[min(i, len(backoff) - 1)]); continue
            break
        except Exception as e:
            _release(fh); err = type(e).__name__; time.sleep(5)
    if body is None:
        _log({"src": src, "url": url, "error": err})
        return None
    json.dump({"url": url, "t": time.time(), "body": body}, open(cp, "w"))
    return body

def _log(rec):
    os.makedirs(CACHE, exist_ok=True)
    rec.setdefault("date", time.strftime("%Y-%m-%d %H:%M"))
    with open(os.path.join(CACHE, "search_log.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")

def _norm(t):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", (t or "").lower())).strip()

# ---------------- sources ----------------
def hf_search(q):
    body = _get("hf", "https://huggingface.co/api/papers/search?q=" + urllib.parse.quote(q))
    out = []
    for x in (json.loads(body) if body else []):
        p = x.get("paper", x)
        out.append({"id": p.get("id"), "title": re.sub(r"\s+", " ", p.get("title") or x.get("title") or ""),
                    "abstract": re.sub(r"\s+", " ", p.get("summary") or ""), "date": (p.get("publishedAt") or "")[:10],
                    "hf_upvotes": p.get("upvotes"), "github": p.get("githubRepo"), "github_stars": p.get("githubStars"),
                    "source": "hf"})
    _log({"src": "hf", "query": q, "hits": len(out)})
    return out

_A = "{http://www.w3.org/2005/Atom}"
def _parse_arxiv(body):
    out = []
    if not body: return out
    for e in ET.fromstring(body).findall(_A + "entry"):
        aid = (e.findtext(_A + "id") or "").rsplit("/abs/", 1)[-1]
        aid = re.sub(r"v\d+$", "", aid)
        out.append({"id": aid, "title": re.sub(r"\s+", " ", e.findtext(_A + "title") or ""),
                    "abstract": re.sub(r"\s+", " ", e.findtext(_A + "summary") or ""),
                    "date": (e.findtext(_A + "published") or "")[:10], "source": "arxiv"})
    return out

def arxiv_search(q, max_results=50, sort="submittedDate"):
    """q: plain words -> AND of all: terms (phrase queries with abs:"..." AND ... return 0 hits)."""
    terms = "+AND+".join("all:" + urllib.parse.quote(w) for w in q.split())
    url = (f"https://export.arxiv.org/api/query?search_query={terms}&sortBy={sort}"
           f"&sortOrder=descending&max_results={max_results}")
    out = _parse_arxiv(_get("arxiv", url))
    _log({"src": "arxiv", "query": q, "hits": len(out)})
    return out

def arxiv_by_ids(ids):
    out = []
    for i in range(0, len(ids), 100):
        url = "https://export.arxiv.org/api/query?id_list=" + ",".join(ids[i:i + 100]) + "&max_results=100"
        out += _parse_arxiv(_get("arxiv", url))
    return out

def openreview_venue(title):
    """Return list of {venue, venueid, status} for OpenReview/DBLP notes whose title matches."""
    url = ("https://api2.openreview.net/notes/search?type=terms&content=all&source=forum&limit=8&term="
           + urllib.parse.quote(title[:200]))
    body = _get("openreview", url)
    out = []
    for n in (json.loads(body).get("notes", []) if body else []):
        c = n.get("content", {}); g = lambda k: (c.get(k) or {}).get("value")
        if difflib.SequenceMatcher(None, _norm(g("title")), _norm(title)).ratio() < 0.9:
            continue
        out.append({"venue": g("venue"), "venueid": g("venueid"), "status": classify_venue(g("venue"), g("venueid"))})
    return out

def classify_venue(venue, venueid):
    v, vid = (venue or ""), (venueid or "")
    if "Rejected" in vid or "Desk_Rejected" in vid: return "rejected"
    if "Withdrawn" in vid: return "withdrawn"
    if "/Workshop/" in vid or "workshop" in v.lower(): return "workshop"
    if re.search(r"submi|under review|preprint", v, re.I): return "under_review"   # 'Submitted to ICLR 2026', 'ICLR 2027 Conference Submission'
    if re.match(r"CoRR", v): return "arxiv_only"
    if v: return "accepted"
    return "unknown"

def _s2_headers():
    k = os.environ.get("S2_API_KEY")
    return {"x-api-key": k} if k else None

def _s2_rec(p):
    """S2 paper -> shared record shape. id = arXiv id when S2 knows it, else 'S2:<paperId>'."""
    ext = p.get("externalIds") or {}
    aid = ext.get("ArXiv")
    return {"id": aid or ("S2:" + p["paperId"] if p.get("paperId") else None),
            "title": re.sub(r"\s+", " ", p.get("title") or ""), "abstract": re.sub(r"\s+", " ", p.get("abstract") or ""),
            "date": p.get("publicationDate") or (str(p["year"]) if p.get("year") else ""), "year": p.get("year"),
            "s2_id": p.get("paperId"), "s2_venue": p.get("venue"), "citations": p.get("citationCount"),
            "influential": p.get("influentialCitationCount"), "doi": ext.get("DOI"), "url": p.get("url"),
            "source": "s2"}

S2_FOS = {"Computer Science", "Medicine", "Chemistry", "Biology", "Materials Science", "Physics", "Geology", "Psychology", "Art",
           "History", "Geography", "Sociology", "Business", "Political Science", "Economics", "Philosophy", "Mathematics",
           "Engineering", "Environmental Science", "Agricultural and Food Sciences", "Education", "Law", "Linguistics"}

def _check_fos(fos):
    """S2 silently returns 0 hits for an unknown field name (e.g. 'Neuroscience' -> use 'Biology,Psychology')."""
    bad = [f for f in (fos or "").split(",") if f.strip() and f.strip() not in S2_FOS]
    if bad: raise ValueError(f"unknown S2 fieldsOfStudy {bad}; valid: {sorted(S2_FOS)}")

def _s2_params(**kw):
    return urllib.parse.urlencode({k: v for k, v in kw.items() if v not in (None, "")})

def s2_search(q, limit=100, year=None, venue=None, fields_of_study=None, offset=0):
    """Relevance-ranked search (plain words; no boolean syntax). year: '2025-' / '2019-2022'.
    venue: comma list ('ACL,EMNLP'). fields_of_study: comma list from S2_FOS ('Computer Science,Biology,Psychology'); neuroscience = 'Biology,Psychology'."""
    _check_fos(fields_of_study)
    h = _s2_headers()
    if not h: return []
    url = f"{S2_BASE}/paper/search?" + _s2_params(query=q, limit=min(limit, 100), offset=offset, year=year, venue=venue,
                                                    fieldsOfStudy=fields_of_study, fields=S2_FIELDS)
    body = _get("s2", url, headers=h)
    out = [_s2_rec(p) for p in (json.loads(body).get("data") or [] if body else [])]
    _log({"src": "s2", "query": q, "hits": len(out), "failed": body is None})
    return out

def s2_bulk(q, sort=None, year=None, venue=None, fields_of_study=None, min_citations=None, max_records=1000,
            publication_types=None):
    """Bulk search: boolean query ('+a +b', 'a | b', '"exact phrase"', '-x'), no relevance ranking.
    sort: 'citationCount:desc' (exemplars, seminal work) or 'publicationDate:desc' (newest). Up to 1000/page."""
    _check_fos(fields_of_study)
    h = _s2_headers()
    if not h: return []
    out, token = [], None
    while len(out) < max_records:
        url = f"{S2_BASE}/paper/search/bulk?" + _s2_params(query=q, sort=sort, year=year, venue=venue,
              fieldsOfStudy=fields_of_study, minCitationCount=min_citations, publicationTypes=publication_types,
              fields=S2_FIELDS, token=token)
        body = _get("s2", url, headers=h)
        if not body: break
        d = json.loads(body)
        out += [_s2_rec(p) for p in d.get("data") or []]
        token = d.get("token")
        if not token: break
    _log({"src": "s2bulk", "query": q, "sort": sort, "hits": len(out)})
    return out[:max_records]

def _s2_edges(pid, kind, limit, query):
    h = _s2_headers()
    if not h: return []
    key = "citingPaper" if kind == "citations" else "citedPaper"
    out, offset = [], 0
    while len(out) < limit:
        n = min(1000, limit - len(out))
        url = (f"{S2_BASE}/paper/{urllib.parse.quote(pid, safe=':')}/{kind}?"
               + _s2_params(fields="contexts,isInfluential," + S2_FIELDS, limit=n, offset=offset))
        body = _get("s2", url, headers=h)
        if not body: break
        d = json.loads(body); rows = d.get("data") or []
        for x in rows:
            p = x.get(key) or {}
            if not p.get("paperId"): continue
            r = _s2_rec(p); r["edge_influential"] = x.get("isInfluential")
            r["contexts"] = (x.get("contexts") or [])[:3]   # sentences where the citation appears
            out.append(r)
        if d.get("next") is None or not rows: break
        offset = d["next"]
    if query:   # keep only edges about the query (BM25 over title+abstract+contexts), best first
        for r in out: r["_text"] = " ".join(r.get("contexts") or [])
        out = [dict(r) for r in search_corpus([dict(r, abstract=r["abstract"] + " " + r["_text"]) for r in out],
                                              query, k=len(out))]
        for r in out: r.pop("_text", None)
    _log({"src": "s2" + kind, "paper": pid, "hits": len(out)})
    return out

def s2_citations(pid, limit=1000, query=None):
    """Papers that cite pid ('ARXIV:2401.01234', 'DOI:...', or an S2 paperId). query filters/ranks them."""
    return _s2_edges(pid, "citations", limit, query)

def s2_references(pid, limit=1000, query=None):
    """Papers that pid cites."""
    return _s2_edges(pid, "references", limit, query)

def s2_paper(pid):
    h = _s2_headers()
    if not h: return None
    body = _get("s2", f"{S2_BASE}/paper/{urllib.parse.quote(pid, safe=':')}?fields={S2_FIELDS}", headers=h)
    return _s2_rec(json.loads(body)) if body else None

def s2_batch(arxiv_ids):
    h = _s2_headers()
    if not h: return {}
    out = {}
    for i in range(0, len(arxiv_ids), 500):
        ids = ["ARXIV:" + a for a in arxiv_ids[i:i + 500]]
        body = _get("s2", f"{S2_BASE}/paper/batch?fields=venue,year,citationCount,influentialCitationCount,externalIds",
                    data={"ids": ids}, headers=h)
        for a, r in zip(arxiv_ids[i:i + 500], json.loads(body) if body else []):
            if r: out[a] = {"s2_venue": r.get("venue"), "citations": r.get("citationCount"),
                            "influential": r.get("influentialCitationCount")}
    return out

# ---------------- corpus ----------------
def build_corpus(queries, out="corpus.jsonl", arxiv_recent=True, s2=True, s2_year=None, s2_fields_of_study=None,
                 existing=None):
    """HF search for every query, + S2 relevance search (if S2_API_KEY; adds non-arXiv venue papers and other fields),
    + newest-first arXiv (if arxiv_recent). Dedup by id, then by normalised title; S2 fills venue/citations of HF hits."""
    recs = {}
    if existing and os.path.exists(existing):
        for l in open(existing): r = json.loads(l); recs[r["id"]] = r
    by_title = {_norm(r.get("title")): k for k, r in recs.items()}
    def add(r, q):
        if not r.get("id"): return
        k = r["id"] if r["id"] in recs else by_title.get(_norm(r.get("title")))
        if k:
            old = recs[k]
            for f, v in r.items():
                if v not in (None, "", []) and old.get(f) in (None, "", []): old[f] = v
            if q not in old.setdefault("queries", []): old["queries"].append(q)
            return
        r["queries"] = [q]; recs[r["id"]] = r; by_title[_norm(r.get("title"))] = r["id"]
    use_s2 = s2 and _s2_headers() is not None
    for q in queries:
        for r in hf_search(q): add(r, q)
        if use_s2:
            for r in s2_search(q, limit=100, year=s2_year, fields_of_study=s2_fields_of_study): add(r, q)
        if arxiv_recent:  # HF lags / misses some papers; newest-first arXiv catches the last weeks
            for r in arxiv_search(q, max_results=25): add(r, q)
    with open(out, "w") as f:
        for r in recs.values(): f.write(json.dumps(r) + "\n")
    return list(recs.values())

def _tok(s):
    return [w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 2]

def search_corpus(corpus, query, k=20, since=None):
    """Offline BM25 over title+abstract. Checkers use this FIRST, live APIs only for gaps."""
    recs = [json.loads(l) for l in open(corpus)] if isinstance(corpus, str) else corpus
    if since: recs = [r for r in recs if (r.get("date") or "9999") >= since]
    docs = [_tok(r.get("title", "") + " " + r.get("title", "") + " " + r.get("abstract", "")) for r in recs]
    N = len(docs) or 1; avg = sum(map(len, docs)) / N
    df = {}
    for d in docs:
        for w in set(d): df[w] = df.get(w, 0) + 1
    q = _tok(query); sc = []
    for r, d in zip(recs, docs):
        tf = {}
        for w in d: tf[w] = tf.get(w, 0) + 1
        s = 0.0
        for w in q:
            if w in tf:
                idf = math.log(1 + (N - df[w] + .5) / (df[w] + .5))
                s += idf * tf[w] * 2.2 / (tf[w] + 1.2 * (.25 + .75 * len(d) / avg))
        sc.append((s, r))
    sc.sort(key=lambda x: -x[0])
    return [dict(r, score=round(s, 2)) for s, r in sc[:k] if s > 0]

def annotate_venues(recs):
    """Adds venue_status (accepted / workshop / rejected / under_review / arxiv_only / unknown), venues, auto_tier.
    auto_tier is only the metadata part of references/quality_tiers.md; the claim audit is done by reading."""
    s2 = s2_batch([r["id"] for r in recs if r.get("id") and not r["id"].startswith("S2:") and r.get("citations") is None])
    order = ["accepted", "workshop", "under_review", "rejected", "withdrawn", "arxiv_only", "unknown"]
    for r in recs:
        v = openreview_venue(r["title"]) if r.get("title") else []
        r["venues"] = [x["venue"] for x in v]
        sts = [x["status"] for x in v] or ["unknown"]
        r["venue_status"] = min(sts, key=order.index)
        r["statuses"] = sorted(set(sts), key=order.index)   # e.g. ['workshop', 'rejected'] = rejected at ICLR, then a workshop
        r.update(s2.get(r.get("id"), {}))
        if r["venue_status"] in ("unknown", "arxiv_only") and r.get("s2_venue") and not re.search(r"arxiv|corr", r["s2_venue"], re.I):
            r["venue_status"] = "accepted?"   # S2 venue string only; check it is a main track, not a workshop
        if r["venue_status"] == "accepted": r["auto_tier"] = "A"
        elif r["venue_status"] == "accepted?": r["auto_tier"] = "A?"
        elif r["venue_status"] == "workshop" or r.get("github"): r["auto_tier"] = "B?"   # B only after claim audit
        else: r["auto_tier"] = "C?"
    return recs

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "corpus":
        qs = [l.strip() for l in open(sys.argv[2]) if l.strip()]
        print(len(build_corpus(qs, out=sys.argv[3])), "records")
    elif cmd == "find":
        for r in search_corpus(sys.argv[2], " ".join(sys.argv[3:])):
            print(r["score"], r["id"], r["date"], r["title"][:90])
    elif cmd == "venue":
        print(openreview_venue(" ".join(sys.argv[2:])))
    elif cmd in ("s2", "s2bulk", "cites", "refs"):
        f = {"s2": lambda a: s2_search(a[0]), "s2bulk": lambda a: s2_bulk(a[0], sort=a[1] if len(a) > 1 else None, max_records=100),
             "cites": lambda a: s2_citations(a[0], limit=200), "refs": lambda a: s2_references(a[0], limit=200)}[cmd]
        for r in f(sys.argv[2:])[:40]:
            print(r.get("citations"), r["id"], r["date"], (r.get("s2_venue") or "")[:20], r["title"][:80])
