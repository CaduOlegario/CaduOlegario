#!/usr/bin/env python3
"""Draw assets/contributions.svg: every year of contributions, with a snake on the last one. Stdlib only."""
import json
import os
import pathlib
import subprocess
import urllib.request

USER = os.environ.get("GH_USER", "CaduOlegario")
LEVELS = {
    "NONE": "#383a4a",
    "FIRST_QUARTILE": "#534878",
    "SECOND_QUARTILE": "#7560ab",
    "THIRD_QUARTILE": "#9b7ad8",
    "FOURTH_QUARTILE": "#c9a4ff",
}
STEP, CELL, LEFT = 15, 12, 62
SECONDS = 24
CALENDAR = "contributionCalendar{totalContributions weeks{contributionDays{weekday contributionLevel}}}"


def query(text):
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": text}).encode(),
            headers={"Authorization": f"bearer {token}"},
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            payload = json.load(response)
    else:
        result = subprocess.run(["gh", "api", "graphql", "-f", f"query={text}"], capture_output=True, text=True, check=True)
        payload = json.loads(result.stdout)
    if payload.get("errors"):
        raise SystemExit(payload["errors"])
    return payload["data"]["user"]


def calendar(period=""):
    args = f"({period})" if period else ""
    text = f'{{user(login:"{USER}"){{contributionsCollection{args}{{{CALENDAR}}}}}}}'
    return query(text)["contributionsCollection"]["contributionCalendar"]


def cells(data, top):
    for column, week in enumerate(data["weeks"]):
        for day in week["contributionDays"]:
            yield LEFT + column * STEP, top + day["weekday"] * STEP, LEVELS[day["contributionLevel"]], column, day["weekday"]


def square(x, y, color, inner=""):
    return f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{color}">{inner}</rect>'


def snake_layer(data, top):
    """Cells fade when the head reaches them; five segments follow a serpentine path."""
    weeks = len(data["weeks"])
    total = weeks * 7
    out = []
    for x, y, color, column, row in cells(data, top):
        if color == LEVELS["NONE"]:
            out.append(square(x, y, color))
            continue
        order = column * 7 + (row if column % 2 == 0 else 6 - row)
        moment = max(0.001, min(0.985, order / total))
        animation = (
            f'<animate attributeName="fill" dur="{SECONDS}s" repeatCount="indefinite" calcMode="discrete" '
            f'values="{color};{LEVELS["NONE"]};{color}" keyTimes="0;{moment:.4f};0.99"/>'
        )
        out.append(square(x, y, color, animation))
    points = []
    for column in range(weeks):
        rows = range(7) if column % 2 == 0 else range(6, -1, -1)
        points += [f"{LEFT + column * STEP},{top + row * STEP}" for row in rows]
    path = "M" + " L".join(points)
    for segment in range(5):
        delay = segment * SECONDS / total
        out.append(
            f'<rect width="{CELL}" height="{CELL}" rx="4" fill="#ff79c6" opacity="{1 - segment * 0.16:.2f}">'
            f'<animateMotion dur="{SECONDS}s" repeatCount="indefinite" begin="{delay - SECONDS:.3f}s" path="{path}"/></rect>'
        )
    return "".join(out)


def main():
    text = f'{{user(login:"{USER}"){{contributionsCollection{{contributionYears}}}}}}'
    years = query(text)["contributionsCollection"]["contributionYears"]
    history = {y: calendar(f'from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"') for y in years}
    last = calendar()
    grand = sum(data["totalContributions"] for data in history.values())

    def fmt(number):
        return f"{number:,}".replace(",", ".")

    width = LEFT + 53 * STEP + 24
    body, y = [], 40

    def title(label, detail, top):
        body.append(
            f'<text x="{LEFT}" y="{top}" font-size="15" font-weight="700" fill="#f8f8f2">{label}'
            f'<tspan font-weight="400" fill="#9ea8c7" dx="10">{detail}</tspan></text>'
        )

    title("Últimos 12 meses", f'{fmt(last["totalContributions"])} contribuições, privadas incluídas', y)
    body.append(snake_layer(last, y + 14))
    y += 14 + 7 * STEP + 40

    title("Desde o começo", f"{fmt(grand)} contribuições desde {min(years)}", y)
    y += 14
    for year in sorted(years, reverse=True):
        body.append(f'<text x="16" y="{y + 4 * STEP}" font-size="13" fill="#9ea8c7">{year}</text>')
        body += [square(x, cy, color) for x, cy, color, _, _ in cells(history[year], y)]
        y += 7 * STEP + 14

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{y + 8}" viewBox="0 0 {width} {y + 8}" '
        f'role="img" aria-label="Gráfico de contribuições de {USER}" font-family="Segoe UI,Helvetica,Arial,sans-serif">'
        f'<rect width="{width}" height="{y + 8}" rx="12" fill="#282a36" stroke="#44475a"/>{"".join(body)}</svg>'
    )
    out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"
    out.write_text(svg, encoding="utf-8")
    print(out, len(svg), "bytes,", last["totalContributions"], "last year,", grand, "total")


if __name__ == "__main__":
    main()
