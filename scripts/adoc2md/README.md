# adoc2md – AsciiDoc-Dokumente in IG-Seiten konvertieren

Bis Dezember 2026 lag die Dokumentation des Verzeichnisdienstes als AsciiDoc in `docs/` (und als Suchbeispiele in `samples/FHIRseach/`). Mit diesem Werkzeug wurden die Dokumente in die Markdown-Seiten des Implementation Guide (`input/pagecontent/`) überführt. Es bleibt im Repository, damit AsciiDoc-Änderungen anderer Branches (z. B. `develop`, `feature/*`) auf dieselbe Weise übernommen werden können.

## Voraussetzungen

- [asciidoctor](https://asciidoctor.org) 2.x
- [pandoc](https://pandoc.org) 3.x
- Python 3.9 oder neuer
- `fsh-generated/resources` (für die Umstellung von Artefakt-Links auf die IG-Seiten)

## Ablauf

`adoc2md.py` konvertiert ein Dokument:

1. **Vorverarbeitung der AsciiDoc-Quelle:** Aufklappbare Blöcke, HTML-Passthroughs und Block-Anker werden durch Platzhalter ersetzt. Listen, die direkt an einen Absatz anschließen, werden abgetrennt.
2. **asciidoctor** erzeugt DocBook 5.
3. **pandoc** erzeugt Markdown, das kramdown im IG Publisher versteht. `filter.lua` normalisiert die Codeblöcke.
4. **Nachbearbeitung:**
   - Versionstabelle und Dokumenthistorie werden abgetrennt (Option `--history`).
   - Hinweisblöcke werden zu Bootstrap-Alerts, aufklappbare Blöcke zu `<details>`.
   - PlantUML-Bilder werden zu `{% include NAME.svg %}`.
   - Links auf AsciiDoc-Dokumente zeigen auf IG-Seiten (`page-map.json`), Links auf Simplifier-Artefakte und kanonische URLs auf die Artefaktseiten.
   - Liquid-Syntax in Codeblöcken wird geschützt.
   - Seitenbezogene Korrekturen kommen aus `link-fixes.json`.

`check.py` vergleicht Überschriften, Tabellen und Codeblöcke von Quelle und Seite.

## Alle Dokumente eines Branches konvertieren

Die AsciiDoc-Dateien auf `main` sind nur noch Verweise. Für die Konvertierung wird deshalb ein Git-Ref angegeben, der die Dokumente noch enthält:

```bash
SOURCE_REF=origin/develop scripts/adoc2md/convert-all.sh /tmp/vzd-develop
```

Das Skript konvertiert alle Dokumente aus `documents.tsv` nach `/tmp/vzd-develop`, legt die Dokumenthistorien unter `/tmp/vzd-develop/history` ab und gibt das Ergebnis der Strukturprüfung aus. Die Unterschiede zu `input/pagecontent` lassen sich dann mit `diff` übernehmen.

Mit dem letzten Commit vor der Umstellung (`SOURCE_REF=139eca4`) erzeugt das Skript genau die Seiten, mit denen die Umstellung begonnen hat. Danach wurden einzelne Seiten von Hand nachbearbeitet.

Enthält ein Branch zusätzliche Dokumente (z. B. `docs/FHIR_VZD_HOWTO_UseCases.adoc` auf `feature/gemILF_VZD_FHIR_Directory`), werden sie in `documents.tsv` und `page-map.json` sowie als Seite in `sushi-config.yaml` (`pages` und `menu`) eingetragen.

## Dateien

| Datei | Zweck |
|---|---|
| `adoc2md.py` | Konvertierung eines Dokuments |
| `filter.lua` | pandoc-Filter für Codeblöcke |
| `check.py` | Strukturvergleich Quelle ↔ Seite |
| `convert-all.sh` | Konvertierung und Prüfung aller Dokumente |
| `documents.tsv` | Quelle → Seite → Sprache |
| `page-map.json` | Dokumentname → Seitenname (für Links) |
| `link-fixes.json` | Korrekturen fehlerhafter Links in den Quellen |
