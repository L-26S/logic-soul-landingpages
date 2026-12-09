# workshop.logic-soul.com

Landingpage für den Online-Workshop „Was dein Team wirklich hört“.
Wird als statische Seite von Render ausgeliefert (Publish-Verzeichnis: `workshop`).

- `index.html` wird aus der Design-Datei erzeugt (`../workshop-build.py`), nicht von Hand bearbeiten.
- Schriften liegen in `fonts/` (SIL Open Font License, siehe `fonts/OFL.txt`), keine Verbindung zu Google.
- Warteliste: Formular sendet an Brevo, Meldung erscheint direkt unter dem Formular.

## Version 2 (ab 01.12.2026): Selbstlernprogramm
- Quelle liegt jetzt im Repo: src/Main.dc.html (nicht mehr im Design-Artefakt; das Artefakt zeigt Version 1).
- Keine Live-Termine, keine Stellungnahme, kein Fragerecht zu Inhalten (FernUSG).
- Startpreis 390 € zzgl. USt. (464,10 € brutto) für Anmeldungen bis 10.01.2027, danach 490 €.
- Version 1 mit Live-Fallwerkstätten: archiv/workshop-v1-live/

## Zusatzseiten (ab 10.12.2026)
- Abschnitt „Für Unternehmen“ (#unternehmen) steht in src/Main.dc.html, Bau wie immer mit `python3 workshop-build.py --offen`.
- /pdf, /pdf/danke und /live werden mit `python3 seiten-build.py` gebaut. Die Brevo-Formularadressen stehen oben im Skript (FORM_PDF, FORM_LIVE).
- PDF liegt unter workshop/pdf/drei-saetze-logic-soul.pdf, Titelbild unter workshop/img/drei-saetze-titel.jpg.
