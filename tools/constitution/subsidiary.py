"""Writes international/compact-of-free-association/subsidiary-agreements/<name>/ for the Compact's subsidiary
agreements, from the Palau Code Commission's PDFs (public "Palau Law" collection, folder "Compact - 1986 Subsidiary
Agreements").

    pdftotext -layout -enc UTF-8 <id>.pdf <id>.txt    (for each file in AGREEMENTS)
    python -X utf8 tools/constitution/subsidiary.py --src DIR --repo DIR

Each text layer is kept as it is (page numbers dropped). It is split at lines that hold only an Article heading
("Article 1", "ARTICLE IV"): preamble.md (text before the first), article-NN.md (in order of appearance, headed with
the number as printed) and closing.md (from "IN WITNESS" on, where present); an agreement without Article headings
is kept as text.md. A heading repeated right after itself (a page tab before the real heading) starts
the article again. Page numbers ("12", "- 3 -", "1-1") are dropped. One paragraph per line. Every paragraph is checked to occur in the source text after whitespace
normalisation ("N/N match"). Standard library only.
"""
import argparse
import os
import re

DRIVE = "https://drive.google.com/file/d/%s"
AGREEMENTS = [
    ("1fzye5WprbaGtDYBFjtxp2NRuGnd-AYsg", "jurisdiction-and-sovereignty", "Agreement Regarding the Jurisdiction and Sovereignty of Palau"),
    ("1Wt3dWTEqybxNQHbr8Nq-gQv5V242o6vp", "military-use-and-operating-rights", "Agreement Regarding the Military Use and Operating Rights of the Government of the United States in Palau"),
    ("1k7GdRqPSWTVripBeo7PgEDWtOI5Y_n9A", "status-of-forces", "Status of Forces Agreement"),
    ("1M6KVhwtwt5UFVNbHm0s7A5cJCKpP329g", "extradition-mutual-assistance-penal-sanctions", "Agreement on Extradition, Mutual Assistance in Law Enforcement Matters and Penal Sanctions"),
    ("1IE6zI5zYhtZsDxM9YE9A1VRpkiXg8ure", "federal-programs-and-services-1986", "Federal Programs and Services Agreement (1986)"),
    ("1yjWkHQEXxulXOD2P77jniSZ7nwvpp4ar", "economic-assistance-section-211f", "Agreement Regarding Economic Assistance Pursuant to Section 211(f)"),
    ("19QJz37cBMbAxQTaIBCwQuobtlq8ibRoF", "construction-projects-section-212a", "Agreement Regarding Construction Projects in Palau Pursuant to Section 212(a)"),
    ("1fWc0TwLLlvWKcMCjANNUTbZ6Ftkc2iEF", "operation-of-telecommunication-services", "Agreement Regarding the Operation of Telecommunication Services of the Government of the United States in Palau"),
    ("1vK6rEMVFo1oijsHYNA5Mv9L-e5rB3U7k", "provision-of-telecommunication-services", "Agreement Regarding the Provision of Telecommunication Services by the Government of the United States to Palau"),
    ("1mnB-rsgMYVjK-nSOkONNGs1j6aRxQ8dn", "section-234", "Section 234 Agreement"),
]
OUT = "international/compact-of-free-association/subsidiary-agreements"
HEAD = re.compile(r"^\s*(Article|ARTICLE)\s+([IVXLC]+|\d+)\.?\s*$")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def paras(lines):
    out, cur = [], []
    for l in lines + [""]:
        if l.strip():
            cur.append(l)
        elif cur:
            out.append(norm(" ".join(cur)))
            cur = []
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--repo", default=".")
    a = ap.parse_args()
    total = ok = 0
    for fid, slug, title in AGREEMENTS:
        raw = open(os.path.join(a.src, fid + ".txt"), encoding="utf-8").read()
        lines = [l for l in raw.replace("\f", "\n").split("\n") if not re.fullmatch(r"\s*((-\s*)?\d+(\s*-)?|\d+-\d+)\s*", l)]
        blocks, cur = [("preamble", None, [])], None
        for l in lines:
            m = HEAD.match(l)
            if m and blocks[-1][1] == m.group(2):
                blocks[-1] = ("article", m.group(2), [])  # running heading before the real one: restart
            elif m:
                blocks.append(("article", m.group(2), []))
            else:
                blocks[-1][2].append(l)
        closing = []
        last = blocks[-1][2]
        cut = next((j for j, l in enumerate(last) if l.strip().upper().startswith("IN WITNESS")), None)
        if cut is not None and len(blocks) > 1:
            closing, blocks[-1] = last[cut:], (blocks[-1][0], blocks[-1][1], last[:cut])
        d = os.path.join(a.repo, OUT, slug)
        os.makedirs(d, exist_ok=True)
        full = norm(raw)
        written = []

        def put(name, head, ps):
            if not ps:
                return
            with open(os.path.join(d, name), "w", encoding="utf-8", newline="\n") as f:
                f.write("# %s\n\n%s\n" % (head, "\n\n".join(ps)))
            written.extend(ps)

        if len(blocks) == 1:
            put("text.md", title, paras(blocks[0][2]))
        else:
            put("preamble.md", "Preamble", paras(blocks[0][2]))
            for i, (_, num, ls) in enumerate(blocks[1:], 1):
                put("article-%02d.md" % i, "Article %s" % num, paras(ls))
            put("closing.md", "Signatures", paras(closing))
        with open(os.path.join(d, "README.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# %s\n\nA subsidiary agreement of the Compact of Free Association (United States - Palau), reference "
                    "text. Source: the Palau Code Commission's PDF, <%s>; text layer kept as it is (typing errors of "
                    "the source kept). Written by `tools/constitution/subsidiary.py`.\n" % (title, DRIVE % fid))
        n = sum(1 for w in written if w in full)
        print("%s: %d articles; %d/%d match" % (slug, len(blocks) - 1, n, len(written)))
        total += len(written)
        ok += n
    print("all: %d/%d match" % (ok, total))
    if ok != total:
        raise SystemExit("mismatch")


if __name__ == "__main__":
    main()
