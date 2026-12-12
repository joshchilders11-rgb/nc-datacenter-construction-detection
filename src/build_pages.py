"""Build the docs/ folder for GitHub Pages: the interactive results map and a simple index.

    python src/build_pages.py

Run it after `python src/check_map.py --public` and `python src/build_readme.py`. The index
sentence is the same generated one-line result the README numbers come from; colors come
from style/palette.py. This script does not switch GitHub Pages on.
"""
import html
import shutil
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(PROJECT / "style"))
import build_css  # noqa: E402
import build_readme  # noqa: E402

DOCS = PROJECT / "docs"
REPO = "https://github.com/joshchilders11-rgb/nc-datacenter-construction-detection"
TITLE = "Did satellites see the clearing? North Carolina data-center sites"
FIGURES = (("statewide_map.png", "Each site, colored by what the satellite rule found on its parcel."),
           ("validation.png", "The rule against sites with a construction date on the public record and against undeveloped parcels."))


def index_html():
    result = html.escape(build_readme.one_line(build_readme.values()), quote=False)
    figs = "\n".join(f'<figure><a href="assets/{n}"><img src="assets/{n}" alt="{html.escape(c)}"></a><figcaption>{html.escape(c)}</figcaption></figure>'
                     for n, c in FIGURES)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<link rel="stylesheet" href="assets/palette.css">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<main>
<h1>{TITLE}</h1>
<p class="lede">{result}</p>
<p><a class="button" href="results_map.html">Open the interactive map</a></p>
<p>The map shows every site with its result and the records behind it. Its base maps come from USGS The National Map, so it needs a connection.
A "not detected" on the map is not evidence that nothing was built: the rule missed most of the sites known to be under construction.</p>
{figs}
<p><a href="{REPO}">Full write-up, data, code and tests on GitHub</a></p>
</main>
</body>
</html>
"""


def main(argv):
    assets = DOCS / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "palette.css").write_text(build_css.css_variables())
    shutil.copyfile(PROJECT / "style" / "site.css", assets / "site.css")
    for name, _ in FIGURES:
        shutil.copyfile(PROJECT / "outputs" / "figures" / name, assets / name)
    shutil.copyfile(PROJECT / "outputs" / "results_map.html", DOCS / "results_map.html")
    (DOCS / ".nojekyll").write_text("")
    (DOCS / "index.html").write_text(index_html())
    print(f"wrote {DOCS / 'index.html'} and {DOCS / 'results_map.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
