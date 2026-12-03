import re
import io
import gzip
import tarfile
import statistics

AI_TELLS = ("delve", "delves", "crucial", "pivotal", "underscore", "underscores", "landscape",
            "realm", "tapestry", "intricate", "multifaceted", "nuanced", "showcase", "showcases",
            "leverage", "leverages", "harness", "foster", "fosters", "paramount", "seamless",
            "seamlessly", "robust", "holistic", "notably", "furthermore", "moreover",
            "additionally", "importantly", "crucially", "remarkably", "shed light", "pave the way",
            "plays a crucial role", "in the realm of", "it is worth noting", "a testament to",
            "not only", "serves as", "stands as", "ever-evolving", "rapidly evolving", "unveil",
            "unlock", "navigate", "comprehensive", "meticulous", "groundbreaking", "attested")
HEDGES = ("may", "might", "could", "potentially", "possibly", "arguably", "somewhat",
          "to some extent", "it is possible", "we note that", "we caution", "should be interpreted")
CONNECTORS = ("whereas", "while", "although", "because", "so that", "which is why", "however",
              "compared with", "in contrast", "instead", "thus", "therefore", "but")
PASSIVE_RE = r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?(\w+ed|built|made|shown|given|known|drawn|written|seen|done|found|taken|chosen|held|left|run)\b"


def strip_latex(tex):
    """Rough LaTeX -> plain prose. Keeps \\cite as [CITE], drops floats/comments/math."""
    t = re.sub(r"(?<!\\)%.*", "", tex)
    t = re.sub(r"\\begin\{(figure|table|figure\*|table\*|equation|align|tabular|algorithm)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\(cite[tp]?|citet|citep|citealp|citeauthor)\*?(\[[^\]]*\])*\{[^}]*\}", "[CITE]", t)
    t = re.sub(r"\\(ref|eqref|autoref|cref|Cref|label|url|footnote)\{[^}]*\}", "", t)
    t = re.sub(r"\$[^$]*\$", "X", t)
    for _ in range(3):
        t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    t = t.replace("~", " ").replace("{", "").replace("}", "").replace("``", '"').replace("''", '"')
    return re.sub(r"\s+", " ", t).strip()


def split_sentences(text):
    text = re.sub(r"\b(e\.g|i\.e|et al|cf|vs|Fig|Sec|Eq)\.", lambda m: m.group(0).replace(".", "<DOT>"), text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\[\"(])", text)
    return [p.replace("<DOT>", ".").strip() for p in parts if len(p.split()) >= 3]


def section_text(tex, section="Introduction"):
    """Return LaTeX body of \\section{<section>...} up to the next \\section."""
    m = re.search(r"\\section\*?\{\s*" + re.escape(section) + r"[^}]*\}", tex, flags=re.I)
    if section.lower() == "abstract":
        m2 = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S)
        return m2.group(1) if m2 else ""
    if not m:
        return ""
    rest = tex[m.end():]
    nxt = re.search(r"\\section\*?\{", rest)
    return rest[:nxt.start()] if nxt else rest


def arxiv_section(arxiv_id, section="Introduction", plain=True):
    """Download arXiv LaTeX source (e-print) and return one section (default: Introduction)."""
    import urllib.request
    with urllib.request.urlopen("https://arxiv.org/e-print/" + arxiv_id, timeout=60) as resp:
        content = resp.read()
    files = {}
    try:
        with tarfile.open(fileobj=io.BytesIO(content), mode="r:*") as tf:
            for mem in tf.getmembers():
                if mem.isfile() and mem.name.endswith(".tex"):
                    files[mem.name] = tf.extractfile(mem).read().decode("utf-8", "ignore")
    except tarfile.ReadError:
        files["main.tex"] = gzip.decompress(content).decode("utf-8", "ignore")
    if not files:
        raise RuntimeError("no .tex files in e-print for " + arxiv_id)
    main = max(files, key=lambda k: ("\\begin{document}" in files[k], len(files[k])))
    tex = files[main]
    for _ in range(2):
        def repl(m):
            name = m.group(2).strip()
            for k in files:
                if k.endswith(name) or k.endswith(name + ".tex"):
                    return files[k]
            return ""
        tex = re.sub(r"\\(input|include)\{([^}]*)\}", repl, tex)
    body = section_text(tex, section)
    return strip_latex(body) if plain else body


def style_profile(text):
    """Quantitative style fingerprint of plain prose (per-1k-word rates)."""
    sents = split_sentences(text)
    lens = [len(s.split()) for s in sents] or [0]
    words = max(1, sum(lens))
    low = text.lower()
    def rate(terms):
        return round(1000 * sum(len(re.findall(r"\b" + re.escape(t) + r"\b", low)) for t in terms) / words, 1)
    starts = [s.split()[0].lower().strip('",(') for s in sents if s.split()]
    return {
        "sentences": len(sents),
        "words": words,
        "mean_len": round(statistics.mean(lens), 1),
        "sd_len": round(statistics.pstdev(lens), 1),
        "pct_over_35w": round(100 * sum(l > 35 for l in lens) / len(lens), 1),
        "pct_under_10w": round(100 * sum(l < 10 for l in lens) / len(lens), 1),
        "passive_per_sent": round(len(re.findall(PASSIVE_RE, low)) / max(1, len(sents)), 2),
        "pct_we_start": round(100 * starts.count("we") / max(1, len(starts)), 1),
        "commas_per_sent": round(text.count(",") / max(1, len(sents)), 2),
        "emdash_per_1k": round(1000 * (text.count("---") + text.count("\u2014")) / words, 1),
        "semicolon_per_1k": round(1000 * text.count(";") / words, 1),
        "ai_tells_per_1k": rate(AI_TELLS),
        "hedges_per_1k": rate(HEDGES),
        "connectors_per_1k": rate(CONNECTORS),
    }


def compare_style(draft, exemplars):
    """DataFrame: draft vs each exemplar vs exemplar mean. exemplars: {name: plain_text}."""
    import pandas as pd
    rows = {"DRAFT": style_profile(draft)}
    for k, v in exemplars.items():
        rows[k] = style_profile(v)
    df = pd.DataFrame(rows).T
    ex = df.drop(index="DRAFT")
    df.loc["EXEMPLAR_MEAN"] = ex.mean().round(2)
    return df


def ai_tells(text, max_examples=2):
    """[(term, count, [example sentences])] for AI-tell vocabulary found in text."""
    sents = split_sentences(text)
    out = []
    for t in AI_TELLS + ("---", "\u2014"):
        pat = re.escape(t) if not t[0].isalpha() else r"\b" + re.escape(t) + r"\b"
        hits = [s for s in sents if re.search(pat, s, flags=re.I)]
        if hits:
            out.append((t, len(hits), hits[:max_examples]))
    return sorted(out, key=lambda x: -x[1])


def copy_check(draft, exemplars, n=6):
    """Shared word n-grams (default 6) between draft and exemplar texts -> list of (ngram, source)."""
    def grams(s):
        w = re.findall(r"[a-z0-9']+", s.lower())
        return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
    d = grams(draft)
    hits = []
    for k, v in exemplars.items():
        for g in sorted(d & grams(v)):
            if "cite" not in g:
                hits.append((g, k))
    return hits


def long_or_passive(text, max_words=35):
    """Sentences that exceed max_words or contain a passive construction, for targeted edits."""
    out = []
    for s in split_sentences(text):
        flags = []
        if len(s.split()) > max_words:
            flags.append("long(%d)" % len(s.split()))
        if re.search(PASSIVE_RE, s.lower()):
            flags.append("passive")
        if flags:
            out.append((",".join(flags), s))
    return out


def content_check(old_tex, new_tex):
    """Numbers and \\cite keys that were dropped or added by a rewrite (should both be empty)."""
    def nums(t):
        return set(re.findall(r"\d+(?:[.,]\d+)?%?", re.sub(r"\\(cite\w*|ref|label)\{[^}]*\}", "", t)))
    def cites(t):
        keys = set()
        for g in re.findall(r"\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]*)\}", t):
            keys.update(k.strip() for k in g.split(","))
        return keys
    return {"numbers_dropped": sorted(nums(old_tex) - nums(new_tex)),
            "numbers_added": sorted(nums(new_tex) - nums(old_tex)),
            "cites_dropped": sorted(cites(old_tex) - cites(new_tex)),
            "cites_added": sorted(cites(new_tex) - cites(old_tex))}
