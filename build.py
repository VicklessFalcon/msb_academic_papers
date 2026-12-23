"""Build the site: python build.py [source folder, default papers] [output folder, default .]
Each paper is <source>/<slug>.md with a front matter block (title, date, modes, summary, and an optional order)
and becomes <slug>.html. index.html lists every paper, newest first, then by order."""
import html, math, pathlib, re, sys
import markdown

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "papers")
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ".")
CSS = (pathlib.Path(__file__).parent / "style.css").read_text(encoding="utf-8")
esc = html.escape


COLORS = {"Red": "r", "Blue": "b", "Green": "g", "Yellow": "y", "Purple": "p", "Black": "bk", "Gray": "gy"}
# One portrait stands in where a paper groups several colors or brothers together
FACES = {"Magikoopa": "magikoopa-b", "Toad": "toad-r", "Shy Guy": "shy-guy-r", "Any Bro": "bro-h", "Bro": "bro-h", "Noki": "noki-g", "Hammer Bro": "bro-h", "Fire Bro": "bro-f",
         "Boomerang Bro": "bro-b", "Dry Bones": "dry-bones-g", "Paratroopa": "paratroopa-g", "Pianta": "pianta-r", "Lefty Pianta": "pianta-r", "Righty Pianta": "pianta-r", "Righty Red Pianta": "pianta-r", "Bowser Jr": "bowser-jr"}
KNOWN = {f.stem for f in (pathlib.Path(__file__).parent / "img").glob("*.png")}


def face(name):
    """Portrait for a character name such as 'DK' or 'Noki (Green)', or '' if it isn't one."""
    name = name.strip().rstrip(".")
    name = re.sub(r" \((star|slap|charge)\)$", "", name)
    m = re.fullmatch(r"(.+) \((\w+)\)", name)
    slug = FACES.get(name) or (m[1] + " " + COLORS.get(m[2], "?") if m else name).lower().replace(" ", "-")
    return f'<i class="c c-{slug}"></i>' if slug in KNOWN else ""


def portraits(body):
    """Put a portrait in front of the character in a table cell, alone ('DK', 'Mario, captain'), as a team ('DK, Yoshi') or in a list ('DK +0.18; Birdo +0.06')."""
    def cell(m):
        if ";" in m[2]:
            items = [re.fullmatch(r"\s*(.+?)( [+−]?[\d.]+)", x) for x in m[2].split(";")]
            if all(items) and all(face(i[1]) for i in items):
                return m[1] + " ".join(f'<span class="who">{face(i[1])}{i[1]}{i[2]}</span>' for i in items) + "</td>"
        parts = m[2].split(", ")
        if len(parts) > 1 and all(face(n) for n in parts):
            return m[1] + f'<span class="team">{"".join(face(n) for n in parts)}</span>{m[2]}</td>'
        return m[1] + face(parts[0]) + m[2] + "</td>"
    return re.sub(r"(<td[^>]*>)([^<]+)</td>", cell, body)


def faces(meta):
    row = "".join(face(n) for n in meta.get("characters", "").split(", ") if n)
    return f'<p class="faces">{row}</p>' if row else ""


def page(title, summary, body):
    used = sorted(set(re.findall(r'class="c c-([\w-]+)"', body)))
    pics = "".join(f".c-{u} {{ background-image: url(img/{u}.png); }}\n" for u in used)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(summary)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lalezar&display=swap">
<style>
{CSS}{pics}</style></head><body><main>
{body}
<footer>Fan-made research using data from the Project Rio community database. Not affiliated with Nintendo or Project Rio. Stats are defined in the <a href="https://vicklessfalcon.github.io/msb_stats_glossary/">stats glossary</a>.</footer>
</main></body></html>
"""


def margins(body):
    """Show 'value ± margin' as 'value (±margin)'. In tables, a cell is shaded (class unclear) when the margin
    is at least as big as a signed value, or at least a third of a plain one."""
    pair = r"([+−]?\d+(?:\.\d+)?%?) ± (\d+(?:\.\d+)?)"
    num = lambda v: abs(float(v.strip("+−%")))

    def cell(m):
        signed = m[1][0] in "+−" or num(m[1]) == 0
        loose = float(m[2]) >= num(m[1]) / (1 if signed else 3)
        cls = ' class="unclear"' if loose else ""
        return f'<td{cls}>{m[1]} <small>(±{m[2]})</small></td>'

    body = re.sub(rf"<td>{pair}</td>", cell, body)
    return re.sub(pair, r"\1 (±\2)", body)


def color_numbers(body):
    """Color the gains and losses in a table that has a line like this above it:
    <!-- color: 6 7 -->                               columns 6 and 7, counted from 1; more is good (green), less is bad (orange)
    <!-- color: 6 7, fewer is better -->              the other way around
    <!-- color: 2 3, fewer is better: Foul balls -->  the other way around only in these rows (separate several with ;)
    <!-- color: 3- 5 6 -->                            the other way around only in column 3
    A number stays plain when it has no + or −, when it is within its margin or, in a column's numbers without one, under a fifth of the biggest."""
    value = re.compile(r">([+−][\d.]+)%?(?: (?:<small>)?\(±([\d.]+)\))?")

    def table(m):
        cols, flip, fewer, only = [int(c.rstrip('-')) - 1 for c in m[1].split()], {int(c[:-1]) - 1 for c in m[1].split() if c.endswith('-')}, bool(m[2]), [r.strip() for r in (m[3] or "").split(";") if r.strip()]
        rows = [re.findall(r"<td[^>]*>.*?</td>", r, re.S) for r in re.findall(r"<tr>\s*<td.*?</tr>", m[4], re.S)]
        found = {(i, c): value.search(re.sub(r"<i .*?</i>", "", r[c])) for i, r in enumerate(rows) for c in cols}
        num = {k: float(v[1].replace("−", "-")) for k, v in found.items() if v}
        most = {c: max((abs(v) for (i, k), v in num.items() if k == c and not found[i, k][2]), default=0) for c in cols}
        for (i, c), v in num.items():
            margin = found[i, c][2]
            if abs(v) <= float(margin) if margin else abs(v) < most[c] / 5 or v == 0:
                continue
            down = fewer and (not only or re.sub("<.*?>", "", rows[i][0]) in only) or c in flip
            tag = "good" if (v > 0) != down else "bad"
            rows[i][c] = re.sub(r'<td(?: class="([^"]*)")?', lambda t: f'<td class="{(t[1] + " " if t[1] else "") + tag}"', rows[i][c], count=1)
        done = iter(rows)
        return re.sub(r"<tr>\s*<td.*?</tr>", lambda _: "<tr>" + "".join(next(done)) + "</tr>", m[4], flags=re.S)

    return re.sub(r"<!-- color: (\d+-?(?: \d+-?)*)(, fewer is better(?:: (.*?))?)? -->\s*(<table>.*?</table>)", table, body, flags=re.S)


def group_columns(table):
    """Put a 'Top players' or 'Top matchups' column under one shared heading with the column it belongs to:
    | Superstars Off | Top players | becomes 'Superstars Off' over 'All' and 'Top players', with a line before each group.
    | OPS, under 1500 | OPS, top players | becomes 'OPS' over 'Under 1500' and 'Top players'."""
    heads = re.findall(r"<th>(.*?)</th>", table)
    top = lambda h: re.search(r"(?:^|[ ,])top (players|matchups)$", h, re.I)
    skip = lambda h: top(h) or ("1500" in h and not h.endswith(", under 1500")) or h.startswith("All")
    row1, row2, first, i, after = "", "", set(), 0, False
    while i < len(heads):
        pair = i > 0 and i + 1 < len(heads) and top(heads[i + 1]) and not skip(heads[i])
        if pair or after:
            first.add(i)
        cls = ' class="g"' if i in first else ""
        if pair:
            name, _, other = heads[i].partition(", ")
            if other not in ("everyone else", "under 1500"):
                name, other = heads[i], "all"
            row1 += f'<th colspan="2" class="g top">{name}</th>'
            row2 += f'<th class="g">{other.capitalize()}</th><th>Top {top(heads[i + 1])[1].lower()}</th>'
            i, after = i + 2, True
        else:
            row1 += f'<th rowspan="2"{cls}>{heads[i]}</th>'
            i, after = i + 1, False
    if not row2:
        return table
    table = re.sub(r"<thead>.*?</thead>", lambda _: f"<thead><tr>{row1}</tr><tr>{row2}</tr></thead>", table, flags=re.S)

    def mark(row):
        n = iter(range(99))
        def cell(m):
            if next(n) not in first:
                return m[0]
            return '<td class="g ' + m[1] + '"' if m[1] else '<td class="g"'
        return re.sub(r'<td(?: class="([^"]*)")?', cell, row[0])

    return re.sub(r"<tr>\s*<td.*?</tr>", mark, table, flags=re.S)


def spider(m):
    """Draw <p class="spider" data-a="Name" data-b="Compared with">Discipline 78 71; Power 71 70</p> as a spider chart, 0 at the centre and 100 at the edge."""
    cls, a, b, text = m.groups()
    axes = [re.fullmatch(r"\s*(.+?) (\d+) (\d+)", x).groups() for x in text.split(";")]
    turn = [2 * math.pi * i / len(axes) for i in range(len(axes))]
    at = lambda i, v: (round(172 + math.sin(turn[i]) * v * .85, 1), round(132 - math.cos(turn[i]) * v * .85, 1))
    shape = lambda vs: " ".join("%s,%s" % at(i, v) for i, v in enumerate(vs))
    va, vb = [int(x[1]) for x in axes], [int(x[2]) for x in axes]
    svg = "".join(f'<polygon class="ring" points="{shape([r] * len(axes))}"/>' for r in (25, 50, 75, 100))
    svg += "".join('<line class="ring" x1="172" y1="132" x2="%s" y2="%s"/>' % at(i, 100) for i in range(len(axes)))
    svg += f'<polygon class="b" points="{shape(vb)}"/><polygon class="a" points="{shape(va)}"/>'
    for i, (name, x, y) in enumerate(axes):
        (px, py), (lx, ly) = at(i, int(x)), at(i, 112)
        side = "middle" if abs(lx - 172) < 12 else "start" if lx > 172 else "end"
        ly += -8 if ly < 60 else 6 if ly > 204 else -2
        svg += (f'<g><title>{name}: {a} {x}, {b.lower()} {y}</title><circle class="dot" cx="{px}" cy="{py}" r="3.5"/><circle class="hit" cx="{px}" cy="{py}" r="12"/>'
                f'<text x="{lx}" y="{ly}" text-anchor="{side}">{name}<tspan class="v" x="{lx}" dy="14">{x}{f' / {y}' if 'big' in cls else ''}</tspan></text></g>')
    label = f"{a} compared with {b.lower()}: " + ", ".join(f"{n} {x} against {y}" for n, x, y in axes)
    cap = f"<figcaption>{a}</figcaption>" if "big" in cls else ""
    return f'<figure class="{cls}">{cap}<svg viewBox="-10 8 354 246" role="img" aria-label="{esc(label)}">{svg}</svg></figure>'


papers = []
for f in sorted(src.glob("*.md")):
    _, meta, text = f.read_text(encoding="utf-8").split("---\n", 2)
    m = dict(line.split(": ", 1) for line in meta.strip().splitlines())
    body = markdown.markdown(text, extensions=["tables"])
    body = re.sub(r"<td>([^<]*;)", r'<td class="list">\1', body)
    body = color_numbers(portraits(margins(body)))
    body = re.sub(r'<p class="(spider[^"]*)" data-a="([^"]*)" data-b="([^"]*)">(.*?)</p>', spider, body, flags=re.S)
    body = re.sub(r"<table>.*?</table>", lambda t: f'<div class="scroll">{group_columns(t[0])}</div>', body, flags=re.S)
    head = (f'<p class="back"><a href="index.html">All papers</a></p>{faces(m)}<h1>{esc(m["title"])}</h1>'
            f'<p class="meta">VicklessFalcon · {esc(m["date"])} · {esc(m["modes"])}</p>'
            f'<section class="abstract"><h2>Summary</h2><p>{esc(m["summary"])}</p></section>')
    (out / f"{f.stem}.html").write_text(page(m["title"], m["summary"], head + body), encoding="utf-8")
    papers.append((m["date"], f.stem, m))

papers.sort(key=lambda p: int(p[2].get("order", 0)))
papers.sort(key=lambda p: p[0], reverse=True)
items = "".join(f'<li>{faces(m)}<h2><a href="{s}.html">{esc(m["title"])}</a></h2><p class="meta">{esc(d)} · {esc(m["modes"])}</p>'
                f'<p>{esc(m["summary"])}</p></li>' for d, s, m in papers)
intro = "Research on how Mario Superstar Baseball works and how it is played, measured from Project Rio netplay games."
(out / "index.html").write_text(page("Mario Superstar Baseball research papers", intro,
    f"<h1>Mario Superstar Baseball research papers</h1><p>{intro}</p>"
    + (f'<ul class="papers">{items}</ul>' if items else "<p>The first papers are on the way.</p>")), encoding="utf-8")
print(f"{len(papers)} papers built")
