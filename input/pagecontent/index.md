Der Verzeichnisdienst (VZD) der Telematikinfrastruktur (TI) verwaltet die Einträge von Leistungserbringern und Organisationen des Gesundheitswesens. Er besteht aus dem LDAP-Verzeichnisdienst und dem FHIR-Directory. Dieser Implementation Guide beschreibt die Schnittstellen beider Teile, die FHIR-Profile des FHIR-Directory und die Pflege der Daten.

### Aufbau dieses Implementation Guide

- **[FHIR-VZD](fhir-vzd.html):** Fachkonzept, Authentifizierung, Suche, Pflege der Daten über die Owner- und Provider-Schnittstellen, Datenmodell, Pflege durch Apothekenverwaltungssysteme (AVS) sowie die Synchronisierung der Daten aus dem LDAP-VZD.
- **[LDAP-VZD](ldap-pflege.html):** Pflege der Daten des LDAP-Verzeichnisdienstes durch Kartenherausgeber und Anbieter, LDAP-Attribute und Suche.
- **[Schnittstellen](openapi.html):** OpenAPI-Definitionen der REST-Schnittstellen des Verzeichnisdienstes.
- **[FHIR-Artefakte](artifacts.html):** Profile, Extensions, Terminologien, Suchparameter und Beispiele des FHIR-Directory.
- **Über:** [Release Notes](release-notes.html), [Änderungen an VZD-Spezifikationen](spec-changes.html), [Referenzen](referenced.html), [Downloads](downloads.html), [Abhängigkeiten](dependencies.html) und [Lizenz](license.html).

Die Inhalte dieses Implementation Guide wurden bis zur Version 1.3.0 als AsciiDoc-Dokumente im Repository [gematik/api-vzd](https://github.com/gematik/api-vzd) veröffentlicht. Die Implementierungsleitfäden zum FHIR-Directory sind weiterhin in englischer Sprache verfasst.

### Kontextabgrenzung

<figure>
<img src="VZD_Systemkontext.svg" alt="VZD Systemkontext" />
<figcaption><strong>Verzeichnisdienst Systemkontext</strong></figcaption>
</figure>

Verzeichnisdienst der TI verwaltet Einträge von Leistungserbringern und Organisationen/Institutionen mit allen definierten Attributen, die in das Verzeichnis aufgenommen werden sollen. Anhand einer Suchanfrage können diese Daten abgefragt werden (z. B. Adressdaten, X.509-Zertifikate). Ferner können Einträge des Verzeichnisses durch Kartenherausgeber (Basisdaten) oder berechtigte fachanwendungsspezifische Dienste (Fachanwendungsdaten) geändert, hinzugefügt und gelöscht (Kartenherausgeber vollständige Einträge, fachanwendungsspezifische Dienste nur die jeweiligen Fachdaten) werden.

Verzeichnisdienst bietet folgende Außenschnittstellen an (s. Nummerierung in der Abbildung):

1.  Über den TI-Konnektor wird dem KIM-Client sowie Primärsystemen eine LDAP Schnittstelle zur Abfrage der Daten bereitgestellt. Schnittstelle `I_Directory_Query`, dezentral.

2.  Die Konnektoren leiten die Anfragen zustandslos über das zentrale Netz der TI an den Verzeichnisdienst weiter. Über die LDAP Schnittstelle des zentrale betriebenen VZD werden speziell für solche Abfragen aufbereitete und optimierte Daten durchsucht (so genannte flache Liste). Schnittstelle `I_Directory_Query`, zentral.

3.  Die Kartenherausgeber (bspw. Landesärztekammer oder Kassenzahnärztliche Vereinigungen) in Kooperation mit Trust Service Provider sind verantwortlich für die Befüllung des VZD mit Basisdaten und Zertifikaten. Hierfür stell VZD eine REST API für die Administration der Daten im Verzeichnisdienst. Schnittstelle `I_Directory_Administration`.

4.  Die KIM Anbieter ergänzen die Basisdaten um eigene Inhalte, insb. um die KIM-EMail-Adressen. Schnittstelle `I_Application_Maintenance`.

5.  Für die Suche der Apotheken, z.B. in der gematik eRezept APP, wird der FHIR VZD genutzt. Die AVS der Apotheken bzw. der Apotheker über das FHIR VZD Self-Service Portal ergänzen die FHIR VZD Daten um weitere Inhalte (z.B. Öffnungszeiten der Apotheken). Schnittstellen FHIRDirectoryFdvSearchAPI (/fdv/search) für die Suche und FHIRDirectoryOwnerAPI (/owner) für die Ergänzung der Daten.

6.  Für die Suche der Leistungserbringer-Institutionen im Rahmen der Berechtigungsvergabe in der elektronischen Patientenakte (ePA),vermittelt das ePA-Aktensystem die Kommunikation zwischen VZD und ePA-Frontend. Schnittstelle FHIRDirectoryFdvSearchAPI (/fdv/search).

7.  TIM Anbieter registrieren sich und verifizieren sich gegenseitig mit Hilfe von VZD Schnittstelle. `I_Directory_TIM_Provider_Services`

8.  VZD bietet direkten Zugriff zu den Daten über FHIR REST Schnittstellen für die Clients (z.B. TIM, FDV, eRezept App,…​). Schnittstellen FHIRDirectoryFdvSearchAPI (/fdv/search) & FHIRDirectoryFdvSearchAPI (/fdv/search).

9.  *In Entwicklung*: Die Leistungserbringer können ihre Daten selbstständig administrieren, um z.B. die Organisationsstrukturen und Standorte zur erfassen. Schnittstelle FHIRDirectoryOwnerAPI (/owner). Für TIM Clients und für die Ergänzung von Mehrwertdaten der Apotheken wurde diese Schnittstelle schon freigegeben.

### Systemarchitektur

Die folgende Abbildung gibt einen Überblick über die Systemarchitektur des Verzeichnisdienstes.

<figure>
<img src="VZD_Architektur.svg" alt="VZD overview" />
</figure>

### LDAP-Directory Datenmodell

<figure>
<img src="VZD_LDAP_Directory_Datenmodell.svg" alt="Datenmodell" />
</figure>

- [LDAP-Attribute](ldap-attribute.html)
- [LDAP-Suche – Tipps](ldap-search.html)

### FHIR-Directory Datenmodell

<figure>
<img src="VZD_FHIR_Directory_Resourcen.svg" alt="Datenmodell" />
</figure>

Die Profile, Extensions, Terminologien und Suchparameter des FHIR-Directory sind unter [FHIR-Artefakte](artifacts.html) aufgeführt. Die Verwendung der Ressourcen beschreibt das [Datenmodell](fhir-vzd-data.html).

### Schutzrechts-/Patentrechtshinweis

*Die nachfolgende Spezifikation ist von der gematik allein unter technischen Gesichtspunkten erstellt worden. Im Einzelfall kann nicht ausgeschlossen werden, dass die Implementierung der Spezifikation in technische Schutzrechte Dritter eingreift. Es ist allein Sache des Anbieters oder Herstellers, durch geeignete Maßnahmen dafür Sorge zu tragen, dass von ihm aufgrund der Spezifikation angebotene Produkte und/oder Leistungen nicht gegen Schutzrechte Dritter verstoßen und sich ggf. die erforderlichen Erlaubnisse/Lizenzen von den betroffenen Schutzrechtsinhabern einzuholen. Die gematik GmbH übernimmt insofern keinerlei Gewährleistungen.*

**Intellectual property/patent notice**

*The following specification was created by gematik solely from a technical point of view. In individual cases, it cannot be ruled out that the implementation of the specification will interfere with the technical property rights of third parties. It is solely up to the supplier or manufacturer to take suitable measures to ensure that the products and/or services offered by him on the basis of the specification do not infringe third-party property rights and, if necessary, to obtain the necessary permits/licenses from the property right holders concerned. In this respect, gematik GmbH assumes no liability whatsoever.*
