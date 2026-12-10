#!/usr/bin/env python3
"""Genera la pagina HTML di uno scritto a partire dal sorgente Markdown.

Uso:  python3 _scritti/build.py _scritti/<slug>.md

Il sorgente comincia con titolo (#), sottotitolo (##) e un blocco di metadati
in grassetto (**Autore:**, **Versione:**, ...). Questi vanno nell'intestazione
della pagina; il resto, da "## Abstract" in poi, diventa il corpo dell'articolo.

Le formule ($...$ e $$...$$) diventano MathML, senza JavaScript. Se accanto
all'HTML esiste scritti/<slug>.pdf, la pagina offre anche il download del PDF.

La pagina finisce in scritti/<slug>.html. Navbar e blocco contatti sono presi da
scritti.html, cosi' restano allineati al resto del sito. La cartella _scritti/
inizia con underscore e Jekyll non la pubblica.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://digitaldavide.me"
CSS_VERSION = "20261210"  # aggiornare quando cambia brand.css


def parse_front(md):
    lines = md.split("\n")
    title = lines[0].lstrip("# ").strip()
    subtitle = lines[2].lstrip("# ").strip()
    meta = {}
    i = 3
    while not lines[i].startswith("## "):
        m = re.match(r"\*\*(.+?):\*\*\s*(.+?)\s*$", lines[i])
        if m:
            meta[m.group(1)] = m.group(2)
        i += 1
    return title, subtitle, meta, "\n".join(lines[i:])


def pandoc(body_md):
    tpl = ROOT / "_scritti" / "pandoc.tpl"
    out = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "html5", "--mathml", "--toc", "--toc-depth=2",
         "--template", str(tpl), "--wrap=none"],
        input=body_md, capture_output=True, text=True, check=True).stdout
    toc, body = out.split("<!--BODY-->")
    return toc.strip(), body.strip()


def chrome(slug, title, desc):
    """Testa e coda del sito, prese da scritti.html e adattate a una sottocartella."""
    src = (ROOT / "scritti.html").read_text()
    head = src[:src.index("\t\t<!-- Intestazione -->")]
    tail = src[src.index("\t\t<!-- Contact -->"):]

    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)} — Davide Carboni</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*" />',
                  f'<meta name="description" content="{html.escape(desc)}" />', head)
    head = head.replace('\t\t<meta name="robots" content="noindex" />\n', "")
    url = f"{SITE}/scritti/{slug}.html"
    head = head.replace(f"{SITE}/scritti.html", url)
    head = head.replace('<meta property="og:type" content="website" />',
                        '<meta property="og:type" content="article" />')
    head = re.sub(r'<meta property="og:title" content="[^"]*" />',
                  f'<meta property="og:title" content="{html.escape(title)}" />', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*" />',
                  f'<meta property="og:description" content="{html.escape(desc)}" />', head)
    # la voce Scritti resta attiva ma punta alla pagina indice
    head = head.replace('href="scritti.html" class="active"', 'href="/scritti.html" class="active"')

    # percorsi relativi -> assoluti, la pagina sta in /scritti/
    def absolutize(s):
        return re.sub(r'(href|src)="(?!https?:|mailto:|tel:|/|#)([^"]+)"', r'\1="/\2"', s)

    head, tail = absolutize(head), absolutize(tail)
    # versione del CSS nel link: evita che il browser usi un brand.css in cache
    head = re.sub(r'href="/assets/css/brand\.css(\?v=\w+)?"', f'href="/assets/css/brand.css?v={CSS_VERSION}"', head)
    # un solo <article> nella pagina: quello dello scritto (aiuta la modalita' lettura)
    tail = tail.replace('<article id="contact"', '<section id="contact"', 1)
    tail = tail.replace("\t\t\t</article>\n\n\t\t<!-- Scripts -->", "\t\t\t</section>\n\n\t\t<!-- Scripts -->", 1)
    return head, tail, url


def main(src_path):
    src = Path(src_path)
    slug = src.stem
    title, subtitle, meta, body_md = parse_front(src.read_text())
    toc, body = pandoc(body_md)

    abstract = re.search(r"## Abstract\n\n(.+?)\n", body_md).group(1)
    desc = re.sub(r"[*_]", "", abstract)
    if len(desc) > 300:
        desc = desc[:297].rsplit(" ", 1)[0] + "…"

    head, tail, url = chrome(slug, title, desc)
    version = meta.get("Versione", "")
    m = re.search(r"(\d+(?:\.\d+)*)\s*[–-]\s*(.+)", version)
    vnum, vdate = (m.group(1), m.group(2)) if m else (version, "")
    months = {"gennaio": "01", "febbraio": "02", "marzo": "03", "aprile": "04", "maggio": "05",
              "giugno": "06", "luglio": "07", "agosto": "08", "settembre": "09",
              "ottobre": "10", "novembre": "11", "dicembre": "12"}
    dm = re.match(r"(\w+)\s+(\d{4})", vdate)
    iso = f"{dm.group(2)}-{months[dm.group(1).lower()]}" if dm else ""
    author = meta.get("Autore", "Davide Carboni")

    pdf = ROOT / "scritti" / f"{slug}.pdf"
    pdf_url = f"/scritti/{slug}.pdf" if pdf.exists() else ""
    if pdf_url:
        kb = round(pdf.stat().st_size / 1024)
        pdf_label = f"Scarica il PDF ({kb} KB)"
        pdf_head = (f'\t\t\t\t\t\t<p class="dc-essay-actions"><a href="{pdf_url}" class="button small" download>'
                    f'{pdf_label}</a></p>\n')
        pdf_back = f'<a href="{pdf_url}" class="button small" download>{pdf_label}</a> '
    else:
        pdf_head = pdf_back = ""

    ld = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": title,
        "alternativeHeadline": subtitle,
        "author": {"@type": "Person", "name": author, "url": SITE + "/"},
        "datePublished": iso,
        "version": vnum,
        "inLanguage": "it",
        "url": url,
        "description": desc,
        "creativeWorkStatus": meta.get("Stato", ""),
    }
    if pdf_url:
        ld["encoding"] = {"@type": "MediaObject", "contentUrl": SITE + pdf_url,
                          "encodingFormat": "application/pdf"}
    head = head.replace("\t</head>",
                        f'\t\t<meta name="author" content="{html.escape(author)}" />\n'
                        f'\t\t<meta property="article:author" content="{html.escape(author)}" />\n'
                        f'\t\t<meta property="article:published_time" content="{iso}" />\n'
                        f'\t\t<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
                        "\t</head>", 1)
    head = head.replace('\t\t<meta name="author" content="Davide Carboni" />\n', "", 1)

    meta_rows = "".join(
        f'\t\t\t\t\t\t<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd></div>\n'
        for k, v in meta.items() if k != "Autore")

    page = f'''{head}\t\t<!-- Scritto -->
			<main id="scritto">
			<article class="dc-essay" lang="it">
				<header class="dc-page-head dc-essay-head">
					<div class="container"><div class="dc-essay-col">
						<span class="dc-eyebrow"><a href="/scritti.html">Scritti</a></span>
						<h1>{html.escape(title)}</h1>
						<p class="dc-essay-sub">{html.escape(subtitle)}</p>
						<p class="dc-essay-byline">di <span class="author">{html.escape(author)}</span>{" · <time datetime=\"" + iso + "\">" + html.escape(vdate) + "</time>" if iso else ""}</p>
{pdf_head}					</div></div>
				</header>

				<div class="wrapper style1">
					<div class="container">
						<dl class="dc-essay-meta">
{meta_rows}						</dl>

						<details class="dc-essay-toc">
							<summary>Indice</summary>
{toc}
						</details>

						<div class="dc-essay-body">
{body}
						</div>

						<p class="dc-essay-back">{pdf_back}<a href="/scritti.html" class="button small alt">Tutti gli scritti</a></p>
					</div>
				</div>
			</article>
			</main>

{tail}'''
    out = ROOT / "scritti" / f"{slug}.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page)
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main(sys.argv[1])
