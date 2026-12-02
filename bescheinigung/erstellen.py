"""Teilnahmebescheinigungen erzeugen.
Aufruf: python3 erstellen.py teilnehmende.csv  (Spalten: name; optional nummer)
Ohne CSV entsteht ein Muster mit 'Vorname Nachname'.
"""
import asyncio, csv, sys, pathlib, html
from playwright.async_api import async_playwright
HERE = pathlib.Path(__file__).resolve().parent
TPL = (HERE/'template.html').read_text(encoding='utf-8')
ZEITRAUM = '11. bis 22. Januar 2027'
DATUM = '22. Januar 2027'
def rows():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding='utf-8-sig') as f:
            for i, r in enumerate(csv.DictReader(f, delimiter=';' if ';' in open(sys.argv[1], encoding='utf-8-sig').readline() else ',')):
                yield r['name'].strip(), (r.get('nummer') or f'WDTH-2701-{i+1:03d}').strip()
    else:
        yield 'Vorname Nachname', 'WDTH-2701-000'
async def main():
    out = HERE/'ausgabe'; out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page()
        for name, nr in rows():
            doc = (TPL.replace('{{NAME}}', html.escape(name)).replace('{{ZEITRAUM}}', ZEITRAUM)
                      .replace('{{DATUM}}', DATUM).replace('{{NUMMER}}', nr).replace('{{SIGNATUR}}', 'Yana Thomée'))
            tmp = HERE/'_tmp.html'; tmp.write_text(doc, encoding='utf-8')
            await pg.goto(tmp.as_uri(), wait_until='networkidle')
            fn = out/f"Teilnahmebescheinigung_{name.replace(' ','_')}.pdf"
            await pg.pdf(path=str(fn), format='A4', print_background=True, prefer_css_page_size=True)
            print(fn)
        await b.close()
asyncio.run(main())
