"""Write the programme files of the HPDC atlas from dblp.

HPDC, the International Symposium on High-Performance Parallel and Distributed Computing, began in 1992
in Syracuse as the "International Symposium on High Performance Distributed Computing", an IEEE meeting
(IEEE Computer Society proceedings 1992-2006). From 2007 the proceedings are published by ACM, and from
2012 the name says "High-Performance PARALLEL and Distributed Computing". The short name HPDC and the count
run on: HPDC-1 = 1992, HPDC-15 = 2006, HPDC-35 = 2026.

The papers are not copied by hand: they come from dblp, which lists every paper with its authors and
gives every author a *dblp person id* ("pid"). Two people with the same name have different pids
(dblp prints them "Gang Li 0015", "Gang Li 0001"), so the pid tells people apart better than the name.

Input file (made once from the dblp XML dump https://dblp.org/xml/; it is not kept in this repository):
  dblp tsv   one line per dblp record, TAB-separated: year, dblp key, dblp type, title, authors, pages,
             doi, crossref (the dblp key of the book). Authors are "Name#pid" joined by ";".
             Records of conf/hpdc/ (https://dblp.org/db/conf/hpdc/).
dblp keeps the workshops held with HPDC under the same name (conf/hpdc/2013sciencecloud ...); they are
left out here: only the books conf/hpdc/<year> (and conf/hpdc/2018p, the posters of 2018) are HPDC itself.
In 2010, 2025 and 2026 one book holds the symposium and papers of its workshops; the workshop part is
left out here: 2010 pages 367-863 (ScienceCloud, MapReduce, ECMLS, DIDC, LSAP, ...), 2025 articles 35-52,
2026 pages 620-826. In 2024 the book also holds the EU projects track of HPDC (pages 373-420, kept) and
the short texts of the tutorials (pages 348-357, written as talks).

Run:  python3 tools/import_dblp.py --dblp dblp-hpdc-all.tsv
It writes data/programs/hpdc<year>.txt and the dblp ids of all people at the end of data/people.yaml
(after the line "# dblp ids, written by tools/import_dblp.py").

How a person is written in a programme file: "Gang Li {Gang Li Dblpgcxccffyfb}".
The page shows the name as dblp prints it, without the number ("Gang Li").
The part in braces is the person's id: the name plus the dblp pid written in letters
(digits 0-9 -> a-j, "/" -> x, "-" -> y). So every dblp person is exactly one circle.

Kinds: keynotes, invited talks, tutorials and panels printed in the proceedings are marked as such; a
one-page abstract without a page range (ACM, from 2007) is a keynote, and the one- or two-page texts of
1992-1997 are invited talks (overviews by invited speakers; there were no poster sessions). Posters: the two-page abstracts
(and the "POSTER:" papers of 2018, and the poster book of 2018) are written under "@session Posters" and so
counted as posters; also the four-page posters of 2010 (pages 280-366) and the three-page posters of 2024
(pages 358-372), 2025 (articles 26-34) and 2026 (pages 549-619).
"""
import argparse
import collections
import html
import pathlib
import re

from atlas_lib import DATA, PROGRAMS, config, name_key, title_key

MARK = "# dblp ids, written by tools/import_dblp.py (do not edit by hand below this line)"
CONF = config()["id"]
SHORT = config()["short"]
SUFFIX = re.compile(r"\s+\d{4}$")          # dblp homonym number: "Gang Li 0015"
BOOK = re.compile(r"^conf/hpdc/(\d{4})(p?)$")
# first page (ACM article number in 2025) of the workshops in the book of that year
WORKSHOPS_FROM = {2010: 367, 2025: 35, 2026: 620}
POSTER_PAGES = {2010: (280, 366), 2024: (358, 372), 2025: (26, 34), 2026: (549, 619)}
TUTORIAL_PAGES = {2024: (348, 357)}        # the short texts of the tutorials of 2024
FRONT = re.compile(r"^(foreword|preface|front matter|message from|session details|keynote$|"
                   r"organizing committee|program committee|author index)", re.I)
KEYNOTE = re.compile(r"^keynote( address| talk)?\s*\d*\s*[:-]?\s*", re.I)
INVITED = re.compile(r"^invited (talk|paper)s?\s*[:-]\s*|\(invited[^)]*\)", re.I)
TUTORIAL = re.compile(r"^tutorial\s*[IVX\d]*\s*[:-]\s*|^tutorial on\b\s*", re.I)
PANEL = re.compile(r"^panel\s*(session)?\s*[:-]\s*", re.I)
POSTER = re.compile(r"^poster\s*:\s*", re.I)


def code(pid):
    out = []
    for c in pid.lower():
        if c.isdigit():
            out.append("abcdefghij"[int(c)])
        elif c.isalpha():
            out.append(c)
        elif c == "/":
            out.append("x")
        else:
            out.append("y")
    return "Dblp" + "".join(out)


def clean_title(t):
    t = html.unescape(t).strip().replace("|", "/")
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\s+", " ", t)
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t and t[:1] in "@#":
        t = "\u200b" + t     # a title may not start like a command or a comment
    return t


def pages_of(pages):
    """(first page, number of pages); pages may be "12-15", "127-" or "3"; for ACM article numbers
    ("49:1-49:5") the first "page" is the article number (49)."""
    p = (pages or "").strip()
    m = re.match(r"(\d+):(\d+)\s*-\s*\d+:(\d+)$", p)
    if m:
        return int(m.group(1)), int(m.group(3)) - int(m.group(2)) + 1
    m = re.match(r"(?:\d+:)?(\d+)\s*-\s*(?:\d+:)?(\d+)$", p)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return a, (b - a + 1 if b >= a else 99)
    m = re.match(r"(?:\d+:)?(\d+)", p)
    return (int(m.group(1)), 1 if re.fullmatch(r"\d+", p) else 99) if m else (10 ** 6, 99)


def read_tsv(path):
    return [l.split("\t") for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def kind_of(title, pages, year, poster_book):
    """(kind prefix, title without its label, poster?)"""
    tp = TUTORIAL_PAGES.get(year)
    if tp and tp[0] <= pages_of(pages)[0] <= tp[1]:
        return "@talk ", title, False
    if TUTORIAL.search(title):
        t = TUTORIAL.sub("", title).strip(" -:") if not title.lower().startswith("tutorial on") else title
        return "@talk ", t or title, False
    for rx, kind in ((KEYNOTE, "@keynote "), (PANEL, "@panel "), (INVITED, "@invited ")):
        if rx.search(title):
            return kind, rx.sub("", title).strip(" -:") or title, False
    if POSTER.search(title):
        return "", POSTER.sub("", title), True
    if poster_book:
        return "", title, True
    first, n = pages_of(pages)
    if year >= 2007 and n == 1 and re.fullmatch(r"\s*\d+\s*", pages or ""):
        return "@keynote ", title, False
    if year <= 1997 and n <= 2:      # the short texts of 1992-1997 are invited talks (no poster sessions yet)
        return "@invited ", title, False
    lo_hi = POSTER_PAGES.get(year)
    if n <= 2 or (lo_hi and lo_hi[0] <= first <= lo_hi[1]):
        return "", title, True
    return "", title, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", required=True)
    args = ap.parse_args()
    lines = []
    for f in read_tsv(args.dblp):
        f = f + [""] * (8 - len(f))
        m = BOOK.match(f[7])
        if not m:
            continue
        year = int(m.group(1))
        if year in WORKSHOPS_FROM and pages_of(f[5])[0] >= WORKSHOPS_FROM[year]:
            continue
        lines.append(f)
    # one id per dblp person, even when papers print the name in two ways: the most used spelling
    spellings = collections.defaultdict(collections.Counter)
    for f in lines:
        for a in html.unescape(f[4]).split(";"):
            if a:
                name, _, pid = a.rpartition("#")
                if pid:
                    spellings[pid][SUFFIX.sub("", name).strip()] += 1
    main_name = {pid: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for pid, c in spellings.items()}
    pid_of = {}

    def person(a):
        name, _, pid = a.rpartition("#")
        shown = SUFFIX.sub("", name).strip()
        if not pid:
            return shown
        full = f"{main_name[pid]} {code(pid)}"
        pid_of[name_key(full)] = pid
        return f"{shown} {{{full}}}"

    by_year = collections.defaultdict(list)
    for f in lines:
        by_year[int(BOOK.match(f[7]).group(1))].append(f)
    for year in sorted(by_year):
        recs = by_year[year]
        books = sorted({f[7] for f in recs})
        head = [f"# {SHORT} {year} (HPDC-{year - 1991})",
                "# source: https://dblp.org/db/conf/hpdc/ (" + ", ".join(books) + ")",
                "#   (dblp XML dump https://dblp.org/xml/ of 2026-12-04, read 2026-12-19)",
                "# checked 2026-12-19 against OpenAlex and Crossref (the records of the IEEE and ACM proceedings):"
                " dblp lists every paper.",
                "# All papers of the proceedings, in the order of their first pages."]
        if year in WORKSHOPS_FROM:
            head.append(f"# The book of {year} also holds the workshops held with HPDC (pages {WORKSHOPS_FROM[year]} and"
                        " later); they are not papers of HPDC and are left out here.")
        head.append("# GAP: no sessions or session chairs (the proceedings list the papers only).")
        body, left, seen, posters = [], [], set(), []
        for f in sorted(recs, key=lambda f: (f[7].endswith("p"), pages_of(f[5])[0], f[1])):
            key, typ, title, authors, pages = f[1], f[2], f[3], f[4], f[5]
            title = clean_title(title)
            if typ == "Editorship":
                continue
            people = [person(a) for a in html.unescape(authors).split(";") if a]
            if FRONT.search(title):
                left.append(f"# front matter, not a paper: {title}")
                continue
            if not people:
                left.append(f"# no authors, left out: {title}")
                continue
            tk = title_key(title)
            if tk in seen:
                left.append(f"# listed twice, kept once: {title}")
                continue
            seen.add(tk)
            kind, title, is_poster = kind_of(title, pages, year, f[7].endswith("p"))
            line = f"{kind}{title} | {'; '.join(people)}"
            (posters if is_poster else body).append(line)
        if posters:
            body += ["@session Posters |"] + posters
        (PROGRAMS / f"{CONF}{year}.txt").write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
        print(f"{CONF}{year}.txt: {len(body) - (1 if posters else 0)} items ({len(posters)} posters), {len(left)} left out")
    # dblp ids of every person in every programme file
    path = DATA / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    head = text.split(MARK)[0].rstrip() + "\n\n"
    old = {}
    for m in re.finditer(r"- \{id: (name:[a-z0-9-]+), dblp: \"([^\"]+)\"\}", text.split(MARK)[1] if MARK in text else ""):
        old[m.group(1)] = m.group(2)
    old.update(pid_of)
    used = set()
    for p in PROGRAMS.glob(f"{CONF}*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(name_key(m.group(1)))
    body = [f"  - {{id: {k}, dblp: \"{old[k]}\"}}" for k in sorted(used) if k in old]
    if "info:" not in head:
        head += "info:\n"
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"people.yaml: {len(body)} dblp ids")


if __name__ == "__main__":
    main()
