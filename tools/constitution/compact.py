"""Writes international/compact-of-free-association/: the Compact of Free Association between the Government of the
United States of America and the Government of Palau (signed at Koror, 10 January 1986; in force 1 October 1994),
from the Palau Code Commission's PDF.

    pdftotext -layout -enc UTF-8 cofa.pdf cofa.txt
    python -X utf8 tools/constitution/compact.py --text cofa.txt --repo DIR

The PDF is "Compact of Free Association" in the Code Commission's public "Palau Law" folder (Compact),
https://drive.google.com/file/d/1Pur8LjZbLfELQo73OzEMpea2yeEVlGRo. Its text layer is read as it is (typing errors
of the source kept). The table of contents is skipped; the text from "PREAMBLE" on is split into preamble.md,
section-NNN.md (one per Section, "# Section N" then one paragraph per line), structure.md (Title and Article
headings, each with the Section it precedes) and closing.md (the signature block after Section 472). Page numbers
are dropped. Every paragraph written is checked, after whitespace normalisation, to occur in the source text
("N/N match"). Standard library only.
"""
import argparse
import os
import re

OUT = "international/compact-of-free-association"


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def paragraphs(lines):
    out, cur = [], []
    for l in lines:
        if not l.strip():
            if cur:
                out.append(norm(" ".join(cur)))
                cur = []
        else:
            cur.append(l)
    if cur:
        out.append(norm(" ".join(cur)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True)
    ap.add_argument("--repo", default=".")
    a = ap.parse_args()
    raw = open(a.text, encoding="utf-8").read()
    lines = [l for l in raw.replace("\f", "\n").split("\n") if not re.fullmatch(r"\s*([0-9]-[0-9]+|[ivx]+)\s*", l)]
    start = next(i for i, l in enumerate(lines) if l.strip() == "PREAMBLE")
    blocks, cur_key, structure, pending = {"preamble": []}, "preamble", [], []
    i = start + 1
    while i < len(lines):
        s = lines[i].strip()
        m = re.fullmatch(r"Section (\d+)", s)
        if m:
            cur_key = int(m.group(1))
            blocks[cur_key] = []
            for p in pending:
                structure.append((p, cur_key))
            pending = []
        elif re.fullmatch(r"TITLE [A-Z]+|Article [IVX]+", s):
            j = i + 1
            while not lines[j].strip():
                j += 1
            pending.append(s + " " + lines[j].strip())
            i = j
        else:
            blocks[cur_key].append(lines[i])
        i += 1
    last = max(k for k in blocks if k != "preamble")
    body = blocks[last]
    cut = next(j for j, l in enumerate(body) if l.strip().startswith("IN WITNESS THEREOF"))
    blocks[last], closing = body[:cut], body[cut:]
    d = os.path.join(a.repo, OUT)
    os.makedirs(d, exist_ok=True)
    full = norm(raw.replace("\f", " "))
    written = []

    def put(name, head, paras):
        with open(os.path.join(d, name), "w", encoding="utf-8", newline="\n") as f:
            f.write("# %s\n\n%s\n" % (head, "\n\n".join(paras)))
        written.extend(paras)

    put("preamble.md", "Preamble", paragraphs(blocks["preamble"]))
    for k in sorted(k for k in blocks if k != "preamble"):
        put("section-%03d.md" % k, "Section %d" % k, paragraphs(blocks[k]))
    put("closing.md", "Signatures", [norm(l) for l in closing if l.strip()])
    with open(os.path.join(d, "structure.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# Structure\n\n| Heading | First section |\n| --- | --- |\n")
        for h, k in structure:
            f.write("| %s | Section %d |\n" % (norm(h), k))
    ok = sum(1 for w in written if w in full)
    n = len([k for k in blocks if k != "preamble"])
    print("%d sections, %d headings; %d/%d match" % (n, len(structure), ok, len(written)))
    if ok != len(written):
        raise SystemExit("mismatch")


if __name__ == "__main__":
    main()
