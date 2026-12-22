"""Build the site: python build.py [source folder, default papers] [output folder, default .]
Each paper is <source>/<slug>.md with a front matter block (title, date, modes, summary)
and becomes <slug>.html. index.html lists every paper, newest first."""
import html, pathlib, re, sys
import markdown

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "papers")
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else ".")
CSS = (pathlib.Path(__file__).parent / "style.css").read_text(encoding="utf-8")
esc = html.escape


COLORS = {"Red": "r", "Blue": "b", "Green": "g", "Yellow": "y", "Purple": "p", "Black": "bk", "Gray": "gy"}
# One portrait stands in where a paper groups several colors or brothers together
FACES = {"Magikoopa": "magikoopa-b", "Any Bro": "bro-h", "Bro": "bro-h", "Noki": "noki-g", "Hammer Bro": "bro-h", "Fire Bro": "bro-f",
         "Boomerang Bro": "bro-b", "Dry Bones": "dry-bones-g", "Pianta": "pianta-r", "Bowser Jr": "bowser-jr"}
KNOWN = {f.stem for f in (pathlib.Path(__file__).parent / "img").glob("*.png")}


def face(name):
    """Portrait for a character name such as 'DK' or 'Noki (Green)', or '' if it isn't one."""
    name = name.strip().rstrip(".")
    m = re.fullmatch(r"(.+) \((\w+)\)", name)
    slug = FACES.get(name) or (m[1] + " " + COLORS.get(m[2], "?") if m else name).lower().replace(" ", "-")
    return f'<i class="c c-{slug}"></i>' if slug in KNOWN else ""


def portraits(body):
    """Put a portrait in front of the character in a table cell, alone ('DK', 'Mario, captain'), as a team ('DK, Yoshi'), as a matchup ('DK, Yoshi vs Birdo, Bowser') or in a list ('DK +0.18; Birdo +0.06')."""
    def cell(m):
        if ";" in m[2]:
            items = [re.fullmatch(r"\s*(.+?)( [+−]?[\d.]+)", x) for x in m[2].split(";")]
            if all(items) and all(face(i[1]) for i in items):
                return m[1] + " ".join(f'<span class="who">{face(i[1])}{i[1]}{i[2]}</span>' for i in items) + "</td>"
        sides = [side.split(", ") for side in m[2].split(" vs ")]
        if len(sides) == 2 and all(face(n) for side in sides for n in side):
            lines = ["".join(face(n) for n in side) + ", ".join(side) for side in sides]
            return m[1] + f'<span class="who side">{lines[0]}</span><span class="who side">{lines[1]}</span></td>'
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
    """Show 'value ± margin' as 'value (±margin)'. In tables, a cell is marked unclear when the margin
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


def group_columns(table):
    """Put a 'Top players' or 'Top matchups' column under one shared heading with the column it belongs to:
    | Superstars Off | Top players | becomes 'Superstars Off' over 'All' and 'Top players', with a line before each group."""
    heads = re.findall(r"<th>(.*?)</th>", table)
    top = lambda h: re.search(r"(?:^|[ ,])top (players|matchups)$", h, re.I)
    skip = lambda h: top(h) or "1500" in h or h.startswith("All")
    row1, row2, first, i, after = "", "", set(), 0, False
    while i < len(heads):
        pair = i > 0 and i + 1 < len(heads) and top(heads[i + 1]) and not skip(heads[i])
        if pair or after:
            first.add(i)
        cls = ' class="g"' if i in first else ""
        if pair:
            row1 += f'<th colspan="2" class="g top">{heads[i]}</th>'
            row2 += f'<th class="g">All</th><th>Top {top(heads[i + 1])[1].lower()}</th>'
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


papers = []
for f in sorted(src.glob("*.md")):
    _, meta, text = f.read_text(encoding="utf-8").split("---\n", 2)
    m = dict(line.split(": ", 1) for line in meta.strip().splitlines())
    body = markdown.markdown(text, extensions=["tables"])
    body = re.sub(r"<td>([^<]*;)", r'<td class="list">\1', body)
    body = portraits(margins(body))
    body = re.sub(r"<table>.*?</table>", lambda t: f'<div class="scroll">{group_columns(t[0])}</div>', body, flags=re.S)
    head = (f'<p class="back"><a href="index.html">All papers</a></p>{faces(m)}<h1>{esc(m["title"])}</h1>'
            f'<p class="meta">VicklessFalcon · {esc(m["date"])} · {esc(m["modes"])}</p>'
            f'<section class="abstract"><h2>Summary</h2><p>{esc(m["summary"])}</p></section>')
    (out / f"{f.stem}.html").write_text(page(m["title"], m["summary"], head + body), encoding="utf-8")
    papers.append((m["date"], f.stem, m))

papers.sort(key=lambda p: p[:2], reverse=True)
items = "".join(f'<li>{faces(m)}<h2><a href="{s}.html">{esc(m["title"])}</a></h2><p class="meta">{esc(d)} · {esc(m["modes"])}</p>'
                f'<p>{esc(m["summary"])}</p></li>' for d, s, m in papers)
intro = "Research on how Mario Superstar Baseball works and how it is played, measured from Project Rio netplay games."
(out / "index.html").write_text(page("Mario Superstar Baseball research papers", intro,
    f"<h1>Mario Superstar Baseball research papers</h1><p>{intro}</p>"
    + (f'<ul class="papers">{items}</ul>' if items else "<p>The first papers are on the way.</p>")), encoding="utf-8")
print(f"{len(papers)} papers built")
