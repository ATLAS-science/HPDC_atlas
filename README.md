# HPDC Authors Atlas

**Open the atlas: https://atlas-science.github.io/HPDC_atlas/**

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
- **Workshops**: dblp keeps the workshops held together with HPDC (ScienceCloud, CLADE, DIDC ...) under
  the name HPDC too. They have their own organizers, programme committees and books, so they are not counted
  as HPDC papers here: every workshop is an atlas of its own (see below). In 2010, 2025 and 2026 one book
  holds the symposium and its workshops; only the symposium part is HPDC.

## Workshops held together with HPDC

Every workshop with its own organizers and programme committee that was always held together with HPDC has
a small atlas of its own, in a folder of this repository (data in `<folder>/data/`, page in `docs/<folder>/`,
built with `ATLAS_SUB=<folder> python3 tools/build_atlas.py`). The data are written by
`tools/import_workshops.py` from dblp, from the HPDC books of 2010, 2025 and 2026 (split by the workshop
programmes), and, for the books that dblp does not list, from the ACM records in Crossref. In the joint atlas
of all conferences each workshop is a galaxy of its own inside the HPDC galaxy.
Workshops that also met with other conferences (VTDC, FTXS, ROSS, WORKS, PECS, REX-IO, SNTA) get atlases of
their own in other repositories.

| Workshop | Full name | Years | Folder |
|---|---|---|---|
| [CLADE](https://atlas-science.github.io/HPDC_atlas/clade/) | International Workshop on Challenges of Large Applications in Distributed Environments | 2003-2010 | [`clade/`](clade/) |
| [UPGRADE-CN](https://atlas-science.github.io/HPDC_atlas/upgradecn/) | Workshop on the Use of P2P, GRID and Agents for the Development of Content Networks | 2006-2009 | [`upgradecn/`](upgradecn/) |
| [GMW](https://atlas-science.github.io/HPDC_atlas/gmw/) | Workshop on Grid Monitoring | 2007 | [`gmw/`](gmw/) |
| [SOCP](https://atlas-science.github.io/HPDC_atlas/socp/) | Workshop on Service-Oriented Computing Performance: Aspects, Issues, and Approaches | 2007 | [`socp/`](socp/) |
| [DIDC (DADC)](https://atlas-science.github.io/HPDC_atlas/didc/) | International Workshop on Data-Intensive Distributed Computing (Data-Aware Distributed Computing until 2009) | 2008-2016 | [`didc/`](didc/) |
| [LSAP](https://atlas-science.github.io/HPDC_atlas/lsap/) | Workshop on Large-Scale System and Application Performance | 2009-2012 | [`lsap/`](lsap/) |
| [ECMLS](https://atlas-science.github.io/HPDC_atlas/ecmls/) | International Workshop on Emerging Computational Methods for the Life Sciences | 2010-2012 | [`ecmls/`](ecmls/) |
| [FlexScience (ScienceCloud)](https://atlas-science.github.io/HPDC_atlas/flexscience/) | Workshop on AI and Scientific Computing at Scale using Flexible Computing Infrastructures (Workshop on Scientific Cloud Computing until 2020) | 2010-2026 | [`flexscience/`](flexscience/) |
| [MDQCS](https://atlas-science.github.io/HPDC_atlas/mdqcs/) | Workshop on Managing Data Quality for Collaborative Science | 2010 | [`mdqcs/`](mdqcs/) |
| [MapReduce](https://atlas-science.github.io/HPDC_atlas/mapreduce/) | International Workshop on MapReduce and its Applications | 2010-2012 | [`mapreduce/`](mapreduce/) |
| [3DAPAS](https://atlas-science.github.io/HPDC_atlas/threedapas/) | Workshop on Dynamic Distributed Data-Intensive Applications, Programming Abstractions, and Systems | 2011 | [`threedapas/`](threedapas/) |
| [Astro-HPC](https://atlas-science.github.io/HPDC_atlas/astrohpc/) | Workshop on High-Performance Computing for Astronomy | 2012 | [`astrohpc/`](astrohpc/) |
| [HPPN](https://atlas-science.github.io/HPDC_atlas/hppn/) | Workshop on High Performance and Programmable Networking | 2013 | [`hppn/`](hppn/) |
| [ORMaCloud](https://atlas-science.github.io/HPDC_atlas/ormacloud/) | Workshop on Optimization Techniques for Resources Management in Clouds | 2013 | [`ormacloud/`](ormacloud/) |
| [BigSystem](https://atlas-science.github.io/HPDC_atlas/bigsystem/) | International Workshop on Software-Defined Ecosystems | 2014-2015 | [`bigsystem/`](bigsystem/) |
| [PFSW](https://atlas-science.github.io/HPDC_atlas/pfsw/) | International Workshop on Programmable File Systems | 2014 | [`pfsw/`](pfsw/) |
| [CLHS](https://atlas-science.github.io/HPDC_atlas/clhs/) | Workshop on Changing Landscapes in HPC Security | 2015 | [`clhs/`](clhs/) |
| [SCREAM](https://atlas-science.github.io/HPDC_atlas/scream/) | Workshop on The Science of Cyberinfrastructure: Research, Experience, Applications and Models | 2015 | [`scream/`](scream/) |
| [HPGP](https://atlas-science.github.io/HPDC_atlas/hpgp/) | Workshop on High Performance Graph Processing | 2016 | [`hpgp/`](hpgp/) |
| [SEM4HPC](https://atlas-science.github.io/HPDC_atlas/sem4hpc/) | Workshop on Software Engineering Methods for Parallel and High Performance Applications | 2016-2017 | [`sem4hpc/`](sem4hpc/) |
| [AI-Science](https://atlas-science.github.io/HPDC_atlas/aiscience/) | International Workshop on Autonomous Infrastructure for Science | 2018 | [`aiscience/`](aiscience/) |
| [MLCS](https://atlas-science.github.io/HPDC_atlas/mlcs/) | Workshop on Machine Learning for Computing Systems | 2018 | [`mlcs/`](mlcs/) |
| [P-RECS](https://atlas-science.github.io/HPDC_atlas/precs/) | International Workshop on Practical Reproducible Evaluation of Computer Systems | 2018-2022 | [`precs/`](precs/) |
| [FRAME](https://atlas-science.github.io/HPDC_atlas/frame/) | Workshop on Flexible Resource and Application Management on the Edge | 2021-2025 | [`frame/`](frame/) |
| [HiPS](https://atlas-science.github.io/HPDC_atlas/hips/) | Workshop on High Performance Serverless Computing | 2021-2022 | [`hips/`](hips/) |
| [PERMAVOST](https://atlas-science.github.io/HPDC_atlas/permavost/) | Workshop on Performance EngineeRing, Modelling, Analysis, and VisualizatiOn STrategy | 2021-2026 | [`permavost/`](permavost/) |
| [EMOSS](https://atlas-science.github.io/HPDC_atlas/emoss/) | Workshop on Emerging Open Storage Systems and Solutions for Data Intensive Computing | 2022 | [`emoss/`](emoss/) |
| [AI4Sys](https://atlas-science.github.io/HPDC_atlas/ai4sys/) | Workshop on AI for Systems | 2023-2026 | [`ai4sys/`](ai4sys/) |
| [QUASAR](https://atlas-science.github.io/HPDC_atlas/quasar/) | Workshop on Quantum Algorithms, Software and Applied Research (Workshop on Quantum Search and Information Retrieval in 2024) | 2024-2026 | [`quasar/`](quasar/) |
| [SEATED](https://atlas-science.github.io/HPDC_atlas/seated/) | Workshop on Serverless at the Edge | 2024 | [`seated/`](seated/) |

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
- Some workshops held with HPDC: SocMP and ISDP (2012), LSAP 2012, the first UPGRADE-CN (2006), the papers of
  ScienceCloud 2021 and P-RECS 2021; the programmes (sessions, keynotes) of most workshops.
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ATLAS-science/IWLS_ATLAS)). Every build also writes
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
To tell people from robots, it also notes, once per visit, what the visitor looks like: a person (moved about the page,
stayed for a minute, opened an author's card), a robot (its browser names a device that cannot exist) or no movement at
all. It never notes which author, nor what was typed.
