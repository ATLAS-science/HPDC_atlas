"""Write the data of the workshops held together with HPDC, one small atlas per workshop.

A workshop with its own organizers and its own programme committee is a meeting of its own, so it gets a
galaxy of its own in the joint atlas (and a page of its own here). A workshop that was always held together
with HPDC has no repository of its own: it lives in a folder of this repository, for example clade/ for
CLADE, with its data in clade/data/ and its page in docs/clade/ (build: ATLAS_SUB=clade). Its editions say
`host: hpdc`, so in the joint atlas its galaxy lies inside the HPDC galaxy.

Workshops that also met with other conferences (VTDC, FTXS, ROSS, WORKS, PECS, REX-IO, SNTA) are not made
here: they get repositories of their own.

Where the papers come from (all from dblp, like the HPDC atlas itself, see tools/import_dblp.py):
- dblp keeps most workshop books under conf/hpdc/ with the workshop's name after the year
  (conf/hpdc/2013hppn, conf/hpdc/2014psfw ...), some under names of their own (conf/clade/2003,
  conf/frame/2024 ...);
- in 2010, 2025 and 2026 the workshop papers are printed in the HPDC book itself; they are split by their
  page (article) numbers, read against the workshop programmes:
  2010 (hpdc2010.eecs.northwestern.edu/workshops.html and the workshop pages, read in web.archive.org):
  ScienceCloud 367-459, ECMLS 460-540, MDQCS 541-572, LSAP 573-612, CLADE 613-657, VTDC 658-706,
  DIDC 707-786, MapReduce 787-863;
  2025 (hpdc.sci.utah.edu/2025/workshops.html): PERMAVOST articles 35-38, AI4Sys 39-41, QUASAR 42-47,
  FlexScience (with FRAME) 48-52;
  2026 (the workshop pages): PERMAVOST 620-641, QUASAR 642-730, AI4Sys 731-736, FlexScience 737-765,
  REX-IO 766-826.

Run:  python3 tools/import_workshops.py --dblp dblp-hpdc-all.tsv --dblp dblp-hpdc-ws.tsv \
          --books dblp-hpdc-proceedings.tsv --books dblp-hpdc-ws-proceedings.tsv
(the same TAB-separated dblp files as tools/import_dblp.py; they are not kept in this repository).
It writes, for every workshop, <id>/data/atlas.yaml, workshops.yaml, programs/<id><year>.txt and the dblp
ids of its people at the end of <id>/data/people.yaml. Programme parts found on the workshop pages
(keynotes, session chairs) are in EXTRA below.
"""
import argparse
import collections
import html
import pathlib
import re

import yaml

from import_dblp import FRONT, INVITED, KEYNOTE, PANEL, SUFFIX, clean_title, code, pages_of, read_tsv

REPO = pathlib.Path(__file__).resolve().parent.parent
MARK = "# dblp ids, written by tools/import_workshops.py (do not edit by hand below this line)"
CONTACT = "ZGFuaWxhLmdvcm9kZWNreUBnbWFpbC5jb20="
MONTHS = ("January|February|March|April|May|June|July|August|September|October|November|December|"
          "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec")
DATE = re.compile(rf"((?:\d{{1,2}}(?:\s*-\s*\d{{1,2}})?\s+(?:{MONTHS}),?\s+\d{{4}})|"
                  rf"(?:(?:{MONTHS})\s+\d{{1,2}}(?:\s*-\s*(?:(?:{MONTHS})\s+)?\d{{1,2}})?,\s*\d{{4}}))")

# Papers of a workshop printed in the HPDC book: (year, first page, last page) -> workshop id
IN_BOOK = {
    (2010, 367, 459): "flexscience", (2010, 460, 540): "ecmls", (2010, 541, 572): "mdqcs",
    (2010, 573, 612): "lsap", (2010, 613, 657): "clade", (2010, 658, 706): "vtdc",
    (2010, 707, 786): "didc", (2010, 787, 863): "mapreduce",
    (2025, 35, 38): "permavost", (2025, 39, 41): "ai4sys", (2025, 42, 47): "quasar", (2025, 48, 52): "flexscience",
    (2026, 620, 641): "permavost", (2026, 642, 730): "quasar", (2026, 731, 736): "ai4sys",
    (2026, 737, 765): "flexscience", (2026, 766, 826): "rexio",
}
BOOK_DATES = {2010: {"flexscience": "June 21, 2010", "ecmls": "June 21, 2010", "mdqcs": "June 21, 2010",
                     "lsap": "June 21, 2010", "clade": "June 22, 2010", "didc": "June 22, 2010",
                     "mapreduce": "June 22, 2010"},
              2025: "July 20, 2025", 2026: "July 13, 2026"}
BOOK_WEB = {2010: "https://dblp.org/db/conf/hpdc/hpdc2010.html", 2025: "https://dblp.org/db/conf/hpdc/hpdc2025.html",
            2026: "https://dblp.org/db/conf/hpdc/hpdc2026.html"}
# dblp names of workshop books that differ from our id
DBLP_NAME = {"dict": "didc", "didc": "didc", "psfw": "pfsw", "sciencecloud": "flexscience",
             "flexscience": "flexscience", "upgrade": "upgradecn"}

# The workshops. editions: year -> number of the workshop that year (as printed, or counted), and
# for a year with no papers in yet, a note why; numbers follow the workshop's own count.
S = collections.OrderedDict()


def series(wid, short, name, intro, editions, gaps="", note=""):
    S[wid] = {"short": short, "name": name, "intro": intro, "editions": editions, "gaps": gaps, "note": note}


series("clade", "CLADE", "International Workshop on Challenges of Large Applications in Distributed Environments",
       "a workshop on running very large scientific applications on grids and other distributed systems",
       {y: y - 2002 for y in range(2003, 2011)})
series("upgradecn", "UPGRADE-CN", "Workshop on the Use of P2P, GRID and Agents for the Development of Content Networks",
       "a workshop on peer-to-peer systems, grids and software agents for content networks",
       {2006: 1, 2007: 2, 2008: 3, 2009: 4},
       gaps="the first workshop (2006, as UPGRADE-CDN) is not in yet: its papers are in no open bibliography found.")
series("gmw", "GMW", "Workshop on Grid Monitoring",
       "a one-time workshop on watching (monitoring) grids: tools that show what runs where", {2007: 1})
series("socp", "SOCP", "Workshop on Service-Oriented Computing Performance: Aspects, Issues, and Approaches",
       "a one-time workshop on the performance of service-oriented computing", {2007: 1})
series("didc", "DIDC (DADC)",
       "International Workshop on Data-Intensive Distributed Computing (Data-Aware Distributed Computing until 2009)",
       "a workshop on moving, storing and processing very large amounts of data on distributed systems. "
       "It began in 2008 as DADC, the Workshop on Data-Aware Distributed Computing, and kept its count "
       "under the new name (DIDC 2010 was the third)",
       {2008: 1, 2009: 2, 2010: 3, 2011: 4, 2012: 5, 2014: 6, 2016: 7})
series("flexscience", "FlexScience (ScienceCloud)",
       "Workshop on AI and Scientific Computing at Scale using Flexible Computing Infrastructures "
       "(Workshop on Scientific Cloud Computing until 2020)",
       "a workshop on doing science (and now AI) with clouds and other flexible computing infrastructures. "
       "It began in 2010 as ScienceCloud, the Workshop on Scientific Cloud Computing, and was renamed "
       "FlexScience in 2022, keeping its count (FlexScience 2022 was the 12th; there was no workshop in 2020)",
       {**{y: y - 2009 for y in range(2010, 2020)}, 2021: 11, **{y: y - 2010 for y in range(2022, 2027)}},
       gaps="the papers of the workshop of 2021 (the ACM record of its proceedings lists none).")
series("hppn", "HPPN", "Workshop on High Performance and Programmable Networking",
       "a one-time workshop on fast networks that can be programmed", {2013: 1})
series("ormacloud", "ORMaCloud", "Workshop on Optimization Techniques for Resources Management in Clouds",
       "a one-time workshop on optimizing how clouds share their resources", {2013: 1})
series("bigsystem", "BigSystem", "International Workshop on Software-Defined Ecosystems",
       "a workshop on software-defined systems: computers, storage and networks steered by software",
       {2014: 1, 2015: 2})
series("pfsw", "PFSW", "International Workshop on Programmable File Systems",
       "a one-time workshop on file systems that can be programmed", {2014: 1})
series("clhs", "CLHS", "Workshop on Changing Landscapes in HPC Security",
       "a one-time workshop on the security of supercomputers", {2015: 1})
series("scream", "SCREAM", "Workshop on The Science of Cyberinfrastructure: Research, Experience, Applications and Models",
       "a workshop on the science of cyberinfrastructure: research, experience, applications and models", {2015: 1})
series("hpgp", "HPGP", "Workshop on High Performance Graph Processing",
       "a one-time workshop on processing very large graphs fast", {2016: 1})
series("sem4hpc", "SEM4HPC", "Workshop on Software Engineering Methods for Parallel and High Performance Applications",
       "a workshop on software engineering for parallel and high performance programs", {2016: 1, 2017: 2})
series("aiscience", "AI-Science", "International Workshop on Autonomous Infrastructure for Science",
       "a one-time workshop on computing infrastructure for science that runs itself", {2018: 1})
series("precs", "P-RECS", "International Workshop on Practical Reproducible Evaluation of Computer Systems",
       "a workshop on experiments with computer systems that others can repeat", {2018: 1, 2019: 2, 2020: 3, 2021: 4, 2022: 5},
       gaps="the papers of the workshop of 2021 (the ACM record of its proceedings lists none).")
series("frame", "FRAME", "Workshop on Flexible Resource and Application Management on the Edge",
       "a workshop on managing resources and applications at the edge of the network, near the data",
       {2021: 1, 2022: 2, 2023: 3, 2024: 4, 2025: 5},
       note="FRAME 2025 was organized jointly with FlexScience; its papers are shown in the FlexScience atlas.")
series("hips", "HiPS", "Workshop on High Performance Serverless Computing",
       "a workshop on serverless computing (functions in the cloud) for high performance", {2021: 1, 2022: 2})
series("permavost", "PERMAVOST", "Workshop on Performance EngineeRing, Modelling, Analysis, and VisualizatiOn STrategy",
       "a workshop on measuring, modelling, analysing and showing the performance of computer systems",
       {y: y - 2020 for y in range(2021, 2027)})
series("emoss", "EMOSS", "Workshop on Emerging Open Storage Systems and Solutions for Data Intensive Computing",
       "a one-time workshop on open storage systems for data intensive computing", {2022: 1})
series("ai4sys", "AI4Sys", "Workshop on AI for Systems",
       "a workshop on using artificial intelligence to build and run computer systems",
       {2023: 1, 2024: 2, 2025: 3, 2026: 4},
       )
series("quasar", "QUASAR", "Workshop on Quantum Algorithms, Software and Applied Research "
       "(Workshop on Quantum Search and Information Retrieval in 2024)",
       "a workshop on quantum computing: algorithms, software and applications", {2024: 1, 2025: 2, 2026: 3})
series("seated", "SEATED", "Workshop on Serverless at the Edge",
       "a workshop on serverless computing at the edge of the network", {2024: 1})
series("mdqcs", "MDQCS", "Workshop on Managing Data Quality for Collaborative Science",
       "a one-time workshop on the quality of scientific data shared by many groups", {2010: 1})
series("lsap", "LSAP", "Workshop on Large-Scale System and Application Performance",
       "a workshop on the performance of very large computer systems and applications",
       {2009: 1, 2010: 2, 2011: 3, 2012: 4},
       gaps="the workshop of 2012 is not in yet (its papers were found in no bibliography).")
series("ecmls", "ECMLS", "International Workshop on Emerging Computational Methods for the Life Sciences",
       "a workshop on new computing methods for biology and medicine", {2010: 1, 2011: 2, 2012: 3})
series("mapreduce", "MapReduce", "International Workshop on MapReduce and its Applications",
       "a workshop on MapReduce, the way of processing very large data sets on many computers made popular by Google",
       {2010: 1, 2011: 2, 2012: 3})
series("threedapas", "3DAPAS", "Workshop on Dynamic Distributed Data-Intensive Applications, Programming Abstractions, and Systems",
       "a one-time workshop on programs that handle large, changing data spread over many computers", {2011: 1})
series("astrohpc", "Astro-HPC", "Workshop on High-Performance Computing for Astronomy",
       "a one-time workshop on supercomputing for astronomy", {2012: 1})
series("mlcs", "MLCS", "Workshop on Machine Learning for Computing Systems",
       "a one-time workshop on using machine learning to run computer systems better", {2018: 1})

# Programme parts read on the workshop pages: (workshop, year) -> (source, lines)
EXTRA = {
    ("mapreduce", 2010): ("http://graal.ens-lyon.fr/mapreduce/ (read in web.archive.org, 2026-12-20)", [
        "@keynote MapReduce inside Google: Implementation, Applications and Alternatives | Jerry Zhao"]),
    ("lsap", 2010): ("http://www.lsap2010.org/program-2010.html (read in web.archive.org, 2026-12-20)", [
        "@keynote Scaling up to Large (Really Large) Systems | Barton P. Miller {Barton P. Miller Dblpmxbartonpmiller}"]),
    ("flexscience", 2026): ("https://sites.google.com/view/flexscience (read 2026-12-20)", [
        "BEFORE:Fault Tolerance of Accelerated|@session Session 1 | Bogdan Nicolae {Bogdan Nicolae Dblpifxeffd}",
        "BEFORE:Fault Tolerance of Accelerated|@keynote Storage challenges for more bandwidth and IOPS | "
        "Osamu Tatebe {Osamu Tatebe Dblpfbxdiac}",
        "BEFORE:Beyond Fixed Budgets|@session Session 2 | Kento Sato {Kento Sato Dblphbxdagj}"]),
    ("ai4sys", 2026): ("https://ai4sys.github.io/ (read 2026-12-20)", [
        "@keynote Keynote | Gal Oren {Gal Oren Dblpbidxahdf}",
        "@invited Invited talk | Kunal Rao {Kunal Rao Dblpeexbadgh}"]),
    ("permavost", 2026): ("https://permavost.github.io/ (read 2026-12-20)", [
        "@keynote Workflow Performance Is Not the Sum of Its Parts | Glenn K. Lockwood {Glenn K. Lockwood Dblpbeixbccj}",
        "@invited Performance Analysis for LLM Inference: Key Metrics, Patterns, and Opportunities | "
        "Bogdan Nicolae {Bogdan Nicolae Dblpifxeffd}"]),
}


# dblp ids of the people named only in EXTRA (looked up in dblp)
EXTRA_PIDS = {"Bogdan Nicolae Dblpifxeffd": "85/4553", "Osamu Tatebe Dblpfbxdiac": "51/3802",
              "Kento Sato Dblphbxdagj": "71/3069", "Gal Oren Dblpbidxahdf": "183/0735",
              "Kunal Rao Dblpeexbadgh": "44/10367", "Glenn K. Lockwood Dblpbeixbccj": "148/1229",
              "Barton P. Miller Dblpmxbartonpmiller": "m/BartonPMiller"}


def which(f):
    """(workshop id, year) of a dblp record, or None."""
    m = re.match(r"conf/hpdc/(\d{4})([a-z][a-z0-9]*)$", f[7])
    if m:
        return DBLP_NAME.get(m.group(2), m.group(2)), int(m.group(1))
    m = re.match(r"conf/([a-z]+)/(\d{4})$", f[7])
    if m and m.group(1) != "hpdc":
        return DBLP_NAME.get(m.group(1), m.group(1)), int(m.group(2))
    m = re.match(r"crossref:([a-z0-9]+)$", f[7])
    if m:
        return m.group(1), int(f[0])
    m = re.match(r"conf/hpdc/(\d{4})$", f[7])
    if m:
        y, p = int(m.group(1)), pages_of(f[5])[0]
        for (yy, a, b), w in IN_BOOK.items():
            if yy == y and a <= p <= b:
                return w, y
    return None


def hpdc_places():
    ws = yaml.safe_load((REPO / "data" / "workshops.yaml").read_text(encoding="utf-8"))
    return {w["year"]: re.sub(r"\s*\(as [^)]*\)", "", w["place"]) for w in ws}


def date_of(title):
    m = DATE.findall(title or "")
    return re.sub(r"\s+", " ", m[-1]).strip() if m else ""


# one-page abstracts of a year that are invited talks, not keynotes (EMOSS 2022: a workshop of invited talks)
ONE_PAGE = {("emoss", 2022): "@invited "}


def kind(title, pages, year, wid=""):
    for rx, k in ((KEYNOTE, "@keynote "), (PANEL, "@panel "), (INVITED, "@invited ")):
        if rx.search(title):
            return k, rx.sub("", title).strip(" -:") or title
    first, n = pages_of(pages)
    if year >= 2007 and n == 1 and re.fullmatch(r"\s*\d+\s*", pages or ""):
        return ONE_PAGE.get((wid, year), "@keynote "), title
    return "", title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", action="append", required=True)
    ap.add_argument("--books", action="append", default=[])
    ap.add_argument("--crossref", action="append", default=[],
                    help="papers found only in Crossref: dblp-like rows, crossref column = crossref:<workshop id>, "
                         "then the proceedings DOI and the date; authors joined to dblp ids by name")
    args = ap.parse_args()
    books = {}
    for path in args.books:
        for f in read_tsv(path):
            books[f[0]] = f[2] if len(f) > 2 else ""
    recs = collections.defaultdict(list)
    seen_keys = set()
    for path in args.dblp + args.crossref:
        for f in read_tsv(path):
            f = f + [""] * (10 - len(f))
            if f[7].startswith("crossref:"):
                books[f"{f[7]}:{f[0]}"] = (f[8], f[9])     # proceedings DOI, date
            if f[1] in seen_keys or f[2] == "Editorship":
                continue
            seen_keys.add(f[1])
            w = which(f)
            if w and w[0] in S and w[1] in S[w[0]]["editions"]:
                recs[w].append(f)
    places = hpdc_places()
    for wid, s in S.items():
        sub = REPO / wid / "data"
        (sub / "programs").mkdir(parents=True, exist_ok=True)
        for old in (sub / "programs").glob("*.txt"):
            old.unlink()
        spellings = collections.defaultdict(collections.Counter)
        for (w, y), fs in recs.items():
            if w == wid:
                for f in fs:
                    for a in html.unescape(f[4]).split(";"):
                        name, _, pid = a.rpartition("#") if "#" in a else (a, "", "")
                        if pid:
                            spellings[pid][SUFFIX.sub("", name).strip()] += 1
        main_name = {p: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for p, c in spellings.items()}
        pid_of = {}

        def person(a):
            name, _, pid = a.rpartition("#") if "#" in a else (a, "", "")
            shown = SUFFIX.sub("", name).strip()
            if not pid:
                return shown
            full = f"{main_name[pid]} {code(pid)}"
            pid_of[full] = pid
            return f"{shown} {{{full}}}"

        eds = []
        for k, year in enumerate(sorted(s["editions"]), start=1):
            num = s["editions"][year]
            fs = recs.get((wid, year), [])
            keys = sorted({f[7] for f in fs})
            in_book = any(re.fullmatch(r"conf/hpdc/\d{4}", x) for x in keys)
            cr = books.get(f"crossref:{wid}:{year}") if any(x.startswith("crossref:") for x in keys) else None
            title = " ".join(books.get(x, "") for x in keys if not re.fullmatch(r"conf/hpdc/\d{4}", x) and
                             not x.startswith("crossref:"))
            dates = cr[1] if cr else date_of(title)
            if not dates and year in BOOK_DATES:
                bd = BOOK_DATES[year]
                dates = bd.get(wid, "") if isinstance(bd, dict) else bd
            web = ""
            if cr:
                web = f"https://doi.org/{cr[0]}"
            elif keys:
                web = BOOK_WEB.get(year) if in_book else \
                    f"https://dblp.org/db/{'/'.join(keys[0].split('/')[:2])}/{keys[0].split('/')[2] if '/hpdc/' not in keys[0] else keys[0].split('/')[2][4:] + keys[0].split('/')[2][:4]}.html"
            body, left, seen = [], [], set()
            for f in sorted(fs, key=lambda f: (pages_of(f[5])[0], f[1])):
                t = clean_title(f[3])
                people = [person(a) for a in html.unescape(f[4]).split(";") if a]
                if FRONT.search(t) or not people:
                    left.append(f"# front matter or no authors, left out: {t}")
                    continue
                tk = re.sub(r"[^a-z0-9]", "", t.lower())
                if tk in seen:
                    continue
                seen.add(tk)
                kd, t = kind(t, f[5], year, wid)
                body.append(f"{kd}{t} | {'; '.join(people)}")
            ex = EXTRA.get((wid, year))
            if ex:
                for line in ex[1]:
                    # "BEFORE:<start of a title>|<line>" puts a session line before that paper
                    if line.startswith("BEFORE:"):
                        start, _, line = line[7:].partition("|")
                        at = next((i for i, b in enumerate(body) if b.startswith(start)), len(body))
                        body.insert(at, line)
                    else:
                        body.append(line)
                for full, pid in EXTRA_PIDS.items():
                    if any("{" + full + "}" in x for x in ex[1]):
                        pid_of[full] = pid
            prog = ""
            if body:
                prog = f"{wid}{year}.txt"
                head = [f"# {s['short'].split(' (')[0]} {year} (workshop no. {num}), held with HPDC {year}"]
                if cr:
                    head += [f"# source: https://api.crossref.org/works (the ACM records of the proceedings, DOI {cr[0]};"
                             " read 2026-12-20). dblp does not list this book.",
                             "# Authors are joined to dblp by their full name where dblp has exactly one person of that"
                             " name; the others are written by name only."]
                else:
                    head.append("# source: https://dblp.org/ (" + ", ".join(keys) + "; dblp XML dump https://dblp.org/xml/"
                                " of 2026-12-04, read 2026-12-20)")
                if in_book:
                    head.append(f"# The papers are printed in the HPDC {year} book; the workshop part was found by its"
                                " pages, read against the workshop programme (see tools/import_workshops.py).")
                if ex:
                    head.append(f"# programme: {ex[0]}")
                else:
                    head.append("# GAP: no sessions, session chairs or keynotes yet (programme not read).")
                (sub / "programs" / prog).write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
            eds.append({"n": k, "year": year, "num": num, "dates": dates, "place": places.get(year, ""),
                        "web": web, "program": prog, "checked": bool(dates and keys)})
        if not any(e["program"] for e in eds):
            print(f"{wid}: no papers, skipped")
            for p in (sub / "programs").glob("*"):
                p.unlink()
            continue
        write_meta(wid, s, eds, sub)
        write_people(sub, pid_of)
        n = sum(1 for e in eds if e["program"])
        print(f"{wid}: {n} of {len(eds)} editions with papers, {sum(len(recs.get((wid, e['year']), [])) for e in eds)} records")


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def write_meta(wid, s, eds, sub):
    short = s["short"]
    years = [e["year"] for e in eds]
    span = str(years[0]) if len(years) == 1 else f"{years[0]}-{years[-1]}"
    gaps = s["gaps"] or "the programmes (sessions, session chairs, keynotes) of most years."
    if s["gaps"]:
        gaps += " Also the programmes (sessions, session chairs, keynotes) of most years."
    atlas = (
        f"# Settings of the {short} atlas. The workshop was always held together with HPDC, so it has no repository\n"
        f"# of its own: it lives in the folder {wid}/ of the HPDC atlas, and its page is docs/{wid}/\n"
        f"# (build: ATLAS_SUB={wid}). Made by tools/import_workshops.py.\n"
        f"id: {wid}\n"
        f"short: {yaml.safe_dump(short, default_style='\"').strip()}\n"
        f"name: {yaml.safe_dump(s['name'], default_style='\"', width=1000).strip()}\n"
        "edition_word: workshop\n"
        "repo: https://github.com/ATLAS-science/HPDC_atlas\n"
        f"site: https://atlas-science.github.io/HPDC_atlas/{wid}/\n"
        "intro: >-\n"
        f"  Every circle is a person who gave a paper or a talk at {short.split(' (')[0]}, the {s['name'].split(' (')[0]}:\n"
        f"  {s['intro']}.\n"
        f"  It was held together with HPDC, the ACM International Symposium on High-Performance Parallel and\n"
        f"  Distributed Computing ({span}), and has its own organizers and programme committee.\n"
        "  A line joins two people who wrote a paper together; a thicker line means more joint papers.\n"
        "  The papers and their authors come from dblp, which gives every author an id of their own.\n"
        + (f"  {s['note']}\n" if s["note"] else "") +
        "# e-mail for suggestions and corrections, coded (base64) so that robots do not collect it;\n"
        "# the page shows it only when the button \"Suggestions & corrections\" is pressed\n"
        f"contact_code: {CONTACT}\n"
        "gaps: >-\n"
        f"  Not complete yet: {gaps}\n"
        "talks_note: >-\n"
        "  Keynotes and invited talks are shown with a label and counted apart from the papers; turn them off\n"
        "  with the box “talks, panels and session chairs”.\n")
    (sub / "atlas.yaml").write_text(atlas, encoding="utf-8")
    lines = [f"# All {short} workshops, held together with HPDC (the ACM International Symposium on High-Performance",
             "# Parallel and Distributed Computing), at the same place, on the days before it.",
             "#",
             "# n        entry number here (1, 2, 3...); the workshop's own number is in the programme file",
             "# year     year it took place",
             "# dates    dates of the workshop (from the dblp record of its proceedings; \"\" = not known yet)",
             "# place    city and country: the place of HPDC that year",
             "# web      the dblp page of the proceedings",
             "# program  the file in data/programs/ with its papers (\"\" = not in yet)",
             "# checked  true when the dates were read on the record of the proceedings",
             "# host     the conference it was held together with: always HPDC, so in the joint atlas its galaxy",
             "#          lies inside the HPDC galaxy",
             ""]
    for e in eds:
        lines.append("- {n: %d, year: %d, dates: \"%s\", place: \"%s\", web: \"%s\", program: \"%s\", checked: %s, host: hpdc}"
                     % (e["n"], e["year"], e["dates"], e["place"], e["web"], e["program"], str(e["checked"]).lower())
                     + f"   # {ordinal(e['num'])} {short.split(' (')[0]}")
    (sub / "workshops.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_people(sub, pid_of):
    from atlas_lib import name_key
    path = sub / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else (
        "# Our own checked decisions about people. Read by tools/build_atlas.py.\n"
        "# Almost every person here is a dblp person (tools/import_workshops.py writes the dblp id of every\n"
        "# author), so write here only what dblp gets wrong.\n#\n"
        "# same:      these ids are ONE person\n# different: these ids are DIFFERENT people\n"
        "# info:      extra facts for one person\n\nsame: []\ndifferent: []\ninfo:\n")
    head = text.split(MARK)[0].rstrip() + "\n"
    used = set()
    for p in (sub / "programs").glob("*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(m.group(1))
    body = [f"  - {{id: {name_key(full)}, dblp: \"{pid}\"}}" for full, pid in sorted(pid_of.items(), key=lambda x: name_key(x[0]))
            if full in used]
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
