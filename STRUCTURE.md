# Structure

| Folder | What it holds |
| --- | --- |
| `constitution/` | The Constitution of the Republic of Palau (1981) as the Code Commission prints it: the articles as adopted (`art-NN-sec-NN.md`) and each amendment as a file of its own (`amend-NN.md`) |
| `national-code/title-NN-<slug>/` | One title of the Palau National Code Annotated, e.g. `national-code/title-17-penal-code/`; one file per section (`s-0107.md` is 17 PNC Â§ 107; `s-0107-a.md` is Â§ 107A) and a `README.md` listing them |

No folder holds more than 1,000 entries. The text is in English, as the Code Commission publishes it.

## Dates

Each version is one commit, dated 12:00 Pacific/Palau (UTC+9) on the day it took effect, which its `In-force:`
trailer repeats; `In-force-basis:` says where the day comes from:

- Constitution: the day the Constitution (1 January 1981) or the amendment took effect;
- `edition-through-date`: a Palau National Code version is dated by the "through" date of the Code Commission
  edition that first prints it (First Edition 30 September 1994; 15th to 18th Supplements 14 May 2021,
  26 May 2021, 2 June 2022, 25 April 2023; current titles 30 September 2026). The change took effect after the
  previous edition and by that day; the Code gives no in-force day for it.

A changed section is credited to the Republic of Palau Public Law (RPPL) its "Sources" note names in the later
edition and not in the earlier one (the highest-numbered, where it names several); otherwise to the publisher,
labelled "unexplained". No date in this repository is the day we downloaded anything.
