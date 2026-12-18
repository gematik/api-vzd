### Einordnung des Dokumentes

<div class="alert alert-info" markdown="1">

**Hinweis:** Seit März 2020 verwendet die gematik die Bezeichnung „**KIM – Kommunikation im Medizinwesen**“ für die Anwendung **KOM-LE**. Diese neue Benennung findet sich insbesondere in Informationsmaterialien für die Zielgruppe Leistungserbringer sowie in Presseveröffentlichungen. Eine Umbenennung in den technisch-normativen Dokumenten wie Spezifikationen, Konzepten, Zulassungsdokumenten etc. mit Ausnahme von Angaben zu Domänen, E-Mail-Adressen, technischen Schnittstellen, Parametern u.ä. ist mit Stand Release KIM 1.x nicht geplant.

</div>

#### Zielsetzung

Das vorliegende Dokument beschreibt, wie die Schnittstelle zur Pflege der Daten des Verzeichnisdienstes der TI clientseitig implementiert und genutzt werden kann.

#### Zielgruppe

Das Dokument richtet sich an Software-Entwickler, die sich mit der Implementierung eines Clients zur Pflege der Einträge im Verzeichnisdienst der Telematikinfrastruktur (TI) befassen.

### Systemüberblick

Der Verzeichnisdienst der TI (VZD) stellt eine Schnittstelle im Internet bereit, über die die Daten von Nutzern der TI gepflegt werden können. Zur Pflege berechtigt sind Kartenherausgeber (HBA und SMC-B) sowie von ihnen berechtigte Dritte (z. B. TSP).

![image](image1.png)

Abbildung 1: Systemüberblick, Pflege der Basisdaten

### API Dokumentation

Die Schnittstelle zur Pflege der Einträge des Verzeichnisdienstes (gematik Bezeichnung I_Directory_Administration) nutzt die [REST](https://de.wikipedia.org/wiki/Representational_State_Transfer)-Architektur und basiert auf [OpenAPI](https://swagger.io/docs/specification/about/). Über diese Schnittstelle können Verzeichniseinträge inklusive Zertifikatseinträge erzeugt, aktualisiert, gelesen und gelöscht werden. Es ist möglich, dass die Daten für einen Eintrag von verschiedenen Akteuren gepflegt werden (z. B. der Kartenherausgeber erzeugt einen Eintrag ohne Zertifikat – aber mit telematikID – und der TSP findet den Basiseintrag anhand der telematikID und ergänzt das Zertifikat).

Die Administration von Fachdaten erfolgt über die Schnittstelle I_Directory_Application_Maintenance und wird durch die Fachanwendungen durchgeführt. Lesender Zugriff auf die Fachdaten ist mit der Operation getDirectoryEntries in vorliegender Schnittstelle möglich.

Zur Verschlüsselung der Verbindung wird TLS und zur Authentifizierung des Nutzers wird ein [OAuth2](https://de.wikipedia.org/wiki/OAuth) Access Token eingesetzt. Es werden Standard HTTP Response Codes verwendet.

Die Schnittstelle kann in drei Umgebungen genutzt werden:

- Referenzumgebung (RU): für den Test durch Kartenherausgeber (HBA und SMC-B) sowie von ihnen berechtigte Dritte.

- Testumgebung (TU): für den Test durch gematik-Mitarbeiter

- Produktivumgebung (PU): für die produktive Nutzung mit Echtdaten durch Kartenherausgeber (HBA und SMC-B) sowie von ihnen berechtigte Dritte

Neue Versionen der Schnittstelle und dieser Anleitung werden über [gemSpecPages](https://gemspec.gematik.de/) veröffentlicht.

#### Schnellanleitung

Die Schnellanleitung ermöglicht es, direkt mit der Entwicklung des Clients zu beginnen und beinhaltet 5 Schritte. Anstatt der hier angegebenen Online-OpenAPI-Editor-Entwicklungsumgebung (Swagger) können auch andere Entwicklungsumgebungen genutzt werden, die OpenAPI unterstützen.

Alternativ kann auch der VZD-Client der gematik verwendet werden.

<https://github.com/gematik/app-VZD-Client>

##### Schritt 1: Registrierung (und Deregistrierung)

Durch die Registrierung erhält der Nutzer den erforderlichen Berechtigungsnachweis (client_id und client_secret), um die Schnittstelle nutzen zu können. Der Berechtigungsnachweis wird während der Authentifizierung verwendet, um vom OAuth2-Server einen Access Token zu erhalten.

Zur Registrierung und folgender Nutzung der Schnittstelle des VZD in der RU/PU, ist ein Antrag an <request_fulfillment@gematik.de> mit dem Betreff "VZD (De-)/Registrierung" notwendig.

Die Registrierung und Vergabe der Credentials erfolgt dabei auf Organisationsebene.

Der Antrag muss folgende Informationen enthalten um weiter bearbeitet werden zu können:

- Angaben zur Rolle und Organisation des Antragstellers, Erläuterung der Berechtigung und des Bedarfs (zur Verifikation notwendig, siehe Kapitel 2)

- Kontaktdaten zu Ansprechpartnern beim Antragsteller (2 Personen) inkl. Telefonnummer, E-Mail-Adresse, Anschrift

- Angabe der Betriebsumgebung (RU/PU)

- E-Mail-Adresse und dazugehöriges S/MIME-Zertifikat (in einer ZIP-Datei als Anhang) an welche die Zugangsdaten verschlüsselt übermittelt werden können (kostenlose Zertifikate sind z.B. beim DGN erhältlich)

- falls bereits vorhanden, eine entsprechende Ticketnummer

- nur bei Deregistrierung durch den Antragsteller: vorab vergebene Client-ID

- gewünschte Bezeichnung im OAuth2-Server ID_TOKEN client_id (bzw. VZD "holder" Attribut)

- gewünschte Nutzerrolle (nur lesen; schreiben und lesen)

Nach Prüfung der Angaben, werden die Zugangsdaten direkt vom Anbieter Zentrale Plattformdienste (vgl. gemKPT_Betr) an die gewünschte E-Mail-Adresse übermittelt.

Es ist zu beachten, dass dieser Prozess ausschließlich für Neuanlagen und Löschungen vorgesehen ist. Änderungen oder der Neuversand von Zugangsdaten können nicht bearbeitet werden.

Bei technischen Problemen ist die Absenderadresse bzw. <eGK-Usermanagement@bertelsmann.de> für die Zugangsdaten zu kontaktieren und die gematik (<request_fulfillment@gematik.de>) parallel dazu zu informieren (Eintrag im CC-Feld). Der Helpdesk von Arvato kann nur von berechtigten Antragstellern bzw. über ihre E-Mail-Adresse kontaktiert werden. Also von denjenigen Kontakten, welche bei der Beantragung der Client-Credentials genannt wurden.

Für sonstige Anfragen zum VZD steht die gematik berechtigten Kartenherausgebern bzw. Anbietern ebenfalls über das Kontaktformular auf gematik.de zur Verfügung.

##### Schritt 2: Schnittstellenbeschreibung herunterladen

Die OpenAPI Schnittstellenbeschreibung ist unter GitHub veröffentlicht.

Datei: DirectoryAdministration.yaml

<https://github.com/gematik/api-vzd/blob/main/src/openapi/DirectoryAdministration.yaml>

##### Schritt 3: OpenAPI-Entwicklungsumgebung verwenden

[OpenAPI Editor](https://editor.swagger.io/) öffnen und vzd_DirectoryAdministration.yaml in die Online-Entwicklungsumgebung laden per \[File\]/\[Import file\].

![image](image2.png)

Abbildung 2: OpenAPI Editor

##### Schritt 4: Client-Code generieren

Im OpenAPI Editor im Menu \[Generate Client\] aufrufen und die gewünschte Programmiersprache auswählen. Den generierten Client-Code weiter entwickeln.

##### Schritt 5: API-Request senden

Zum Test des Clients wird empfohlen, in der Referenzumgebung Requests zu senden.

##### Einträge pflegen

Um einen Eintrag anzulegen oder zu ändern, wird empfohlen wie folgt vorzugehen:

- Eintrag anhand der telematikID suchen GET /DirectoryEntries?telematikID=SomeTelematikID HTTP/1.1

- Wenn der Eintrag gefunden wurde, dann den Eintrag mittels PUT /DirectoryEntries/{uid}/baseDirectoryEntries ändern

- Wenn der Eintrag nicht gefunden wurde, dann den Eintrag mittels POST /DirectoryEntries neu anlegen

#### Authentifizierung

Als Clients dieser Schnittstelle sind nur Systeme der TI-Kartenherausgeber und von ihnen berechtigte Organisationen (z. B. TSPs) zulässig. Sie dürfen entsprechend der Nutzerrolle

- alle Operationen zur Administration der Verzeichniseinträge nutzen, oder

- nur lesend auf die Verzeichniseinträge zugreifen.

Das verwendete Authentifizierungsverfahren ist OAuth2. Die Authentifizierung des Nutzers an der Schnittstelle erfolgt mittels eines Access Tokens (Authorization Grant Client Credentials [RFC6749#section-1.3.4](https://tools.ietf.org/html/rfc6749#section-1.3.4)). Um einen Access Token erhalten zu können, muss zuvor eine Registrierung erfolgen. Nach erfolgreicher Registrierung erhält der Nutzer Client Credentials bestehend aus \[client_id\] und \[client_secret\]. Der Client sendet einen Request mit den Client Credentials an den OAuth2-Server, um einen Access Token zu erhalten.

<table>
<thead>
<tr>
<th style="text-align: left;"><strong>OAuth2-Server URL: <a href="https://auth.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token">https://auth.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token</a></strong></th>
</tr>
</thead>
</table>
|------------------------------------------------------------------------|

Neben der Produktivumgebung gibt es auch eine Instanz des OAuth2-Servers in der Referenzumgebung (RU) für Tests der Kartenherausgeber und der Testumgebung (TU) für Tests der gematik.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">RU OAuth2-Server URL: <a href="https://auth-ref.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token">https://auth-ref.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token</a><br />
TU OAuth2-Server URL: <a href="https://auth-test.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token">https://auth-test.vzd.ti-dienste.de:9443/auth/realms/RSDirectoryAdministration/protocol/openid-connect/token</a></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

Der Access Token enthält in der client_id den Identifier des Clients, der auf die Einträge zugreift. Dieser Identifier wird im Log abgelegt, welcher die Zugriffe über die Schnittstelle protokolliert.

#### Endpunkte und Methoden

Die Schnittstelle zur Pflege der Einträge des Verzeichnisdienstes ermöglicht das Erzeugen, Lesen, Ändern und Löschen von Einträgen und von den Einträgen zugeordneten Zertifikatsdaten.

<table>
<thead>
<tr>
<th style="text-align: left;">VZD Service URL: <a href="https://vzdpflege.vzd.ti-dienste.de:9543">https://vzdpflege.vzd.ti-dienste.de:9543</a></th>
</tr>
</thead>
</table>
|------------------------------------------------------------------------|

Neben der Produktivumgebung gibt es auch eine Instanz des VZD-Services in der Referenzumgebung (RU) für Tests der Kartenherausgeber und der Testumgebung (TU) für Tests der gematik.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">VZD Service URL (RU): <a href="https://vzdpflege-ref.vzd.ti-dienste.de:9543">https://vzdpflege-ref.vzd.ti-dienste.de:9543</a><br />
VZD Service URL (TU): <a href="https://vzdpflege-test.vzd.ti-dienste.de:9543">https://vzdpflege-test.vzd.ti-dienste.de:9543</a></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

##### DirectoryEntryAdministration

Hinweis: In allen Operationen müssen folgende HTTP-Header gesetzt sein:

``` text
Accept: application/json

Content-Type: application/json
```

Zusätzlich müssen alle Strings als UTF-8 kodiert sein.

###### POST /DirectoryEntries

Durch die addDirectoryEntry-Operation (HTTP POST /DirectoryEntries) wird ein Eintrag zum Verzeichnisdienst hinzugefügt.

Entweder der Parameter telematikID oder der Parameter userCertificate muss im Request angegeben werden. Wird weder telematikID noch userCertificate angegeben, wird der Request mit HTTP Code 405 (Invalid Input) beantwortet. Wird telematikID und userCertificate angegeben, dann muss die telematikID mit der telematikID im userCertificate übereinstimmen. Bei unterschiedlicher telematikID wird die Operation mit Fehlercode 422 (Unprocessable Entity) abgelehnt. Wenn mehrere userCertificate-Parameter angegeben werden, dann werden nur vom letzten userCertificate die automatisch vom VZD extrahierten Daten wie z. B. cn in den VZD-Eintrag hinzugefügt. Die telematikID muss in allen übergebenen userCertificate-Parametern gleich sein. Bei unterschiedlicher telematikID wird die Operation mit Fehlercode 422 (Unprocessable Entity) abgelehnt. Wenn kein userCertificate angegeben ist, dann wird ein Certificates-Eintrag erstellt, der nur die telematikID enthält. In diesem Fall muss der Parameter entryType mit angegeben sein.

Der Parameter dn kann nicht im Request angegeben werden.

Entsprechend \[gemSpec_VZD\] wird ein Teil der Attribute durch den Verzeichnisdienst automatisch mit Werten aus dem Zertifikat gefüllt. Wenn in dieser Operation Attribute, für die dies erlaubt ist, mit einem Wert belegt werden, wird dieser Wert im Verzeichniseintrag gespeichert (auch wenn der Wert durch den Verzeichnisdienst aus dem Zertifikat entnommen werden kann).

Beim Hinzugefügen und Ändern von Daten im VZD müssen die übergebenen Daten den [Prüfungen beim Eintragen von Daten zur Verbesserung der Datenqualität](#Tabelle_Plausi) und den Vorgaben in den Attributtabellen von Kapitel 4 entsprechen.

###### DELETE /DirectoryEntries/{uid}

Durch die Operation deleteDirectoryEntry (HTTP 3.3.1.2 DELETE /DirectoryEntries/{uid}) wird ein gesamter Verzeichniseintrag gelöscht. Wird eine nicht existierende uid angegeben, dann wird der Request mit HTTP 400 (Not Found) beantwortet.

###### PUT /DirectoryEntries/{uid}/baseDirectoryEntries

Durch die Operation modifyDirectoryEntry (HTTP PUT /DirectoryEntries/{uid}/baseDirectoryEntries) wird ein Eintrag im VZD geändert. Es wird empfohlen, dass zuvor mittels readDirectoryEntry (HTTP GET /DirectoryEntries) der Inhalt des Eintrags gelesen wird, um die bestehenden Daten zu erhalten, da nur die als Parameter übergebenen Daten am Ende der Operation im VZD enthalten sind. Das heißt alle zuvor im VZD-Eintrag enthaltenen Daten werden gelöscht (mit Ausnahme der aus dem Zertifikat übernommenen Daten) und die als Parameter übergebenen Daten werden eingetragen.

Der Parameter dn kann nicht im Request angegeben werden.

Wird eine nicht existierende uid angegeben, dann wird der Request mit HTTP 400 (Not Found) beantwortet.

###### GET /DirectoryEntries

Durch die Operation readDirectoryEntry (HTTP GET /DirectoryEntries) wird anhand der übergebenen Parameter ein Eintrag im Verzeichnisdienst gesucht und als Response zurückgegeben. Es kann nach nahezu allen Attributen des Eintrags gesucht werden. Die angegebenen Filter-Parameter werden mit logischen UND verknüpft.

Wenn mehr als 100 Einträge gefunden werden, dann wird das in der Response zurückgegebene Suchergebnis auf 100 Einträge begrenzt.

Um genau einen Eintrag zu finden, wird empfohlen, nach der telematikID (mittels HTTP GET /DirectoryEntries) zu suchen.

Beispiel

``` text
GET /DirectoryEntries?telematikID=SomeTelematikID HTTP/1.1

Authorization: Bearer ey**-g

Accept: application/json

Content-Type: application/json

User-Agent: OpenAPI-Generator/1.0.0/java

Host: https://vzdpflege-ref.vzd.ti-dienste.de:9543[+++https://vzdpflege-ref.vzd.ti-dienste.de:9543+++]

Connection: Keep-Alive

Accept-Encoding: gzip
```

###### PUT /DirectoryEntries/{uid}/active

Diese Operation stateSwitch_Directory_Entry kann das Attribut "baseDirectoryEntry.active" des Verzeichniseintrags geändert werden. Dazu muss in der Operation nur das Attribut "active" des Basisdatensatzes angegeben werden. Alle anderen Attribute des VZD Eintrags bleiben ungeändert.

##### CertificateAdministration

Hinweis: Im LDAP-Datenmodell (siehe gemSpec_VZD, Kapitel 5 Datenmodell) entspricht der hier für die Adressierung der Zertifikats-Ressourcen verwendete Parameter certificateEntryID dem cn Teil des dn in der ou Unterstruktur Certificates.

###### POST /DirectoryEntries/{uid}/Certificates

Durch die addDirectoryEntryCertificate-Operation (HTTP POST /DirectoryEntries/{uid}/Certificates) wird ein Zertifikatseintrag zum VZD-Eintrag hinzugefügt und ist logisch über dn.uid mit dem VZD-Eintrag verknüpft.

Wird telematikID und userCertificate angegeben, dann muss die telematikID mit der telematikID im userCertificate übereinstimmen. Bei unterschiedlicher telematikID wird die Operation mit Fehlercode 422 (Unprocessable Entity) abgelehnt.

Wenn ein Zertifikatseintrag zu einem VZD-Eintrag hinzugefügt wird, der schon einen Zertifikatseintrag hat, dann werden vom VZD automatisch die folgenden Attribute des VZD-Eintrags mit den Daten aus dem neuen bzw. zuletzt hinzugefügtem userCertificate überschrieben:

- cn

- sn

\-

- otherName

Der Parameter dn kann nicht im Request angegeben werden.

Wenn versucht wird, ein bereits im Eintrag vorhandenes Zertifikat hinzuzufügen, dann wird der Request mit HTTP 422 (Unprocessable Entity) abgelehnt.

Wenn mehrere userCertificate-Parameter angegeben werden, dann werden nur vom letzten userCertificate die automatisch vom VZD extrahierten Daten in den VZD-Eintrag hinzugefügt. Die telematikID muss in allen übergebenen userCertificate-Parametern gleich sein. Bei unterschiedlicher telematikID wird die Operation mit Fehlercode 422 (Unprocessable Entity) abgelehnt.

###### DELETE /DirectoryEntries/{uid}/Certificates/{certificateEntryID}

Durch die Operation deleteDirectoryEntryCertificate (HTTP 3.3.1.2 DELETE /DirectoryEntries/{uid}/Certificates/{certificateEntryID}) wird ein Zertifikatseintrag gelöscht. Wird eine nicht existierende uid oder certificateEntryID angegeben, dann wird der Request mit HTTP 400 (Not Found) beantwortet.

###### PUT /DirectoryEntries/{uid}/Certificates/{certificateEntryID}

Durch die Operation modifyDirectoryEntryCertificate (HTTP PUT /DirectoryEntries/{uid}/Certificates/{certificateEntryID}) wird ein Zertifikatseintrag geändert.

Der Parameter dn kann nicht im Request angegeben werden.

Wird eine nicht existierende uid oder certificateEntryID angegeben, dann wird der Request mit HTTP 400 (Not Found) beantwortet.

Da die Attribute im Zertifikatseintrag aus dem Zertifikat entnommen werden, ist die Operation PUT /DirectoryEntries/{uid}/Certificates/{certificateEntryID} nicht zulässig und wird mit HTTP 405 (Method Not Allowed) beantwortet.

###### GET /DirectoryEntries/Certificates

Durch die Operation readDirectoryCertificates (HTTP GET /DirectoryEntries/Certificates) wird anhand der übergebenen Parameter ein Zertifikatseintrag gesucht und als Response zurückgegeben. Es kann nach allen Attributen des Zertifikatseintrags außer userCertificate gesucht werden. Die angegebenen Filter-Parameter werden mit logischen UND verknüpft.

Wenn mehr als 100 Einträge gefunden werden, dann wird das in der Response zurückgegebene Suchergebnis auf 100 Einträge begrenzt.

Beispiel

``` text
GET /DirectoryEntries/Certificates?telematikID=SomeTelematikID HTTP/1.1

Authorization: Bearer ey**g

Accept: application/json

Content-Type: application/json

User-Agent: OpenAPI-Generator/1.0.0/java

Host: https://vzdpflege-ref.vzd.ti-dienste.de:9543[+++https://vzdpflege-ref.vzd.ti-dienste.de:9543+++]

Connection: Keep-Alive

Accept-Encoding: gzip
```

###### Wann Zertifikate eintragen?

Zertifikate können sofort nach Ausstellung durch den TSP in den VZD eingetragen werden, also auch vor Freischaltung durch den Karteninhaber.  
Anhand von Attributen „notBefore“, „notAfter“ (zeitliche Gültigkeit) und userCertificate.active (OCSP Status) steuert der VZD die Sichtbarkeit der Zertifikate. Dabei wird die zeitliche Gültigkeit mit hoher Frequenz ausgewertet und der OCSP Status mindestens einmal täglich (konfigurierbar).  
Damit sind die Zertifikate im VZD nur sichtbar, wenn sie freigeschaltet und zeitlich gülig sind.

<div class="alert alert-info" markdown="1">

**Hinweis:** Wenn die Zertifikate schon im VZD eingetragen sind und die Karte freigeschaltet wird, kann es bis zu einem Tag bis zur OCSP Status Prüfung durch den VZD dauern. Die Zertifikate im VZD sind erst nach dieser OCSP Prüfung sichtbar/nutzbar.

</div>

##### DirectoryEntrySynchronization

###### GET /DirectoryEntriesSync

Diese Operation dient der Synchronisation der Verzeichniseinträge zwischen VZD und Herausgeber (**readDirectoryEntryForSync**).

Analog zu read_Directory_Entry werden alle zum Filter passenden Verzeichniseinträge gefunden. Im Unterschied zu read_Directory_Entry ist die Limitierung von 100 Suchergebnissen auf 50.000 Suchergebnisse (dieser Wert ist durch den VZD Betreiber konfigurierbar) erhöht worden. Die parallele Ausführung dieser Operation wird vom Server aus Performancegründen eingeschränkt (diese Operation ein Rate Limit). Diese Operation soll nur genutzt werden, wenn mehr als 100 Suchergebnisse benötigt werden. Für alle anderen Suchanfragen soll Operation read_Directory_Entry genutzt werden.  
Um die Datenmenge in der Response zu verringern, wird empfohlen, baseEntryOnly=true zu verwenden, wenn die Zertifikatsdaten nicht benötigt werden.

**Query parameters**

**uid (optional)**

:   *Query Parameter* — ID von dem Verzeichniseintrag (distinguishedName.uid)

\* (optional)\*

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs .

**sn (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs sn.

**cn (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs cn.

**displayName (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs displayName.

**streetAddress (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs streetAddress.

**postalCode (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs postalCode.

**countryCode (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs countryCode.

**localityName (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs localityName.

**stateOrProvinceName (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs stateOrProvinceName.

**title (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs title.

**organization (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs organization.

**otherName (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs otherName.

**telematikID (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs telematikID (die telematikID in den Basisdaten).

**telematikID-SubStr (optional)**

:   *Query Parameter* — Erlaubt die Suche nach einem Substring am Anfang der telematikID (die telematikID in den Basisdaten). Entspricht der LDAP Filters Substring Assertion vom Typ "subInitial Component".

**specialization (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs specialization. Der Verzeichniseintrag wird selektiert, wenn die angegebene specialization im Attribut specialization (array) des Verzeichniseintrags enthalten ist.

**domainID (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs domainID. Der Verzeichniseintrag wird selektiert, wenn die angegebene domainID im Attribut domainID (array) des Verzeichniseintrags enthalten ist.

**holder (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs holder. Der Verzeichniseintrag wird selektiert, wenn der angegebene holder im Attribut holder (array) des Verzeichniseintrags enthalten ist. Wenn der Parameter mit dem eigenen Wert des Clients belegt wird, werden alle gefundenen Einträge zurückgegeben (für eigene Einträge gilt das Limit von 100 Ergebnissen nicht). Zur Suche nach Einträge ohne holder ist der Parameter mit dem einem leeren String "" zu belegen. Auch in diesem Fall werden alle gefundenen Einträge zurückgegeben (für Einträge ohne holder gilt das Limit von 100 Ergebnissen nicht).

**personalEntry (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs personalEntry.

**dataFromAuthority (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs dataFromAuthority.

**professionOID (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs professionOID. Selektiert der Verzeichniseintrag, wenn der angegebene Wert in den professionOID’s (array) des Basiseintrags vorhanden ist.

**entryType (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs entryType. Selektiert der Verzeichniseintrag, wenn der angegebene Wert in den entryType’s (array) des Basiseintrags vorhanden ist.

**maxKOMLEadr (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs maxKOMLEadr.

**changeDateTimeFrom (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs changeDateTime.  
    Selektiert alle Datensätze mit changeDateTime \>= changeDateTimeTo

**changeDateTimeTo (optional)**

:   *Query Parameter* — Erlaubt die Suche mit Hilfe des Attributs changeDateTime.  
    Selektiert alle Datensätze mit changeDateTime \<= changeDateTimeTo

**baseEntryOnly (optional)**

:   *Query Parameter* — Mit baseEntryOnly = "true" wird nur der Basiseintrag (baseDirectoryEntry) im Response zurückgegeben. Falls nicht angegeben oder mit "false" belegt, wird der gesamte Verzeichniseintrag mit Zertifikaten und Fachdaten im Response zurückgegeben.

  
  
Der VZD unterstützt für die Leseoperationen read_Directory_Entry und read_Directory_Entry_for_Sync der Schnittstellen I_Directory_Administration und I_Directory_Application_Maintenance die folgenden Filtermöglichkeiten:

Suche mit Wildcard "\*" in den Parametern

\- - sn - cn - displayName - streetAddress - postalCode - countryCode - localityName - stateOrProvinceName - title - organization - otherName - telematikID - specialization - domainID - holder - professionOID - mail

Suche nach Vorhandensein ODER leerem Inhalt eines Attributs des VZD Datensatzes durch Belegung des Attributs im GET Request mit "" in den Parametern

\- - sn - cn - displayName - streetAddress - postalCode - countryCode - localityName - stateOrProvinceName - title - organization - otherName - specialization - domainID - holder - professionOID - maxKOMLEadr - mail

Diese Suche findet sowohl Datensätze mit nicht vorhandenem Attribut wie auch vorhandenem aber leerem Attribut. Der Suchparameter darf nur "" enthalten, keine weiteren Zeichen.

Alle Filterparameter einer Leseoperation werden mit einem UND (&) verknüpft.

###### GET /v2/DirectoryEntriesSync

Diese Operation dient der Synchronisation der Verzeichniseinträge zwischen VZD und Herausgeber (**read_Directory_Entry_for_Sync_paging**).

Diese Operation entspricht Operation read_Directory_Entry_for_Sync mit folgenden Erweiterungen:

- read_Directory_Entry_for_Sync_paging unterstützt zusätzlich Paging entsprechend <https://tools.ietf.org/html/rfc2696> und der Operations-Beschreibung in der YAML Datei.

- Die Anzahl der Suchergebnisse ist nicht beschränkt (bei read_Directory_Entry_for_Sync sind die Suchergebnisse aktuell auf 50.000 Einträge beschränkt).

##### Log

###### GET /Log

Durch die readLog Operation werden die Log Daten aller zum Filter passenden Verzeichniseinträge geliefert. Die angegebenen Parameter werden mit logischen UND verknüpft. Als Ergebnis erhält man für jeder Datenänderung im VZD einen Datensatz mit den Attributen

- TelematikID (telematikID): Die TelematikID des geänderten Datensatzes.

- ClientID (clientID): Die Identifikation von dem Client, der die Änderung ausgeführt hat (client_id aus den OAuth 2.0 Client Credentials).  
  Die ClientID "SYS_BGS" ist der VZD Hintergrundprozess (BackGroundService), der die Datensätze z.B. bei dem zeitlichen Auslauf von Zertifikaten aktualisiert.

- Operation (operation): Die ausgeführte Operation.

- Timestamp (logTime): Zeitpunkt der Datenänderung

- "" (noDataChanged): "false" - es wurden Daten geändert; "true" - Schreiboperation hat keine Daten geändert

Beispiel für Logdaten:

``` text
+----------------------------------------+--------------+---------------------------------+--------------------------+-------+
| TelematikID                            | ClientID     | Operation                       | Timestamp                |       |
+----------------------------------------+--------------+---------------------------------+--------------------------+-------+
| 9-2.229.00008731                       | abcdefg      | modify_Directory_Entry          | 2023-01-11T15:44:23.643Z | false |
| 9-2-LEO-ORG-WORLDLINE01                | FAD0072      | modify_Directory_FA_Attributes  | 2023-01-17T13:01:01.662Z | false |
| 9-2-LEO-ORG-WORLDLINE01                | FAD0042      | modify_Directory_FA_Attributes  | 2023-01-17T13:01:01.756Z | false |
| 9-2.51.19999998                        | abcdef       | delete_Directory_Entry          | 2023-01-23T10:19:23.314Z | false |
| 9-2.51.19999998                        | 123456       | add_Directory_Entry             | 2023-01-23T10:23:57.781Z | false |
| 9-2.51.19999998                        | abcdef       | delete_Directory_Entry          | 2023-01-23T10:34:00.574Z | false |
| 9-2.51.19999998                        | 123456       | add_Directory_Entry             | 2023-01-23T10:35:21.963Z | false |
| 9-1.032.12345678                       | SYS_BGS      | modify_Directory_Entry          | 2023-01-29T22:10:02.879Z | false |
| 9-1.032.12345678                       | SYS_BGS      | modify_Directory_Entry          | 2023-01-30T15:29:16.439Z | false |
| 9-2.187.12345678                       | 123456       | delete_Directory_Entry          | 2023-02-07T09:52:02.840Z | false |
| 9-2.187.12345678                       | 123456       | delete_Directory_Entry          | 2023-02-07T12:31:12.664Z | false |
| 9-2.187.87654321                       | 123456       | add_Directory_Entry             | 2023-02-07T13:45:01.621Z | false |
| 9-2.187.12345678                       | abcdef       | delete_Directory_Entry          | 2023-02-07T14:10:39.518Z | false |
```

#### Return type

[DirectoryEntries](openapi-directory-administration.html) (Schema in der OpenAPI-Definition I_Directory_Administration)

#### Example data

Content-Type: application/json

#### Berechtigungen I_Directory_Administration (Holder Attribut)

Die Daten im VZD dienen als Grundlage für TI Anwendungen. Zur Vermeidung von versehentlichen Änderungen – welche zu Problemen in TI Anwendungen führen können – wurden Berechtigungen für das Ändern von VZD Datensätzen eingeführt. Diese werden über das Attribut „holder“ realisiert.  
  
Bei der Registrierung für die Nutzung der VZD Schnittstelle I_Directory_Administration erfolgt die Festlegung der clientId - welche in das Attribut „holder“ eingetragen wird - für den jeweiligen Antragsteller.  
  
**Zugriffsprüfungen über das „holder“ Attribut**  
  
Für VZD Basisdatensätze erfolgt die Prüfung der Berechtigung bei jedem schreibenden/löschenden Zugriff (siehe Anforderungen A_20272 und A_20273) und bei der Synchronisation (siehe Anforderung A_21230):

- Wenn das „holder“ Attribut des VZD Basisdatensatzes nicht befüllt (also leer) ist, werden Änderungen des VZD Basisdatensatzes erlaubt.

- Wenn das „holder“ Attribut des VZD Basisdatensatzes befüllt ist und der aktuelle Client (identifiziert durch Attribut clientId des Access Tokens) in dem „holder“ Attribut enthalten ist (ein Wert des „holder“ Attributs muss der clientId entsprechen), werden Änderungen des VZD Basisdatensatzes und die Synchronisation (Operation read_Directory_Entry_for_Sync) erlaubt.

- In allen anderen Fällen wird der schreibende/löschende Zugriff auf den VZD Basisdatensatz abgelehnt (http Status Code 403).

**Befüllung des „holder“ Attributs**  
  
Bei dem Anlegen eines VZD Basisdatensatzes (Operation add_Directory_Entry) und bei Änderungen eines VZD Basisdatensatzes (Operation modify_Directory_Entry) kann das Attribut „holder“ angegeben werden (siehe Anforderung A_20271 und A_20272):  

- Wird das „holder“ Attribut nicht befüllt, werden Zugriffe auf diesen VZD Basisdatensatz nicht eingeschränkt.

- Wird das „holder“ Attribut mit bis zu 100 Eigentümer des VZD Basisdatensatzes befüllt, haben nur diese Eigentümer schreibenden / löschenden Zugriff auf diesen VZD Basisdatensatz und können ihn mit der Paging Funktion der Synchronisationsoperation read_Directory_Entry_for_Sync lesen.

Zur Aktualisierung des Attributs „holder“ mit Operation modify_Directory_Entry muss immer das gesamte Attribut geschrieben werden (siehe Anforderung A_20271 und A_20272):

- Der Client muss – wenn er nicht alle Werte vorliegen hat – erst den VZD Basisdatensatz lesen (Operation read_Directory_Entry),

- die Werte von Attribut „holder“ aktualisieren und dann

- den VZD Basisdatensatz mit den gesamten Werten des Attributs „holder“ schreiben.

Wenn der Client das Attribut „holder“ befüllt und seine eigene clientId nicht einträgt, dann hat er nach Ausführung der Operation keinen schreibenden/löschenden Zugriff mehr auf diesen VZD Basisdatensatz.  
Falls ein Kartenherausgeber sich unberechtigt als holder für einen Eintrag angegeben hat, kann man das über das Logfile des VZD herausfinden und zwischen den betroffenen Kartenherausgebern zur Klärung bringen.  

**Belegung des Holder Attributs**  
  
Bei mehrfacher Belegung des „holder“ Attributs erhält jeder eingetragene Client die Rechte für schreibende Zugriffe auf den VZD Basisdatensatz.  
Jeder Client, der als Holder eingetragen ist kann weitere holder dazu nehmen oder entfernen. Sobald er sich selbst entfernt ist der Client "ausgesperrt".  
Bei Aktualisierung des „holder“ Attributs über Operation modify_Directory_Entry muss immer der gesamte Inhalt des Attributs geschrieben werden.  
  
Beispiel für den Inhalt eines Attributs „holder“, das um die Werte "KartenHerausgeber3" und "TSP3" ergänzt werden soll:  

- Aktueller Inhalt Attributs „holder“ vor der Aktualisierung:

"holder": \[ "KartenHerausgeber1", "KartenHerausgeber2", "TSP1", "TSP2" \]

- In Operation modify_Directory_Entry ist der gesamte Inhalt des Attributs „holder“ anzugeben (die Reihenfolge der Werte ist beliebig):

„holder": \[ "KartenHerausgeber1", "KartenHerausgeber2", "TSP1", "TSP2", "KartenHerausgeber3", "TSP3" \]

**Zusammenarbeit zwischen TSP und Kartenherausgeber**

Für die Zusammenarbeit von Kartenherausgebern und TSPs werden folgende Varianten unterstützt

- Kartenherausgeber pflegt seine Daten und Zertifikate

Der Kartenherausgeber registriert sich beim VZD für die Schnittstelle I_Directory_Administration. Er trägt seine clientId in das „holder“ Attribut seiner VZD Basisdatensätze ein und beschränkt damit die Änderungen an diesen Basisdatensätzen. Die Zertifikate für diese VZD Basisdatensätze werden ebenfalls durch den Kartenherausgeber eingetragen und gelöscht.

- TSP pflegt die gesamten Daten eines Kartenherausgebers inklusive Zertifikaten

Der TSP wird vom Kartenherausgeber mit der Pflege der gesamten VZD Daten des Kartenherausgebers beauftragt. Der TSP registriert sich dafür beim VZD für die Schnittstelle I_Directory_Administration und weist seine Beauftragung durch den Kartenherausgeber nach. Er trägt seine clientId in das „holder“ Attribut seiner VZD Basisdatensätze ein und beschränkt damit die Änderungen an diesen Basisdatensätzen. Die Zertifikate für diese VZD Basisdatensätze werden durch den TSP eingetragen.

Empfehlung: Zusätzlich zur clientId des TSPs wird auch die clientId des Kartenherausgebers in das „holder“ Attribut eingetragen.

- Kartenherausgeber pflegt VZD Basisdaten und der TSP die Zertifikate

Der Kartenherausgeber registriert sich beim VZD für die Schnittstelle I_Directory_Administration. Er trägt seine clientId in das „holder“ Attribut seiner VZD Basisdatensätze ein und beschränkt damit die Änderungen an diesen Basisdatensätzen. Die Zertifikate für diese VZD Basisdatensätze werden durch den TSP eingetragen und gelöscht. Für die Verwaltung der Zertifikate muss der TSP nicht in das „holder“ Attribut aufgenommen werden.

<div class="alert alert-info" markdown="1">

**Hinweis:** Das Eintragen von Zertifikaten in den VZD wird durch das „holder“ Attribut nicht beschränkt, das Zertifikat muss aber immer zur TelematikID des VZD Basisdatensatzes passen und gültig sein. Unter gültige Zertifikate fallen  
- ausgestellte, aber nicht aktivierte Zertifikate und  
- vollständig gültige Zertifikate (prüfbar über OCSP).

</div>

  
**Aktivierung der Berechtigungen (Prüfung über „holder“ Attribut)**

Die Prüfung der Berechtigungen für VZD Basisdatensätze erfolgt in folgenden Schritten:

1.  Befüllung des „holder“ Attributs

    1.  Das „holder“ Attribut wird von den Clients befüllt.

    2.  Der VZD führt noch keine Prüfung der Berechtigungen auf Basis des „holder“ Attributs aus.

    3.  Der VZD prüft die angegebenen Werte des „holder“ Attributs gegen die hinterlegten Client_IDs.

2.  Prüfung der Befüllung

    1.  Die gematik prüft mit statistischen VZD Reports den Stand der Befüllung des „holder“ Attributs.

    2.  Die Kartenherausgeber bzw. beauftragten TSPs prüfen die Befüllung „ihrer“ VZD Basisdatensätze.

3.  **Aktivierung der Berechtigungsprüfung** (aktueller Status: Berechtigungsprüfung wurde aktiviert)

    1.  Der VZD prüft die Berechtigungen bei Änderungen an den VZD Basisdatensätzen.

    2.  Für VZD Basisdatensätzen ohne befülltes „holder“ Attribut erfolgt weiterhin keine Prüfung.

Versehentlich fehlerhaft eingetragene Berechtigungen müssen durch einen aktuellen Eigentümer des VZD Basisdatensatzes korrigiert werden:

- Wenn das „holder“ Attribut keine Werte enthält, kann jeder berechtigte Client die korrekten Werte eintragen.

- Wenn ein Kartenherausgeber nicht (mehr) als "holder" eingetragen ist, muss er sich an einen der eingetragenen "holder" wenden und sich eintragen lassen.

- Kartenherausgeber, die als "holder" in dem VZD Basisdatensatz eingetragen sind und fehlerhafte Daten im "holder" Attribut feststellen, können die Werte des Attributs korrigieren.

  
  

#### Prüfungen beim Eintragen von Daten zur Verbesserung der Datenqualität

Zur Verbesserung der Datenqualität werden im VZD zusätzliche Prüfungen beim Eintragen der Daten implementiert.

<span id="Tabelle_Plausi"></span>

<table>
<colgroup>
<col style="width: 6%" />
<col style="width: 10%" />
<col style="width: 6%" />
<col style="width: 78%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Nr</strong></th>
<th style="text-align: left;"><strong>Status</strong></th>
<th style="text-align: left;"><strong>FHIR-VZD<br />
Sync<br />
relevant</strong></th>
<th style="text-align: left;"><strong>Beschreibung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>V001</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Wenn countryCode==DE gilt für stateOrProvinceName der Wertebereich des CodeSystems <a href="CodeSystem-Region.html">VZD-FHIR-Directory</a> für die Region (Wertebereich). Andere Schreibweisen werden nicht zugelassen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V002</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Wenn countryCode==DE muss postalCode eine 5 stellige Nummer sein.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V003</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>countryCode muss 2-Stellige ISO Code sein. Siehe <a href="https://www.iso.org/obp/ui/#search/code/">ISO 3166 "Alpha-2 code"</a>.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V004</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Bei SMC-B muss specialization folgendes Format haben: urn:psc:{OID Codesystem}:{Code}, wobei CodeSystems und Codes aus <a href="ValueSet-HealthcareServiceTypeVS.html">HealthcareServiceTypeVS</a> zu entnehmen sind.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V005</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Bei HBA muss specialization folgendes Format haben: urn:as:{OID Codesystem}:{Code}, wobei CodeSystems und Codes aus <a href="https://simplifier.net/vzd-fhir-directory/practitionerqualificationvs">PractitionerQualificationVS</a> zu entnehmen sind.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V006</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Überschreibt V004 für den Sektor der Apotheken. Bei SMC-B Einträgen füt Apotheken müssen für das Attribut specialization die Codes aus <a href="CodeSystem-PharmacyTypeLDAPCS.html">PharmacyTypeLDAPCS</a> (nur Code, ohne CodeSystem) verwendet werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V007</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>displayName muss mindestens 2 UTF-8 Alphanummerische Zeichen enthalten</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V008</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Prüfung auf Zugehörigkeit der Daten anhand der TelematikID. Alle Daten eines LDAP Eintrags müssen zur gleichen TelematikID gehören (z.B. Zertifikate).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V009</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Für jeden Sektor wird überprüft, welche Attribute obligatorisch sind (Grundlage ist der Implementierungsleitfaden). Wenn Attribute obligatorisch zu setzen sind, dies aber vom Pflegenden nicht befüllt wird, kann der Eintrag nicht angelegt werden. Der Sektor wird anhand der TelematikId erkannt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V010</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Verzeichnisdienst filtert die Leerzeichen (leading, trailing) automatisch. Ist das Ausfiltern nicht möglich oder fachlich unzulässig (z.B. im Zertifikat) werden diese Daten mit einem Fehler abgelehnt. Minimalprüfung: Leerzeichen am Anfang bzw. am Ende sind bei allen Attributen unzulässig.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V011</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Für SMC-B Einträge muss die ProfessionOID aus den folgenden Codes entnommen werden: [gemSpec_VZD] Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V012</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>Für HBA Einträge muss die ProfessionOID aus den folgenden Codes entnommen werden: [gemSpec_VZD] Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V013</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>ja</p></td>
<td style="text-align: left;"><p>VZD Einträge ohne ProfessionOID - Keine Prüfung an der REST Schnittstelle aber Synchronisierungsproblem.<br />
Basiseinträge ohne ProfessionOID dürfen im LDAP-VZD angelegt werden.<br />
Entsprechende Datensätze ohne ProfessionOIDs können nicht in den FHIR-VZD synchronisiert werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V014</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Bei Organisationseinträgen werden die für Personen vorgesehene Felder und title abgelehnt:<br />
</p>
<p>- Unterscheidung erfolgt anhand des Attributes isPersonalEntry (extrahiert aus Zertifikat bzw. direkter Übergabe des Attributes im REST Aufruf). - Relevant sind nur die Attribute die im REST Aufruf übergeben werden. - Die Validierung gilt nicht für Zertifikatsfelder. - Übergabe von Attribute SN (Surname) für Übernahme des Displayname ist weiterhin möglich.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>V015</p></td>
<td style="text-align: left;"><p>umgesetzt</p></td>
<td style="text-align: left;"><p>nein</p></td>
<td style="text-align: left;"><p>Der Standardwert „DE“ für den CountryCode wird bei der Anlage (AddDirectoryEntry) und Aktualisierung (ModifyDirectoryEntry) über den REST-Service RsDirectoryAdministration nicht mehr automatisch gesetzt. Bei der Anlieferung einer PLZ, StateOrProvince, City, Straße muss ein CountryCode obligatorisch angeliefert. Nicht-Anlieferung führt zu einem "Bad Request"-Fehler (Fehlercode 400)</p></td>
</tr>
</tbody>
</table>

  
  

<span id="Tabelle_TID_Mapping"></span>

Die folgende Tabelle beschreibt, wie die VZD Einträge anhand ihrer TelematikID den Attributtabellen in Kapitel 4 zugeordnet werden. Für die VZD Einträge werden die Vorgaben aus den Attributtabellen entsprechend dieser Zuordnung durch den VZD geprüft. Der Wert in Spalte "TelematikID (regEx)" ist ein Regulärer Ausdruck (Regular expression), der die zugeordneten TelematikIDs beschreibt.

| **Kapitel** | **Tabelle** | **TelematikID (regEx)** |
|------------------------|------------------------|------------------------|
| 4.2 | [Tabelle 2: Tab_VZD_Datenbeschreibung_KVen](#Tabelle_2) | "^1-20.\*" |
| 4.3 | [Tabelle 3: Tab_VZD_Datenbeschreibung_KZVen](#Tabelle_3) | "^2-2.\*" |
| 4.4 | [Tabelle 4: Tab_VZD_Datenbeschreibung_Apotheken_SMC-B](#Tabelle_4) | "(^3-…​2.\*\|^9-2.54.\*)" |
| 4.5 | [Tabelle 5: Tab_VZD_Datenbeschreibung_Apotheker\_ Pharmazieingenieure_Apothekerassistenten](#Tabelle_5) | "(^3-…​3.\*\|^9-1.(32\|33\|34).\*)" |
| 4.6 | [Tabelle 6: Tab_VZD_Datenbeschreibung_DKTIG (DKG)](#Tabelle_6) | "^5-.\*" |
| 4.7 | [Tabelle 7: Tab_VZD_Datenbeschreibung_Psychotherapeuten](#Tabelle_7) | "^4-1.\*" |
| 4.8 | [Tabelle 8: Tab_VZD_Datenbeschreibung_BÄK](#Tabelle_8) | "^1-1\*" |
| 4.9 | [Tabelle 9: Tab_VZD_Datenbeschreibung_BZÄK](#Tabelle_9) | "^2-0?1.\*" |
| 4.10 | [Tabelle 10: Tab_VZD_Datenbeschreibung_GKV-SV_SMC-B KTR](#Tabelle_10) | "^8-01.\*" |
| 4.10 | [Tabelle 11: VZD_Datenbeschreibung_GKV-SV_SM-B_KTR ePA](#Tabelle_11) | "^8-(03\|04).\*" |
| 4.11 | [Tabelle 12: Tab_VZD_Datenbeschreibung_der_SMC-B_Org](#Tabelle_12) | "^9-2.(58\|187\|210\|223\|226\|227\|228\|224\|225\|229\|230\|231\|242\|243\|244\|245\|262\|263\|264\|265\|266\|267\|268\|269\|270\|271\|284\|285\|286\|295).\*" |
| 4.12 | [Tabelle 13: Tab_VZD_Datenbeschreibung_der_SMC-B_eGBR](#Tabelle_13) | "^10-67.(245\|246\|247\|278\|279\|280\|281\|311).\*" |
| 4.13 | [Tabelle 14: Tab_VZD_Datenbeschreibung_eGBR_HBA](#Tabelle_14) | "^10-67.(232\|233\|234\|235\|236\|274\|275\|276\|277\|312).\*" |
| 4.14 | [Tabelle 15: Tab_VZD_Datenbeschreibung_der_SMC-B_WÄI](#Tabelle_15) | "^9-2.(50\|51\|34\|254\|255\|256).\*" |
| 4.15 | [Tabelle 16: Tab_VZD_Datenbeschreibung_der_SMC-B_KT_PKV](#Tabelle_16) | "^9-2.(59\|273\|303).\*" |
| 4.16 | [Tabelle 17: Tab_VZD_Datenbeschreibung_der_SMC-B_DiGA](#Tabelle_17) | "^9-2.282.\*" |
| 4.17 | [Tabelle 18: Tab_VZD_Datenbeschreibung_der_SMC-B_HWK](#Tabelle_18) | "^11-2.\*" |
| 4.18 | [Tabelle 19: Tab_VZD_Datenbeschreibung_BA_HWK](#Tabelle_19) | "^11-1.\*" |
| 4.19 | [Tabelle 20: Tab_VZD_Datenbeschreibung_NCPeH](#Tabelle_20) | "^9-2.292.\*" |

### Attributtabellen

In den folgenden Abschnitten werden für die Kartenherausgeber spezifische Festlegungen zu den Attributen des VZD getroffen.

<div class="alert alert-info" markdown="1">

**Hinweis:** Für KOM-LE wird in der externen Darstellung die Bezeichnung "KIM" genutzt. In den Spezifikationen wird aber noch der Begriff KOM-LE/komLe genutzt.

</div>

<div class="alert alert-warning" markdown="1">

**Wichtig:** Optionale Attribute - welche nicht belegt werden - sind nicht anzugeben (bitte NICHT mit leeren Wert z.B. "" belegen).

</div>

#### Wertebereiche der Attribute

<span id="Tabelle_1"></span>

Tabelle 1: TAB_VZD_Wertebereiche_der_Attribute

| **Attribut** | **gültige Werte** | **Beschreibung** |
|------------------|-----------------------------|--------------------------|
| stateOrProvinceName | Siehe Wertebereich des CodeSystems [VZD-FHIR-Directory](CodeSystem-Region.html) |  |
| countryCode | Werte gemäß ISO-3166-1 ALPHA-2 | Der Standardwert „DE“ für den CountryCode wird bei der Anlage und Aktualisierung nicht automatisch gesetzt. Bei der Anlieferung einer PLZ, StateOrProvince, City, Straße muss ein CountryCode obligatorisch angeliefert. Nicht-Anlieferung führt zu einem "Bad Request"-Fehler (Fehlercode 400) |

  
  

#### Kassenärztliche Vereinigungen (SMC-B-Eintrag)

<span id="Tabelle_2"></span>

Tabelle 2: Tab_VZD_Datenbeschreibung_KVen

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 10%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer der Betriebsstätte</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Betriebsstätte</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Betriebsstätte</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Betriebsstätte oder KV-Region</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Betriebsstättennummer der Praxis<br />
Das Attribut kann nur einmal vorkommen. Der Wert wird von der KV vergeben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100)<br />
<strong>Für Einträge der Leistungserbringer-Organisationen (SMC-B Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>).<br />
urn:psc:&lt;OID Codesystem:Code&gt;<br />
Beispiel für Allgemeinmedizin: urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ALLG</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.<br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
</p>
<p>Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000)<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Kassenzahnärztliche Vereinigungen (SMC-B Eintrag)

<span id="Tabelle_3"></span>

Tabelle 3: Tab_VZD_Datenbeschreibung_KZVen

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 10%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Betriebsstätte oder KZV-Region</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Enthält Abrechnungsnummer der Zahnarztpraxis. Der Wert wird von der KZV vergeben.<br />
KZV&lt;KZV-Nummer&gt;_&lt;Abrechnungsnummer&gt;<br />
Stelle 1-3: "KZV"<br />
Stelle 4-5: KZV-Nummer, zweistellig<br />
Stelle 6: "_"<br />
Stelle 7-12: Abrechnungsnummer der Zahnarztpraxis, sechsstellig (ggf. linksbündig mit nullen aufgefüllt)<br />
Beispiel: "KZV99_012345"</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100)<br />
<strong>Für Einträge der Leistungserbringer-Organisationen (SMC-B Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>).<br />
urn:psc:&lt;OID Codesystem:Code&gt;<br />
Beispiel für Zahnmedizin: urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:MKZH</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### SMC-B-Eintrag für Apotheken (ABDA, gematik)

<div class="alert alert-info" markdown="1">

**Hinweis:** Die ENC Zertifikate von allen aktiven Karten müssen dauerhaft gepflegt werden.  
Dafür müssen die ENC Zertifikate aller neuen SMC-B Karten in Attribut Certificate.userCertificate eingetragen werden.  
- Abgelaufene und gesperrte Zertifikate entfernt der VZD automatisch.  
- Noch nicht aktivierte Zertifikate werden in der VZD I_Directory_Query Schnittstelle erst nach Aktivierung sichtbar.  
  
Alle anderen - durch Kartenherausgeber gepflegte - Daten müssen bei Änderungen (z.B. Änderung der Adresse, Spezialisierung,…​) aktualisiert werden.

</div>

<span id="Tabelle_4"></span>

Tabelle 4: Tab_VZD_Datenbeschreibung_Apotheken_SMC-B

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 10%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer der Apotheke<br />
<br />
Aus dieser Adresse (zusammen mit postalCode, localityName, stateOrProvinceName und countryCode) werden die Geokoordinaten der Apotheke berechnet.<br />
Deshalb wird die Prüfung dieser Adresse mittels einer Kartenseite (GMaps, BingMaps, OSM, …) oder eines Adress-Validators vor dem Eintragen in den VZD empfohlen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.<br />
Für EU-Versandapotheken: EU-Versandapotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Im Attribut domainID kann der Verweis auf die Mutter-Apotheke erfasst werden.<br />
Die Inhalte werden durch die Kartenherausgeber gepflegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Im Attribut specialization werden die ApothekenTypen (OffizinApo, Versand etc) erfasst. Hierfür wird das dafür definierten CodeSysteme <a href="CodeSystem-PharmacyTypeLDAPCS.html">PharmacyTypeLDAPCS</a> genutzt . Die Inhalte werden durch die Kartenherausgeber gepflegt.<br />
Default für das Attribut ist LEER. LEER wird in der eRezept Anwendung gleich behandelt wie "Sonstige_offen".<br />
<br />
Hinweis: Beim Eintragen und Ändern der Spezialisierung über die REST Schnittstelle (I_Directory_Administration) müssen nur die Codes angegeben werden, keine weiteren Werte.<br />
Beispiele: Für "10 Offizin-Apotheke" aus <a href="CodeSystem-PharmacyTypeLDAPCS.html">PharmacyTypeLDAPCS</a> muss übergeben werden: <strong>"10"</strong><br />
Für "10 Offizin-Apotheke" UND "40 Versandapotheke" muss übergeben werden: <strong>"10","40"</strong><br />
<br />
Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (1..50).<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
<br />
Damit der SMC-B Eintrag der Apotheke korrekt durch die Anwendungen (z.B. KIM und eRezept) verarbeitet werden kann, muss das userCertificate eingetragen werden (Pflichtfeld=obligatorisch).<br />
Der VZD lässt jedoch auch Einträge ohne userCertificate zu, da dies vom Ablauf her in anderen Sektoren benötigt wird.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Hinweis: Diese Adressen werden auch für die Direktzuweisung (z.B. Zytostatika) durch Ärzte genutzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### HBA-Eintrag für Apotheker, Pharmazieingenieure und Apothekerassistenten (ABDA, gematik)

<div class="alert alert-info" markdown="1">

**Hinweis:** Die HBAs der Apotheker - inklusive ihrer Zertifikate - müssen im VZD erfasst und gepflegt werden.  
Dafür müssen die ENC Zertifikate aller neuen HBA Karten in Attribut Certificate.userCertificate eingetragen werden.  
- Abgelaufene und gesperrte Zertifikate entfernt der VZD automatisch.  
- Noch nicht aktivierte Zertifikate werden in der VZD I_Directory_Query Schnittstelle erst nach Aktivierung sichtbar.  
  
Alle anderen - durch Kartenherausgeber gepflegte - Daten müssen bei Änderungen (z.B. Änderung der Adresse, Spezialisierung,…​) aktualisiert werden.

</div>

<span id="Tabelle_5"></span>

Tabelle 5: Tab_VZD_Datenbeschreibung_Apotheker_Pharmazieingenieure_Apothekerassistenten

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 9%" />
<col style="width: 73%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut wird genutzt, um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: spezifisches Kennzeichen der Apotheker<br />
Kann mehrfach vorkommen (0..100).<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (0..100).<br />
<strong>Für Einträge der Leistungserbringer (HBA-Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>).<br />
urn:as:&lt;OID Codesystem:Code&gt;<br />
<br />
Beispiel für Apotheker/Fachapotheker:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:70<br />
<br />
Beispiel für Pharmazieingenieure:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:180<br />
<br />
Beispiel für Apothekerassistenten:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:182<br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Zertifikat<br />
Kann mehrfach vorkommen (0..50).<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für diese Berufsguppe(n) nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### DKTIG (i.A.d.DKG) - Krankenhaus, Krankenhausapotheke, Vorsorge-und Rehabilitationseinrichtungen (SMC-B-Eintrag)

<span id="Tabelle_6"></span>

Tabelle 6: Tab_VZD_Datenbeschreibung_DKTIG (DKG)

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 10%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong><br />
</th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong><br />
</th>
<th style="text-align: left;"><strong>Erläuterung</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
* *<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Institution gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer der Institution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Institution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Institution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Institution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Institutionskennzeichen<br />
Das Attribut kann nur einmal (ein Wert) pro VZD Eintrag (Telematik-ID) vorkommen. Der Wert wird von der Arge IK (Sankt Augustin) vergebenen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
<strong>Für Einträge der Leistungserbringer-Organisationen (SMC-B Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>).<br />
urn:psc:&lt;OID Codesystem:Code&gt;<br />
Beispiel für Krankenhaus: urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:GESU</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Psychotherapeuten (HBA-Eintrag)

<span id="Tabelle_7"></span>

Tabelle 7: Tab_VZD_Datenbeschreibung_Psychotherapeuten

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 10%" />
<col style="width: 71%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (Adresse der Betriebsstätte)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl (Adresse der Betriebsstätte)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort (Adresse der Betriebsstätte)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland (Adresse der Betriebsstätte)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: spezifisches Kennzeichen der Psychotherapeuten<br />
Kann mehrfach vorkommen (0..100).<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
<strong>Für Einträge der Leistungserbringer (HBA-Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>).<br />
urn:as:&lt;OID Codesystem:Code&gt;<br />
<br />
Werte für Psychotherapeuten:<br />
Kinder- und Jugendlichenpsychotherapeut: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:76<br />
Psychologischer Psychotherapeut: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:82<br />
Psychotherapeut: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:183<br />
Fachpsychotherapeut für Kinder und Jugendliche: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:184<br />
Fachpsychotherapeut für Erwachsene: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:185</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat des HBA<br />
Kann mehrfach vorkommen (0..50).<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für diese Berufsguppe(n) nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Ärzte-Kammern (HBA-Eintrag)

<span id="Tabelle_8"></span>

Tabelle 8: Tab_VZD_Datenbeschreibung_BÄK

<table>
<colgroup>
<col style="width: 17%" />
<col style="width: 9%" />
<col style="width: 74%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">LDAP-Directory Attribut</th>
<th style="text-align: left;">Pflichtfeld aus Sicht Pflege und Nutzung?</th>
<th style="text-align: left;">Erläuterung</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut wird genutzt, um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: spezifisches Kennzeichen der Ärzte<br />
Kann mehrfach vorkommen (0..100).<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
<strong>Für Einträge der Leistungserbringer (HBA-Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>).<br />
urn:as:&lt;OID Codesystem:Code&gt;<br />
Beispiel für FA Allgemeinmedizin: urn:as:1.2.276.0.76.5.514:011001</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Zertifikat<br />
Kann mehrfach vorkommen (0..50).<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: LANR<br />
Die lebenslange Arztnummer, kurz LANR, dient der Suche nach Ärzten. Insbesondere für die Suche durch Clients, welche die TelematikID nicht vorliegen haben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Zahnärzte-Kammern (HBA-Eintrag)

<span id="Tabelle_9"></span>

Tabelle 9: Tab_VZD_Datenbeschreibung_BZÄK

<table>
<colgroup>
<col style="width: 19%" />
<col style="width: 10%" />
<col style="width: 71%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">LDAP-Directory Attribut</th>
<th style="text-align: left;">Pflichtfeld aus Sicht Pflege und Nutzung?</th>
<th style="text-align: left;">Erläuterung</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland (berufliche Adresse)<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut wird genutzt, um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: spezifisches Kennzeichen der Zahnärzte<br />
Kann mehrfach vorkommen (0..100).<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
<strong>Für Einträge der Leistungserbringer (HBA-Eintrag)</strong><br />
Der Wertebereich entspricht den in hl7 definierten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>).<br />
urn:as:&lt;OID Codesystem:Code&gt;<br />
Beispiel für Zahnarzt: urn:as:1.2.276.0.76.5.492:1</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Zertifikat<br />
Kann mehrfach vorkommen (0..50).<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für diese Berufsguppe(n) nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### GKV-SV (SMC-B-Eintrag)

Hinweis: Wenn die Suche ausschließlichen nach der Domain-ID erfolgt, kann das Ergebnis mehrere Einträge umfassen. Daher sollte immer der entryType bei der Suche mit angegeben werden.

<span id="Tabelle_10"></span>

Tabelle 10: Tab_VZD_Datenbeschreibung_GKV-SV_SMC-B KTR

<table>
<colgroup>
<col style="width: 24%" />
<col style="width: 12%" />
<col style="width: 64%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut otherName wenn vorhanden, sonst commonName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straßenanschrift und Hausnummer gemäß Krankenkassenhauptsitz<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut streetAddress).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut postalCode).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort des Krankenkassenhauptsitzes<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut localityName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name der Organisation<br />
<br />
Der Wert wird von der pflegenden aus dem Zertifikat übernommen (Attribut organizationName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Institutionskennzeichen<br />
Kann mehrfach vorkommen (0..100).<br />
<br />
Der Wert wird vom GKV-SV festgelegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>1<br />
Der Wert wird vom GKV-SV festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B KTR<br />
Kann mehrfach vorkommen (0..50).<br />
Format: DER, Base64 kodiert<br />
Das Zertifikat wird von der pflegenden Stelle (TSP) eingetragen.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
<br />
Wird vom VZD auf TRUE gesetzt, wenn die Daten über die Schnittstelle I_Directory_Administration eingetragen werden.<br />
<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland<br />
<br />
Der Wert wird für SMC-B KTR nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.<br />
Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B KTR nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

<span id="Tabelle_11"></span>

Tabelle 11: VZD_Datenbeschreibung_GKV-SV_SM-B_KTR ePA

<table>
<colgroup>
<col style="width: 24%" />
<col style="width: 12%" />
<col style="width: 64%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut otherName wenn vorhanden, sonst commonName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straßenanschrift und Hausnummer gemäß Krankenkassenhauptsitz<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut streetAddress).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut postalCode).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort des Krankenkassenhauptsitzes<br />
<br />
Der Wert wird von der pflegenden Stelle aus dem Zertifikat übernommen (Attribut localityName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name der Organisation<br />
<br />
Der Wert wird von der pflegenden aus dem Zertifikat übernommen (Attribut organizationName).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Der Wert wird vom GKV-SV festgelegt: 9-stellige Ziffer mit Bildungsregel: Stelle 1 und 2: 98, Stelle 3-9: Regionalbereich, Seriennummer und Prüfziffer des Institutionskennzeichens. Kann mehrfach vorkommen (0..100). Die Befüllung erfolgt bei technischer Notwendigkeit.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>0<br />
Der Wert wird vom GKV-SV festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B KTR ePA<br />
Kann mehrfach vorkommen (0..50).<br />
Format: DER, Base64 kodiert<br />
Das Zertifikat wird von der pflegenden Stelle (TSP) eingetragen.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Wert == FALSE für SMC-B KTR ePA<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.<br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
<br />
Wird vom VZD auf TRUE gesetzt, wenn die Daten über die Schnittstelle I_Directory_Administration eingetragen werden.<br />
<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B KTR ePA nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B KTR ePA nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B KTR ePA nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland<br />
<br />
Der Wert wird für SMC-B KTR ePA nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.<br />
Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B KTR ePA nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### SMC-B-Org-Eintrag (gematik)

<span id="Tabelle_12"></span>

Tabelle 12: Tab_VZD_Datenbeschreibung_der_SMC-B_Org

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 15%" />
<col style="width: 62%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### eGBR – Nichtärztliche Institutionen (SMC-B-Eintrag)

eGBR Einträge werden im Verzeichnisdienst durch den TSP angelegt. Der TSP trägt in das Attribut `holder` der Wert `egbr` und seine eigene clientID ein. Damit sind diese Einträge durch eGBR Clients und die Clients des TSPs änderbar.

<span id="Tabelle_13"></span>

Tabelle 13: Tab_VZD_Datenbeschreibung_der_SMC-B_eGBR

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: IK (Institutionskennzeichen) der Leistungserbringerinstitution<br />
Dieses Attribut kann nur einmal vorkommen. Der Wert wird von der ARGE-IK vergeben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
Der Wertebereich entspricht den in HL7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>) für nicht-ärztliche Fachrichtungen.<br />
urn:psc:&lt;OID Codesystem:Code&gt;<br />
Beispiel für Pflege und Betreuung: urn:psc:1.3.6.1.4.1.19376.3.276.1.5.5:PFL</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Festlegung Änderungsrechte:<br />
Wert „egbr“ und die „clientID“ des eintragenden TSP<br />
<br />
Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### eGBR – Weitere Gesundheitsfachberufe (HBA-Eintrag)

eGBR Einträge werden im Verzeichnisdienst durch den TSP angelegt. Der TSP trägt in das Attribut "holder" der Wert "eGBR" und seine eigene clientID ein. Damit sind diese Einträge durch eGBR Clients und die Clients des TSPs änderbar.

<span id="Tabelle_14"></span>

Tabelle 14: Tab_VZD_Datenbeschreibung_eGBR_HBA

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 10%" />
<col style="width: 72%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Berufsbezeichnung im Klartext entsprechend der Tabelle Profession-OID</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
Der Wertebereich entspricht den in hl7 definierten Werten<strong>( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>)</strong> für nicht ärztliche Berufe.<br />
urn:as:&lt;OID Codesystem:Code&gt;<br />
Beispiel Notfallsanitäter: urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:88</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Zertifikat<br />
Kann mehrfach vorkommen (0..50).<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für diese Berufsguppe(n) nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Festlegung Änderungsrechte:<br />
Wert „egbr“ und die „clientID“ des eintragenden TSP<br />
<br />
Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.<br />
<br />
Bezeichner: Beschreibung<br />
Dieses Attribut ermöglicht, das Zertifikat zu beschreiben, um die Administration des VZD-Eintrags zu vereinfachen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### gematik - Weitere ärztliche Institutionen (SMC-B-Eintrag)

<span id="Tabelle_15"></span>

Tabelle 15: Tab_VZD_Datenbeschreibung_der_SMC-B_WÄI

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
Der Wertebereich entspricht den in HL7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>).<br />
</p>
<p>urn:psc:&lt;OID Codesystem:Code&gt;<br />
<br />
Standardbelegung:<br />
Betriebsstätte Arbeits- und Betriebsmedizin:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ARBE<br />
<br />
Betriebsstätte Öffentlicher Gesundheitsdienst:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:GESU<br />
<br />
Betriebsstätte Privat-Arzt:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:CHIR<br />
<br />
Betriebsstätte Privat-Zahnarzt:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:MKZH<br />
<br />
Betriebsstätte Privat-Psychotherapeut:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:PST<br />
<br />
Betriebsstätte Eigeneinrichtung $140 SGB V:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ALLG<br />
<br />
Betriebsstätte Sanitätsdienst Bundeswehr:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ALLG</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### gematik - Weitere Kostenträger und PKV (SMC-B-Eintrag)

<span id="Tabelle_16"></span>

Tabelle 16: Tab_VZD_Datenbeschreibung_der_SMC-B_KT_PKV

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Leistungserbringerinstitution gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch<br />
<br />
<br />
</p>
<p>optional</p></td>
<td style="text-align: left;"><p>Obligatorisch für alle VZD-Einträge mit dem Institutionskennzeichen (IK) zu befüllen, deren TelematikID mit folgenden Prefixen beginnt:</p>
<ul>
<li><p>9-2.59.* (Private Krankenversicherung oder Weiterer Kostenträger)</p></li>
</ul>
<p>Für alle anderen VZD-Einträge: nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### gematik – DiGA (SMC-B-Eintrag)

<span id="Tabelle_17"></span>

Tabelle 17: Tab_VZD_Datenbeschreibung_der_SMC-B_DiGA

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Leistungserbringerinstitution gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>nicht belegt</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Handwerkskammern – Nichtärztliche Institutionen (SMC-B-Eintrag)

Einträge für Betriebe der Gesundheitshandwerke werden im Verzeichnisdienst durch den Anbieter SMC-B angelegt. Der Anbieter SMC-B trägt in das Attribut holder den Wert der jeweils zuständigen Handwerkskammer und seine eigene clientID ein. Damit sind diese Einträge durch Handwerkskammer-Clients und die Clients des Anbieters SMC-B änderbar.  
  

<span id="Tabelle_18"></span>

Tabelle 18: Tab_VZD_Datenbeschreibung_der_SMC-B_HWK

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben, wird sn auf einen leeren Wert gesetzt ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn gelöscht ("-" im LDAP-View).</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Hat keine Auswirkungen auf das sn Attribut.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Betriebsstätte gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut um die Suche einzuschränken und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Leistungserbringerinstitution</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Organisation<br />
Dieses Attribut ist ein optionales zweites Namensattribut und wird befüllt bei Bedarf. Ebenso wie displayName ist es geeignet, um nach einem Namen zu filtern und ihn im Suchergebnis anzuzeigen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: IK (Institutionskennzeichen) der Leistungserbringerinstitution<br />
Dieses Attribut kann nur einmal vorkommen. Der Wert wird von der ARGE-IK vergeben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
Der Wertebereich entspricht den in HL7 definierten und für ePA festgelegten Werten (<a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.practiceSettingCode</a>) für Fachrichtungen der Gesundheitshandwerke.<br />
<br />
Betriebsstätte Augenoptiker:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:AUGE<br />
Betriebsstätte Hörakustiker:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:HNOH<br />
Betriebsstätte Orthopädieschuhmacher:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ORTH<br />
Betriebsstätte Orthopädietechniker:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:ORTH<br />
Betriebsstätte Zahntechniker:<br />
urn:psc:1.3.6.1.4.1.19376.3.276.1.5.4:MZKH<br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Festlegung Änderungsrechte:<br />
Wert „clientID“ der Handwerkskammer („HWK&lt;ID&gt;“) und die „clientID“ des eintragenden TSP<br />
Kürzel "HWK&lt;ID&gt;" mit ID aus den letzten beiden Ziffern der Handwerkskammer-ID (die drei führenden Nullen fallen weg) gemäß<br />
<a href="https://www.xrepository.de/details/urn:xoev-de:xunternehmen:codeliste:handwerkskammern">https://www.xrepository.de/details/urn:xoev-de:xunternehmen:codeliste:handwerkskammern</a> Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### Handwerkskammern – Weitere Gesundheitsfachberufe (BA-Eintrag)

Einträge für Betriebe der Gesundheitshandwerke werden im Verzeichnisdienst durch den Anbieter HBA angelegt. Der Anbieter HBA trägt in das Attribut holder den Wert der jeweils zuständigen Handwerkskammer und seine eigene clientID ein. Damit sind diese Einträge durch Handwerkskammer-Clients und die Clients des Anbieters HBA änderbar.  
  

<span id="Tabelle_19"></span>

Tabelle 19: Tab_VZD_Datenbeschreibung_BA_HWK

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname<br />
Wird vom VZD beim Anlegen des Datensatzes (Operation add_Directory_Entry) aus dem Zertifikatsattribut givenName übernommen, wenn der Client von Schnittstelle I_Directory_Administration keinen Wert angibt (im REST Aufruf wird Attribut givenName nicht übergeben).<br />
<br />
Wird über die Schreiboperationen (modify_Directory_Entry) von Schnittstelle I_Directory_Administration für givenName ein Inhalt geliefert, so dieser Wert für das Attribut gesetzt.<br />
Mit Übergaben von "" wird das Attribut givenName auf einen leeren Wert gesetzt. Ein leerer Wert für das Attribut wird bei der Replikation auf die redundanten, performanten LDAP-Server - welche die LDAP Suchanfragen beantworten - auf "-" gesetzt. Diesen Wert erhalten die Clients vom LDAP VZD für dieses leere Attribut.<br />
<br />
Wird dem Verzeichniseintrag ein neues Zertifikat hinzu gefügt (Operation add_Directory_Entry_Certificate), wird der aktuelle Wert des Attributs durch der Wert aus Zertifikatsattribut givenName überschrieben.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Nachname<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Verhalten der Befüllung des Attributs bei Nutzung der Operationen</p>
<ul>
<li><p>add_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
<li><p>Wird sn und displayName nicht als Parameter übergeben und ein Zertifikat übergeben, wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt.</p></li>
</ul></li>
<li><p>modify_Directory_Entry:</p>
<ul>
<li><p>Wird sn als Parameter übergeben, wird der angegebene Wert übernommen.</p></li>
<li><p>Wird sn nicht als Parameter übergeben, wird sn als Kopie von Parameter displayName gesetzt.</p></li>
</ul></li>
<li><p>add_Directory_Entry_Certificate</p>
<ul>
<li><p>Bei dem Hinzufügen eines Zertifikats wird sn mit dem Inhalt von Attribut surName aus dem Zertifikat gefüllt/überschrieben.</p></li>
</ul></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Name<br />
Wird von E-Mail-Clients für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen verwendet.<br />
<br />
Bei Nutzung der Schreiboperationen von Schnittstelle I_Directory_Administration wird cn als Kopie von Attribut displayName gesetzt, wenn cn nicht als Parameter übergeben wird. Wird cn als Parameter übergeben, wird der angegebene Wert übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Das Attribut otherName ist veraltet und wird in einer zukünftigen Version aus dem Datenmodell entfernt.<br />
<br />
Bezeichner: Anderer Name<br />
Wird vom VZD aus dem Zertifikatsattribut otherName übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt. Es kann über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden. Wird über die Operation add_Directory_Entry von Schnittstelle I_Directory_Administration für displayName kein Inhalt geliefert, so wird in displayName der Wert "-" gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet<br />
Kann mehrfach vorkommen (1..100).<br />
Der Wertebereich entspricht den in hl7 definierten Werten (<a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#DocumentEntry.authorSpecialty</a>) für nicht-ärztliche Berufe.<br />
<br />
Augenoptiker:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:121<br />
Hörakustiker:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:122<br />
Orthopädieschuhmacher:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:129<br />
Orthopädietechniker:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:130<br />
Zahntechniker:<br />
urn:as:1.3.6.1.4.1.19376.3.276.1.5.11:131<br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für diese Berufsguppe(n) nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Festlegung Änderungsrechte:<br />
Wert „clientID“ der Handwerkskammer („HWK&lt;ID&gt;“) und die „clientID“ des eintragenden TSP<br />
Kürzel "HWK&lt;ID&gt;" mit ID aus den letzten beiden Ziffern der Handwerkskammer-ID (die drei führenden Nullen fallen weg) gemäß<br />
<a href="https://www.xrepository.de/details/urn:xoev-de:xunternehmen:codeliste:handwerkskammern">https://www.xrepository.de/details/urn:xoev-de:xunternehmen:codeliste:handwerkskammern</a><br />
Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel<br />
Der Wert wird von der pflegenden Stelle festgelegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  

#### gematik – NCPeH - National Contact Point for eHealth (SMC-B-Eintrag)

Einträge für National Contact Point for eHealth werden im Verzeichnisdienst durch die gematik angelegt.  
  

<span id="Tabelle_20"></span>

Tabelle 20: Tab_VZD_Datenbeschreibung_NCPeH

<table>
<colgroup>
<col style="width: 18%" />
<col style="width: 12%" />
<col style="width: 70%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>LDAP-Directory Attribut</strong></th>
<th style="text-align: left;"><strong>Pflichtfeld aus Sicht Pflege und Nutzung?</strong></th>
<th style="text-align: left;"><strong>Erläuterung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>givenName</strong></p></td>
<td style="text-align: left;"><p>unzulässig</p></td>
<td style="text-align: left;"><p>Wird für den NCPeH nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>sn</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für den NCPeH nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>cn</strong><br />
<br />
</p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird nicht als Parameter übergeben und damit vom VZD als Kopie von Attribut displayName gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>otherName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für den NCPeH nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>displayName</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename<br />
Dieses Attribut wird genutzt, um den Namen der Person gegenüber dem Anwender darzustellen (Verwendung als Filter-Attribut, um die Suche einzuschränken, und bei der Darstellung des Ergebnisses).<br />
<br />
Dieses Attribut wird durch den VZD nicht automatisch aus dem Zertifikat ermittelt.<br />
Attribut displayName muss vom Client über die Schreiboperationen von Schnittstelle I_Directory_Administration gesetzt werden.<br />
Dafür muss die deutsche amtliche Kurzform des Ländernamens aus dem Zertifikatsattribut commonName entnommen und dem VZD an Schnittstelle I_Directory_Administration als Attribut displayName übergeben werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>streetAddress</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Straße und Hausnummer (wenn verfügbar) der Organisation.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>postalCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Postleitzahl der Organisation.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>localityName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Ort der Organisation.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>stateOrProvinceName</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: Bundesland der Organisation.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>countryCode</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Siehe TAB_VZD_Wertebereiche_der_Attribute</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>organization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>domainID</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Nicht belegt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>specialization</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für den NCPeH nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>maxKOMLEadr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von Mail-Adressen in den KOM-LE-Fachdaten.<br />
Falls kein Wert eingetragen wurde, können beliebig viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.<br />
Falls ein Wert eingetragen wurde, können maximal so viele Mail-Adressen in den KOM-LE-Fachdaten eingetragen werden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Enc-Zertifikat der SMC-B<br />
Kann mehrfach vorkommen (0..50)<br />
Format: DER, Base64 kodiert<br />
Neue Einträge können nur mit Zertifikat angelegt werden.<br />
Die pflegende Stelle erhält das Zertifikat vom TSP.<br />
Es können Einträge ohne Zertifikat angelegt werden. Diese Einträge werden jedoch nicht über die LDAP-Abfrageschnittstelle gefunden.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>userCertificate.active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen.<br />
Wert == TRUE, wenn das userCertificate gemäß OCSP gültig ist (OCSP Response Status "good"), Wert == FALSE bei Zertifikaten von noch nicht freigeschalteten Karten (OCSP Response Status "unknown").<br />
Wenn das Attribut den Wert FALSE enthält, wird der Zertifikatseintrag nicht in die flache Liste übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>personalEntry</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD aus dem Zertifikat ermittelt und eingetragen. Wenn kein Zertifikat übergeben wird, kann es mit add_Directory_Entry als Parameter übergeben werden.<br />
Wert == TRUE, wenn baseDirectoryEntry.entryType den Wert 1 hat (Berufsgruppe), Wert == FALSE sonst (siehe [gemSpec_VZD]#Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID).<br />
Nach Löschung aller Zertifikate bleibt der Wert dieses Attributs "personalEntry" erhalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>entryType</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Eintragstyp<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
<br />
entryType kann über Operationen add_Directory_Entry und modify_Directory_Entry gesetzt werden.<br />
Wird in Operationen add_Directory_Entry ein Zertifikat angegeben wird, muss ein eventuell angegebener Parameter entryType mit dem Wert aus dem Zertifikat übereinstimmen. Bei nicht angegebenem Parameter entryType wird das Attribut entryType entsprechend dem Zertifikat gesetzt.<br />
Wird in Operationen add_Directory_Entry kein Zertifikat angegeben, muss Parameter entryType angegeben werden.<br />
Mit Operation modify_Directory_Entry kann über Request Parameter entryType das Attribut im VZD geändert werden, solange kein Zertifikat im VZD enthalten ist (welches dann einen abweichenden Wert gegenüber dem Request Parameter entryType enthalten würde).<br />
Wenn mit Operation add_Directory_Entry_Certificate ein neues Zertifikat hinzugefügt wird - welches in Bezug auf Attribut entryType vom Basisdatensatz abweicht - dann führt das zum Abbruch der Operation mit einem Fehler.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>telematikID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: TelematikID<br />
Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>lanr</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für SMC-B nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>dataFromAuthority</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen<br />
Gibt an, ob die Daten vom Kartenherausgeber stammen.<br />
Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst<br />
Wenn der Wert TRUE ist, können die Daten nicht mehr über die Schnittstelle I_Directory_Maintenance bearbeitet werden. Die Schnittstelle I_Directory_Maintenance wird von KOM-LE-Anbietern verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>holder</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>professionOID</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Profession OID<br />
Wird vom VZD anhand der in den Zertifikaten enthaltenen OIDs (Extension Admission, Attribut ProfessionOID) und dem Mapping in ab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>title</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird für den NCPeH nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>description</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Wird derzeit nicht verwendet.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>mail</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: E-Mail-Adresse<br />
Kann mehrfach vorkommen (0..1000).<br />
Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>komLeData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: komLeData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird.<br />
Wenn nicht angegeben, wird KOM-LE-Version 1.0 angenommen.<br />
Zu beachten ist bei der Auswertung bzw. Pflege dieser Daten:</p>
<ul>
<li><p>Ein komLeData-Eintrag setzt sich zusammen aus der Mail-Adresse (Attribut "mail") und der zugehörigen KOM-LE Version (Attribut "version").</p></li>
<li><p>Für jede Mail-Adresse aus dem "mail" Attribut darf es nur einen Eintrag in Datenstruktur komLeData geben. Es dürfen in komLeData keine Mail-Adressen referenziert werden, die nicht im übergeordneten "mail" Attribut enthalten sind.</p></li>
<li><p>Wenn eine Mail-Adresse gelöscht wird, muss auch ihr komLeData-Eintrag gelöscht werden.<br />
Geschrieben wird immer die gesamte Liste. Für Änderungen muss erst der aktuelle Eintrag gelesen werden und nach Änderung in der Liste der gesamte Eintrag wieder geschrieben werden.</p></li>
<li><p>Beispiel für den Wert eines komLeData-Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):<br />
</p></li>
</ul>
<pre class="text"><code>komLeData: 1.0,mc_smcb_za@dom1.komle.telematik-test
komLeData: 1.0,mz_smcb_za@dom2.kim.telematik-test
komLeData: 1.0,mz_smcb_za@dom1.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom3.kim.telematik-test
komLeData: 1.0,mb_secu_sm@dom4.kim.telematik-test
komLeData: 1.5,ak_secu_102@dom5.kim.telematik-test</code></pre>
<p>Wird vom KOM-LE-Anbieter eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>kimData</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Bezeichner: kimData<br />
kann mehrfach vorkommen (0..1000)<br />
<br />
Enthält die KOM-LE-Version des Clientmoduls der angegebenen "mail" Adresse im Attribut "version". Zusätzlich kann zur KOM-LE-Version ein "+" angegeben sein. Anhand dieser Version erkennt das sendende Clientmodul, welche KOM-LE-Version vom Empfänger-Clientmodul unterstützt wird und in welchem Format die Mail an diesen Empfänger versandt wird. Wenn ein zusätzliches "+" angegeben ist, dann können mit dieser "mail" Adresse Nachrichten größer 15MiB verarbeitet werden. Jeder Datensatz MUSS die Attribute KOM-LE-Mail-Adresse und Version enthalten (beide Attribute sind obligatorisch).<br />
<br />
Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.Jeder Datensatz kann zusätzlich ein oder mehrere Anwendungskennzeichen der angegebenen "mail" Adresse im Attribut "appTags" enthalten.<br />
<br />
Wird vom KOM-LE-Anbieter eingetragen.<br />
<br />
Beispiel für den Wert eines kimData Eintrags in der flachen Liste (Ausgabe einer LDAP Suche):</p>
<pre class="text"><code>kimData: mc_smcb_za@dom1.komle.telematik-test,1.0,eEB
kimData: mz_smcb_za@dom2.kim.telematik-test,1.0,DALE-UV|eEB
kimData: mz_smcb_za@dom1.kim.telematik-test,1.0
kimData: mb_secu_sm@dom3.kim.telematik-test,1.0
kimData: mb_secu_sm@dom4.kim.telematik-test,1.0
kimData: ak_secu_102@dom5.kim.telematik-test,1.5</code></pre></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>active</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Mit diesem Attribut im Basiseintrag kann der Client (Kartenherausgeber, TSP) die Aufnahme des VZD Eintrags in die flache Liste steuern. Wenn das Attribut beim Anlegen eines VZD Eintrags mit Zertifikat nicht angegeben wird, setzt der VZD das Attribut active auf TRUE (Default-Wert). Auch bei Änderungen anderer Attribute wird Attribut active auf den Default-.Wert TRUE gesetzt, wenn es nicht explizit in der Operation gesetzt wird.<br />
Bei FALSE wird der Eintrag vom VZD aus der flachen Liste entfernt bzw. nicht übertragen.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
<br />
Wenn der VZD beim zeitlichen Ablauf des letzten Zertifikats einen VZD Eintrag aus der flachen Liste entfernt, bleibt das Attribut active unverändert. Beim erneuten Hinzufügen eines Zertifikats wird der VZD Eintrag also wieder in die flache Liste übernommen, wenn dieses Attribut den Wert "true" enthält.<br />
<br />
Vorgabe für die Befüllung des "active" Attributs für NCPeH Einträge:<br />
</p>
<ul>
<li><p>Bei Anlage eines neuen NCPeHs wird das "active" Attribut auf "false" (inaktiv) gesetzt.</p></li>
<li><p>Nach Vervollständigung des NCPeH Eintrags im FHIR VZD wird das "active" Attribut auf "true" (aktiv) gesetzt.</p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>meta</strong></p></td>
<td style="text-align: left;"><p>optional</p></td>
<td style="text-align: left;"><p>Kann von den pflegenden Clients zur Abstimmung der Prozesse zwischen z.B. Kartenherausgeber und TSP genutzt werden. Dieses Attribut wird durch den VZD nicht ausgewertet. Die Werte für dieses Attribut müssen von den pflegenden Organisationen festgelegt und abgestimmt werden.<br />
Array von Strings (wird in LDAP auf &lt;String, String&gt; gemappt). es erfolgt keine Synchronisierung in die flache Liste.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Kann mehrfach vorkommen (0..100).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>changeDateTime</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Bezeichner: Änderungszeitstempel<br />
Der VZD setzt dieses Attribut bei jeder Schreiboperation für den Datensatz (Basisdaten und Zertifikate) auf die aktuelle Zeit. Format entsprechend RFC 3339, section 5.6.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notBefore</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>notAfter</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar. Wird vom VZD zur Ermittlung der zeitlich gültigen Zertifikate genutzt. Dieses Attribut ist nicht in der flachen Liste enthalten.<br />
Wird vom VZD automatisch eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>serialNumber</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>issuer</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p><strong>publicKeyAlgorithm</strong></p></td>
<td style="text-align: left;"><p>obligatorisch</p></td>
<td style="text-align: left;"><p>Wird vom VZD bei Eintrag eines Zertifikats aus dem Zertifikat entnommen und ist nicht änderbar.<br />
Kann zur Suche nach Zertifikaten genutzt werden.<br />
Dieses Attribut ist nicht in der flachen Liste enthalten.</p></td>
</tr>
</tbody>
</table>

  
  
NCPeH VZD Einträge werden mit folgendem Ablauf erzeugt:  

- Die NCPeH Daten - inklusive Zertifikat(en) - werden entsprechend Tabelle Tab_VZD_Datenbeschreibung_NCPeH in den LDAP VZD eingetragen. Dabei wird das "active" Attribut auf "false" (inaktiv) gesetzt.

- Der VZD synchronisiert den LDAP NCPeH Eintrag in den FHIR VZD.

- Nach der Synchronisation wird im FHIR VZD der NCPeH Eintrag um die folgenden Daten angereichert, die nicht im LDAP VZD vorhanden sind. Dafür wird die FHIR VZD Schnittstelle FHIRDirectoryOwnerAPI (/owner) mit der Authentisierung als Holder genutzt.

  - In Organization.extension:ncpehCountryEx wird das Land eingetragen, für das der NCPeH zuständig ist.

  - In HealthcareService.category wird die ProfessionOID von dem NCPeH (1.2.276.0.76.4.292) eingetragen.

  - In HealthcareService.specialty werden die unterstützten Codes ([NCPeHHealthcareServiceSpecialityVS](ValueSet-ncpeh-healthcare-service-speciality-cs.html)) für den NCPeH eingetragen.

- Nach Vervollständigung des NCPeH Eintrags im FHIR VZD wird das "active" Attribut im LDAP VZD auf "true" (aktiv) gesetzt. Die Aktivierung von dem NCPeH Datensatz im LDAP VZD wird in den FHIR VZD synchronisiert.

### Anhang A – Verzeichnisse

#### Glossar

Das Glossar wird als eigenständiges Dokument (vgl. \[gemGlossar\]) zur Verfügung gestellt.

#### Abbildungsverzeichnis

Abbildung 1: Systemüberblick, Pflege der Basisdaten

Abbildung 2: OpenAPI Editor

#### Tabellenverzeichnis

Tabelle 1: TAB_VZD_Wertebereiche_der_Attribute

Tabelle 2: Tab_VZD_Datenbeschreibung_KVen

Tabelle 3: Tab_VZD_Datenbeschreibung_KZVen

Tabelle 4: Tab_VZD_Datenbeschreibung_Apotheken_SMC-B

Tabelle 5: Tab_VZD_Datenbeschreibung_Apotheker

Tabelle 6: Tab_VZD_Datenbeschreibung_DKG

Tabelle 7: Tab_VZD_Datenbeschreibung_Psychotherapeuten

Tabelle 8: Tab_VZD_Datenbeschreibung_BÄK

Tabelle 9: Tab_VZD_Datenbeschreibung_BZÄK

Tabelle 10: Tab_VZD_Datenbeschreibung_GKV-SV_SMC-B KTR

Tabelle 11: VZD_Datenbeschreibung_GKV-SV_SM-B_KTR ePA

Tabelle 12: Tab_VZD_Datenbeschreibung_der_SMC-B_Org

Tabelle 13: Tab_VZD_Datenbeschreibung_der_SMC-B_eGBR

Tabelle 14: Tab_VZD_Datenbeschreibung_eGBR_HBA

Tabelle 15: Tab_VZD_Datenbeschreibung_der_SMC-B_WÄI

Tabelle 16: Tab_VZD_Datenbeschreibung_der_SMC-B_KT_PKV

Tabelle 17: Tab_VZD_Datenbeschreibung_der_SMC-B_DiGA

Tabelle 18: Tab_VZD_Datenbeschreibung_der_SMC-B_HWK

Tabelle 19: Tab_VZD_Datenbeschreibung_BA_HWK

Tabelle 20: Tab_VZD_Datenbeschreibung_NCPeH

#### Referenzierte Dokumente

##### Dokumente der gematik

Die nachfolgende Tabelle enthält die Bezeichnung der in dem vorliegenden Dokument referenzierten Dokumente der gematik zur Telematikinfrastruktur. Der mit der vorliegenden Version korrelierende Entwicklungsstand dieser Konzepte und Spezifikationen wird pro Release in einer Dokumentenlandkarte definiert; Version und Stand der referenzierten Dokumente sind daher in der nachfolgenden Tabelle nicht aufgeführt. Deren zu diesem Dokument jeweils gültige Versionsnummern sind in der aktuellen, von der gematik veröffentlichten Dokumentenlandkarte enthalten, in der die vorliegende Version aufgeführt wird.

| **\[Quelle\]** | **Herausgeber: Titel** |
|-----------------|-------------------------------------------------------|
| \[gemGlossar\] | gematik: Glossar der Telematikinfrastruktur |
| \[gemSpec_VZD\] | gematik: Spezifikation Verzeichnisdienst - Version: 1.18.0 |

##### Weitere Dokumente

| **\[Quelle\]** | **Herausgeber (Erscheinungsdatum): Titel** |
|----------------|--------------------------------------------|
|                |                                            |
|                |                                            |

#### Bekannte Fehler

<table>
<colgroup>
<col style="width: 21%" />
<col style="width: 26%" />
<col style="width: 53%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>ID</strong></th>
<th style="text-align: left;"><strong>Titel</strong></th>
<th style="text-align: left;"><strong>Beschreibung</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>ILF_VZD_ERR_001</p></td>
<td style="text-align: left;"><p>POST Request mit cn</p></td>
<td style="text-align: left;"><p>Die Operation POST /DirectoryEntries benötigt entgegen der Festlegung in der yaml Datei den Parameter cn.<br />
<br />
Workaround: Den cn als Parameter im Request mit angeben.<br />
<br />
<strong>Der Fehler ist im VZD bereits behoben</strong></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>ILF_VZD_ERR_002</p></td>
<td style="text-align: left;"><p>DELETE Response mit HTTP 405</p></td>
<td style="text-align: left;"><p>DELETE /DirectoryEntries/{uid} Requests werden teilweise entgegen der Festlegung in der yaml Datei mit "HTTP 405 - Method Not Allowed" beantwortet.<br />
<br />
Workaround: Im Header fehlt die Information "Accept", "application/json"<br />
Behebung: wird noch geklärt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>ILF_VZD_ERR_003</p></td>
<td style="text-align: left;"><p>POST Request ändert nur übergebene Parameter</p></td>
<td style="text-align: left;"><p>Die Operation PUT /DirectoryEntries ändert entgegen der Beschreibung im Implementierungsleitfaden und in der yaml-Datei nur die übergebenen Parameter. Die nicht übergebenen Parameter werden nicht gelöscht.<br />
<br />
<strong>Der Fehler ist im VZD bereits behoben</strong></p></td>
</tr>
</tbody>
</table>
