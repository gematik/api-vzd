<img align="right" width="200" alt="gematik GmbH" src="images/gematik_logo.svg"/>

# Verzeichnisdienst der Telematikinfrastruktur (VZD)

[![gem Spec VZD v1.18](https://shields.io/badge/gem%20Spec%20VZD-v1.18.0-blue)](https://gemspec.gematik.de/docs/gemSpec/gemSpec_VZD/latest/) [![gemILF Pflege VZD v1.5](https://shields.io/badge/gemILF_Pflege_VZD-v1.5.17-green)](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.17/docs/gemILF_Pflege_VZD.adoc) [![simplifier.net 1.0](https://shields.io/badge/simplifier.net-1.0.0-red)](https://simplifier.net/vzd-fhir-directory)  
[![Admin API 1.12](https://shields.io/badge/Admin%20API-1.12.8-green?logo=swagger)](https://github.com/gematik/api-vzd/blob/I_Directory_Administration/1.12.8/src/openapi/DirectoryAdministration.yaml) [![Application Maintenance API 1.4](https://shields.io/badge/Application%20Maintenance%20API-1.4.8-green?logo=swagger)](https://github.com/gematik/api-vzd/blob/I_Directory_Application_Maintenance/1.4.8/src/openapi/DirectoryApplicationMaintenance.yaml)

Dieses Repository enthält den FHIR Implementation Guide des Verzeichnisdienstes (VZD) der Telematikinfrastruktur. Der Implementation Guide beschreibt das FHIR-Directory (Profile, Authentifizierung, Suche, Pflege der Daten) und den LDAP-Verzeichnisdienst (Pflege der Daten durch Kartenherausgeber und Anbieter). Er wird mit dem HL7 IG Publisher und dem [gematik IG Template](https://github.com/gematik/fhir2-ig-template) erstellt.

Die Dokumentation wurde bis Dezember 2026 als AsciiDoc-Dokumente im Ordner `docs` veröffentlicht. Diese Dateien verweisen jetzt auf die jeweilige Seite des Implementation Guide. Frühere Fassungen sind über die Git-Tags erreichbar.

## Aktuelles

- **18.12.2026** 👨‍💻 Die Dokumentation wird als FHIR Implementation Guide erstellt. Die Inhalte der AsciiDoc-Dokumente, die Suchbeispiele und die OpenAPI-Definitionen sind Seiten des Implementation Guide.
- **25.09.2025** 👨‍💻 [Implementierungsleitfaden v1.5.17](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.17/docs/gemILF_Pflege_VZD.adoc)
- **25.09.2025** 👨‍💻 [FHIR VZD HOWTO Search v1.1.6](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.17/docs/FHIR_VZD_HOWTO_Search.adoc)
- **25.09.2025** 👨‍💻 [DirectoryAdministration.yaml v1.12.8](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.17/src/openapi/DirectoryAdministration.yaml)
- **25.09.2025** 👨‍💻 [DirectoryApplicationMaintenance.yaml v1.4.8](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.17/src/openapi/DirectoryApplicationMaintenance.yaml)
- **19.09.2025** 👨‍💻 [Implementierungsleitfaden v1.5.16](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.16/docs/gemILF_Pflege_VZD.adoc)
- **11.08.2025** 👨‍💻 [FHIR VZD - TokenType von "bearer" auf "Bearer" geändert: I_VZD_TI_Provider_Authenticate_Service.yaml, I_VZD_Holder_Authenticate_Service.yaml, I_VZD_Owner.yaml, I_VZD_Owner.yaml, I_VZD_Service_Authenticate_Service.yaml](https://github.com/gematik/api-vzd/tree/FHIR_VZD_Authenticate_Bearer/src/openapi)
- **27.06.2025** 👨‍💻 [Implementierungsleitfaden v1.5.15](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.15/docs/gemILF_Pflege_VZD.adoc)
- **16.05.2025** 👨‍💻 [Implementierungsleitfaden AVS v1.0.1](https://github.com/gematik/api-vzd/blob/FHIR_VZD_HOWTO_AVS/1.0.1/docs/FHIR_VZD_HOWTO_AVS.adoc)
- **12.03.2025** 👨‍💻 [Implementierungsleitfaden v1.5.13](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.13/docs/gemILF_Pflege_VZD.adoc)
- **26.09.2024** 👨‍💻 [FHIR VZD Implementierungsleitfaden v1.2.4](https://github.com/gematik/api-vzd/blob/gemILF_VZD_FHIR_Directory/1.2.4/docs/gemILF_VZD_FHIR_Directory.adoc)
- **11.09.2024** 👨‍💻 [Implementierungsleitfaden v1.5.12](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.12/docs/gemILF_Pflege_VZD.adoc)
- **29.07.2024** 👨‍💻 [FHIR VZD Implementierungsleitfaden v1.2.2](https://github.com/gematik/api-vzd/blob/gemILF_VZD_FHIR_Directory/1.2.2/docs/gemILF_VZD_FHIR_Directory.adoc)
- **16.05.2024** 👨‍💻 [DirectoryAdministration.yaml 1.12.6](https://github.com/gematik/api-vzd/blob/c8554d0173ff3b4540a8a0e76d41cb9ca99375c8/src/openapi/DirectoryAdministration.yaml)
- **16.05.2024** 👨‍💻 [DirectoryApplicationMaintenance.yaml 1.4.5](https://github.com/gematik/api-vzd/blob/f8aa6cc260cd6915c936c873c512b5ce11ef1bde/src/openapi/DirectoryApplicationMaintenance.yaml)
- **07.05.2024** 👨‍💻 [Simplifier Profil 0.11.6](https://simplifier.net/packages/de.gematik.fhir.directory/0.11.6)
- **30.04.2024** 👨‍💻 [Simplifier Profil 0.11.5](https://simplifier.net/packages/de.gematik.fhir.directory/0.11.5)
- **26.04.2024** 👨‍💻 [Implementierungsleitfaden v1.5.10](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.10/docs/gemILF_Pflege_VZD.adoc)
- **22.04.2024** 👨‍💻 [Simplifier Profil 0.11.3](https://simplifier.net/packages/de.gematik.fhir.directory/0.11.3)
- **04.04.2024** 👨‍💻 [Implementierungsleitfaden v1.5.9](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.9/docs/gemILF_Pflege_VZD.adoc)
- **23.02.2024** 👨‍💻 [Implementierungsleitfaden v1.5.7](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.7/docs/gemILF_Pflege_VZD.adoc)
- **11.09.2023** 👨‍💻 [FHIR VZD Implementierungsleitfaden v1.0.2](https://github.com/gematik/api-vzd/blob/gemILF_VZD_FHIR_Directory/1.0.2/docs/gemILF_VZD_FHIR_Directory.adoc)
- **25.08.2023** 👨‍💻 [FHIR VZD Implementierungsleitfaden v1.0.1](https://github.com/gematik/api-vzd/blob/gemILF_VZD_FHIR_Directory/1.0.1/docs/gemILF_VZD_FHIR_Directory.adoc)
- **28.07.2023** 👨‍💻 [FHIR VZD Implementierungsleitfaden v1.0.0](https://github.com/gematik/api-vzd/blob/gemILF_VZD_FHIR_Directory/1.0.0/docs/gemILF_VZD_FHIR_Directory.adoc)
- **12.05.2023** 👨‍💻 [Implementierungsleitfaden v1.5.5](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.5/docs/gemILF_Pflege_VZD.adoc)
- **11.04.2023** 🔥 [FHIR Package 0.10.2](https://simplifier.net/packages/de.gematik.fhir.directory/0.10.2/~introduction)
- **18.01.2023** 👨‍💻 [Directory Administration API v1.9.5](https://github.com/gematik/api-vzd/blob/I_Directory_Administration/1.9.5/src/openapi/DirectoryAdministration.yaml)
- **18.01.2023** 👨‍💻 [Directory Application Maintenance API v1.2.4](https://github.com/gematik/api-vzd/blob/I_Directory_Application_Maintenance/1.2.4/src/openapi/DirectoryApplicationMaintenance.yaml)
- **14.12.2022** 📄 [Spezifikationen Verzeichnisdienst „VZD FHIR 1.0.0“](https://fachportal.gematik.de/schnelleinstieg/downloadcenter/releases#c6770)
- **26.09.2022** 👨‍💻 [Implementierungsleitfaden v1.5.4](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.4/docs/gemILF_Pflege_VZD.adoc)
- **23.06.2022** 📄 [Implementierungsleitfaden v1.5.3](https://github.com/gematik/api-vzd/blob/gemILF_Pflege_VZD/1.5.3/docs/gemILF_Pflege_VZD.adoc). Ab dieser Version wird das Dokument über github.com veröffentlicht.
- **31.05.2022** [Produktrelease v3.1.0-14](CHANGELOG.adoc)
- **8.04.2022** 👨‍💻 [Directory Application Maintenance API v1.1.4](https://github.com/gematik/api-vzd/blob/I_Directory_Application_Maintenance/1.1.4/src/openapi/DirectoryApplicationMaintenance.yaml)
- **8.04.2022** 👨‍💻 [Directory Administration API v1.8.1](https://github.com/gematik/api-vzd/blob/I_Directory_Administration/1.8.1/src/openapi/DirectoryAdministration.yaml)
- **25.02.2022** 🔥 [FHIR Package 0.6.1](https://simplifier.net/packages/de.gematik.fhir.directory/0.6.1/~introduction)
- **17.02.2022** 🎁 [Produktrelease v3.1.0-11](CHANGELOG.adoc)
- **14.02.2022** 📄 [Implementierungsleitfaden v1.5.2](https://fachportal.gematik.de/fileadmin/Fachportal/Downloadcenter/Implementierungsleitfaeden/gemILF_Pflege_VZD_V1.5.2.pdf)

## GitHub Branches

Der Verzeichnisdienst wird auf verschiedenen GitHub Branches dokumentiert:

- **main** Branch: Enthält die Dokumentation passend für die aktuelle Verzeichnisdienst Produktivumgebung (PU)
- **develop** Branch: Enthält die Dokumentation passend für den aktuell in Entwicklung befindlichen Verzeichnisdienst.
- **feature/*** Branches: Diese Branches werden zur Vorbereitung und Diskussion von neuen Themen genutzt, die noch nicht in Entwicklung sind. Diese Dokumente können unvollständig sein und sich bis zur Fertigstellung ändern.

## Aufbau des Repositorys

| Pfad | Inhalt |
|---|---|
| `sushi-config.yaml`, `ig.ini`, `fhirscripts.config.yaml` | Konfiguration des Implementation Guide und des Builds |
| `input/fsh` | FHIR-Profile, Extensions, Terminologien, Suchparameter und Beispiele in FHIR Shorthand (FSH) |
| `input/pagecontent` | Seiten des Implementation Guide (Markdown) |
| `input/images-source` | PlantUML-Diagramme, die beim Build gerendert werden |
| `input/images` | Abbildungen |
| `input/data` | Daten für die Seiten, z. B. die Referenzliste |
| `fsh-generated` | Von SUSHI erzeugte FHIR-Ressourcen (eingecheckt) |
| `src/openapi` | OpenAPI-Definitionen der Schnittstellen; der Build übernimmt sie in den Implementation Guide |
| `samples` | Code-Beispiele für Clients |
| `docs` | Verweise auf die Seiten des Implementation Guide (frühere AsciiDoc-Dokumente) |
| `scripts/adoc2md` | Werkzeug zur Konvertierung der früheren AsciiDoc-Dokumente, z. B. von anderen Branches |

## Implementation Guide bauen

### Mit fhirscripts

Die gematik baut ihre Implementation Guides mit [fhirscripts](https://github.com/gematik/fhir-scripts). Die Schritte stehen in `fhirscripts.config.yaml`.

```bash
uv tool install git+https://github.com/gematik/fhir-scripts.git
fhirscripts install --config-file
fhirscripts build pipeline
```

### Manuell

Voraussetzungen: Java 17 oder neuer, Node.js mit [SUSHI](https://github.com/FHIR/sushi) (`npm install -g fsh-sushi`) und Jekyll (siehe [IG Publisher Documentation](https://confluence.hl7.org/spaces/FHIR/pages/175618322/IG+Publisher+Documentation)).

```bash
sushi .
mkdir -p input-cache
curl -L https://github.com/HL7/fhir-ig-publisher/releases/latest/download/publisher.jar -o input-cache/publisher.jar
java -jar input-cache/publisher.jar -ig .
```

Der Implementation Guide liegt danach in `output/index.html`, die Qualitätsprüfung in `output/qa.html`. Das gematik IG Template rendert PlantUML-Diagramme und führt dafür Skripte aus. Der IG Publisher baut es deshalb erst, wenn es einmalig mit `-trust-template https://github.com/gematik/fhir2-ig-template` als vertrauenswürdig markiert wurde.

Die Skripte `_genonce.*` und `_updatePublisher.*` des IG Publisher sind nicht Teil des Repositorys. Wer sie nutzen möchte, lädt sie aus [HL7/ig-publisher-scripts](https://github.com/HL7/ig-publisher-scripts).

### FHIR-Ressourcen validieren

Der Workflow `.github/workflows/FHIRValidator.yml` erzeugt bei Pull Requests die Ressourcen in `fsh-generated` mit SUSHI, validiert sie mit Firely Terminal und dem HL7 Validator und checkt die erzeugten Ressourcen ein. Der Workflow `.github/workflows/build-ig.yml` baut den Implementation Guide und stellt ihn als Artefakt bereit.

## FHIR-Paket veröffentlichen

1. Die Version in `sushi-config.yaml`, `package.json` und in `input/fsh/ruleset.fsh` (`$version`) setzen.
2. Die Änderungen in `input/pagecontent/release-notes.md` beschreiben.
3. Die FHIR-Ressourcen mit SUSHI erzeugen: `sushi .`
4. Committen und taggen, z. B. `git tag de.gematik.fhir.directory/1.3.0`, dann `git push origin --tags`.
5. Auf Simplifier.net prüfen, ob die Versionen richtig synchronisiert wurden, und das Paket anlegen (Packages → Create → Create New Package, Paketname `de.gematik.fhir.directory`).

## License

Copyright 2026 gematik GmbH

Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License.

See the [LICENSE](LICENSE) for the specific language governing permissions and limitations under the License.

## Additional Notes and Disclaimer from gematik GmbH

1.  Copyright notice: Each published work result is accompanied by an explicit statement of the license conditions for use. These are regularly typical conditions in connection with open source or free software. Programs described/provided/linked here are free software, unless otherwise stated.

2.  Permission notice: Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions::
    1.  The copyright notice (Item 1) and the permission notice (Item 2) shall be included in all copies or substantial portions of the Software.
    2.  The software is provided "as is" without warranty of any kind, either express or implied, including, but not limited to, the warranties of fitness for a particular purpose, merchantability, and/or non-infringement. The authors or copyright holders shall not be liable in any manner whatsoever for any damages or other claims arising from, out of or in connection with the software or the use or other dealings with the software, whether in an action of contract, tort, or otherwise.
    3.  The software is the result of research and development activities, therefore not necessarily quality assured and without the character of a liable product. For this reason, gematik does not provide any support or other user assistance (unless otherwise stated in individual cases and without justification of a legal obligation). Furthermore, there is no claim to further development and adaptation of the results to a more current state of the art.

3.  Gematik may remove published results temporarily or permanently from the place of publication at any time without prior notice or justification.

4.  Please note: Parts of this code may have been generated using AI-supported technology.’ Please take this into account, especially when troubleshooting, for security analyses and possible adjustments.
