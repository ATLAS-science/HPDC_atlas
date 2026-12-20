# HPDC Authors Atlas

**Open the atlas: https://zebozebo702.github.io/HPDC_atlas/**

A map of the people of **HPDC, the International Symposium on High-Performance Parallel and Distributed
Computing**: the meeting on computing with many processors and many computers together (clusters, grids,
clouds, supercomputers, and the software that runs on them).

- Every circle is a person who wrote a paper at HPDC.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's HPDC papers and co-authors.
Type a name or a word of a title in the search box.

## One symposium, two names

HPDC began in 1992 in Syracuse (New York) as the **International Symposium on High Performance Distributed
Computing**, an IEEE meeting: its proceedings of 1992-2006 are IEEE Computer Society books. From 2007 the
proceedings are published by **ACM**, and from 2012 the name says **High-Performance Parallel and Distributed
Computing**. The short name HPDC and the count never changed: HPDC-1 was in 1992, HPDC-15 in 2006 (Paris),
HPDC-21 in 2012 (Delft) and HPDC-35 in 2026 (Cleveland). So the atlas shows it as one symposium; for the years
up to 2011 the old name is written next to the place in the list of meetings.

## What is inside

The atlas has the papers of every HPDC from 1992 to 2026.
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

- **Posters**: the short abstracts of the poster sessions printed in the proceedings (two pages; four pages
  in 2010, three in 2024 and 2026; the poster book of 2018) are counted as **posters**, apart from the papers.
- **Talks**: the keynotes, invited talks, tutorials and panels printed in the proceedings are shown with a
  label and counted apart from the papers. The one- or two-page texts of 1992-1997 are invited talks
  (there were no poster sessions then); a one-page abstract without page numbers (from 2007) is a keynote.
- **Workshops**: dblp keeps the workshops held together with HPDC (ScienceCloud, CLADE, SNTA, DIDC ...) under
  the name HPDC too. They have their own committees and books, so they are not counted as HPDC papers here.
  In 2010 one book holds the symposium (pages 1-366) and its workshops (pages 367-863); only the first part is
  HPDC.

## Where the data come from

- **Papers and authors**: from **dblp**, the computer science bibliography: https://dblp.org/db/conf/hpdc/,
  read from the dblp XML dump (https://dblp.org/xml/). `tools/import_dblp.py` turns this into one text file
  per year in [`data/programs/`](data/programs/).
- **Completeness check**: every year was compared once with OpenAlex (https://openalex.org/, all records whose
  DOI belongs to the HPDC proceedings of the year) and with Crossref (https://www.crossref.org/, the records of
  the IEEE proceedings 1992-2002 by their book title). dblp lists every paper; the only differences are front
  matter (title pages, messages of the chairs, session headings).
- **Programmes**: sessions, session chairs, keynotes, tutorials and panels from the programme pages of
  each year kept on the HPDC site (https://hpdc.sci.utah.edu/), one file per year in
  [`data/programme/`](data/programme/), added to the year files by `tools/add_programme.py`.
- **Dates and places**: the dblp records of the proceedings and the list of past meetings on the HPDC site
  (https://hpdc.sci.utah.edu/). They are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page. If dblp is wrong (one person split in two, or two
people joined), the fix is a line in [`data/people.yaml`](data/people.yaml). Even better, tell dblp,
so that every user of dblp gets the fix.

## Not in yet

- The programmes of 1992, 1993, 1998-2001, 2004, 2006, 2010, 2011, 2016 and 2021-2023 (not found yet).
- The workshops held with HPDC.
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ZeboZebo702/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/hpdc<year>.txt` | the papers of one symposium ([format](data/programs/README.md)) |
| `data/workshops.yaml` | number, year, dates and place of every HPDC |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py --dblp dblp-hpdc-all.tsv
                                       # the papers (see the top of the script for the input file)
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
