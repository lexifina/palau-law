# Compact of Free Association (United States - Palau)

Reference text: an international agreement named by the Constitution of Palau (First Amendment, which provides for
approval of the Compact of Free Association and its subsidiary agreements and for inconsistencies with section 324 of
the Compact; Article II, section 3, on agreements delegating major governmental powers; Article XV, section 11). It is
not Palau's own legislation; it is held here because the Constitution relies on it.

- Instrument: Compact of Free Association between the Government of the United States of America and the Government
  of Palau, signed at Koror on 10 January 1986; approved by the United States in Public Law 99-658 (1986); in force
  1 October 1994. The 1986 subsidiary agreements are in `subsidiary-agreements/`; the later Compact Review Agreements are not held here.
- Text: the English text published by the Palau Code Commission in its public "Palau Law" collection (folder Compact,
  file "Compact of Free Association"), <https://drive.google.com/file/d/1Pur8LjZbLfELQo73OzEMpea2yeEVlGRo>,
  retrieved 2026-12-10; sha256 of the PDF `be6862f599b96ae0759440cfbf390f859d99a73446a9d8133f92180dd8861af5`. The PDF's text layer is kept as it is, including the
  source's typing errors.
- Files: `preamble.md`, `section-111.md` to `section-472.md` (82 sections, one paragraph per line),
  `structure.md` (Title and Article headings, each with the section it precedes), `closing.md` (signatures).
  Every paragraph was checked against the source text (246/246 match).
- Reproduce: `pdftotext -layout -enc UTF-8 <pdf> cofa.txt`, then
  `python -X utf8 tools/constitution/compact.py --text cofa.txt --repo .`

- Subsidiary agreements of 1986 (ten, from the Code Commission's folder "Compact - 1986 Subsidiary Agreements"): `subsidiary-agreements/`, written by `tools/constitution/subsidiary.py` (1160/1160 paragraphs match).
