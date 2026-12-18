<table>
<caption>Synchronisierung LDAP VZD → FHIR VZD</caption>
<colgroup>
<col style="width: 12%" />
<col style="width: 8%" />
<col style="width: 30%" />
<col style="width: 10%" />
<col style="width: 20%" />
<col style="width: 20%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">LDAP-Attribut</th>
<th style="text-align: left;">LDAP-Eintragstyp</th>
<th style="text-align: left;">Nutzung LDAP gemäß VZD-Spec Tab_VZD_Datenbeschreibung</th>
<th style="text-align: left;">FHIR-Ressource</th>
<th style="text-align: left;">FHIR-Element</th>
<th style="text-align: left;">Bemerkungen</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="2" style="text-align: left;"><p>givenName</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Vorname, wird vom VZD aus dem Zertifikat übernommen.</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>name.given[0]</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>wird nicht verwendet</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>sn</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Name, wird vom VZD aus dem Zertifikat übernommen. Bei mehreren Zertifikaten pro Basiseintrag "gewinnt" das zuletzt importierte Zertifikat bzw. dessen sn (theoretisch können in mehreren Zertifikaten verschiedene sn enthalten sein)</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>name.family</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Wird vom VZD als Kopie des Attributs displayName übernommen.</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>(wird nicht gemapped)</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>cn</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Eintrag: Bezeichner: Nachname, Vorname</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>(wird nicht gemapped)</p></td>
<td rowspan="2" style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Eintrag: Bezeichner: Name</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>(wird nicht gemapped)</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>displayName</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename, Name nach dem der Eintrag von Nutzern gesucht wird und unter dem gefundene Einträge angezeigt werden. Konvention für HBA Einträge: Name, Vorname</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>name.text</p></td>
<td style="text-align: left;"><p>TI-Practitioner: family und given werden durch givenName und sn gesetzt: <a href="https://www.hl7.org/fhir/datatypes.html#HumanName">https://www.hl7.org/fhir/datatypes.html#HumanName</a></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Bezeichner: Anzeigename, Name nach dem der Eintrag von Nutzern gesucht wird und unter dem gefundene Einträge angezeigt werden.</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>streetAddress, postalCode, countryCode, localityName, stateOrProvinceName</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: Straße und Hausnummer Bezeichner: Postleitzahl Kann beim Anlegen des Datensatzes und beim Ändern gesetzt werden (falls nicht gesetzt, ergänzt der VZD den Defaultwert für Deutschland). Bezeichner: Ort</p>
<p>Bezeichner: Bundesland oder Region</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td rowspan="2" style="text-align: left;"><p>address.use = work address.type = postal address.text = "streetAddress, postalCode, localityName, stateOrProvinceName, countryCode" address.line = "streetAddress" address.city = localityName address.state = stateOrProvinceName address.postalCode = postalCode address.country = countryCode</p></td>
<td rowspan="2" style="text-align: left;"><p>HL7 Deutschland hat die Adresse definiert:</p>
<p><a href="https://simplifier.net/basisprofil-de-r4/addressdebasis">https://simplifier.net/basisprofil-de-r4/addressdebasis</a></p>
<p>Wird wie definiert umgesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Organization</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>title</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Titel</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>name.prefix</p></td>
<td style="text-align: left;"><p>Leer oder Titel nur mit "-" werden nicht übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>nicht verwendet</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>(wird nicht gemapped)</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>organization</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Name der Organisation oder Name der Betriebsstätte</p></td>
<td style="text-align: left;"><p><strong>offen</strong></p></td>
<td style="text-align: left;"><p><strong>offen</strong></p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Alternativer Name nach dem der Eintrag von Nutzern gesucht wird und unter dem gefundene Einträge angezeigt werden</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>alias</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>otherName</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: Anderer Name Veraltet: Wird für die Suche nach Einträgen und die Anzeige von gefundenen Einträgen nicht benötigt (siehe displayName und organization)</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td rowspan="2" style="text-align: left;"><p>Veraltet wird nicht gemapped.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
</tr>
<tr>
<td rowspan="4" style="text-align: left;"><p>specialization<br />
<br />
Format</p>
<p>urn:psc:&lt;OID Codesystem:Code&gt; oder unqualifiziertes Code-Literal</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Bezeichner: Fachgebiet Kann mehrfach vorkommen (1..100).</p>
<p>Für Einträge der Leistungserbringer (HBA-Eintrag) Der Wertebereich entspricht den in HL7 definierten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#</a> DocumentEntry.authorSpecialty). urn:as:&lt;OID Codesystem:Code&gt; Beispiel für FA Allgemeinmedizin: urn:as:1.2.276.0.76.5.114:010</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>qualification.code.coding.system = Codesystem qualification.code.coding.code = Code qualification.code.coding.display = &lt;added by FHIR-Proxy&gt;</p></td>
<td style="text-align: left;"><p>specialization enthält die medizinische Fachrichtung (Allgemein, Augen, Kinder, …​)</p>
<p>im Gegensatz zur professionOID, die die Art der LEI beschreibt (Arztpraxis, Zahnarztpraxis, Krankenhaus, …​)</p>
<p>Es werden folgenden Codes verwendet: <a href="https://simplifier.net/vzd-fhir-directory/practitionerqualificationvs">https://gematik.de/fhir/directory/ValueSet/PractitionerQualificationVS</a></p>
<p>Codesystem ist ensprechend: urn:oid:1.2.276.0.76.5.114</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>SMC-B</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: Fachgebiet Kann mehrfach vorkommen (1..100).</p>
<p>Für Einträge der Leistungserbringerorganisationen (SMC-B Eintrag) Der Wertebereich entspricht den in HL7 definierten und für ePA festgelegten Werten ( <a href="https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#">https://wiki.hl7.de/index.php?title=IG:Value_Sets_f%C3%BCr_XDS#</a> DocumentEntry.practiceSettingCode).</p></td>
<td style="text-align: left;"><p>HealthcareService.specialty</p></td>
<td style="text-align: left;"><p>Werte die nicht dem Valueset <a href="ValueSet-HealthcareSpecialtyTypeVS.html">HealthcareServiceSpecialtyVS</a> zugeordnet werden können, werden nicht gemappt. Die Synchronisation wird hierdurch nicht unterbrochen.</p></td>
<td style="text-align: left;"><p>ValueSets / Code Systems definiert: Valueset <a href="ValueSet-HealthcareSpecialtyTypeVS.html">HealthcareServiceSpecialtyVS</a><br />
Es werden Code-Literale ohne weiteres Qualifier-Prefixing nacheinander gegen die CodeSysteme <a href="CodeSystem-PharmacyHealthcareSpecialtyCS.html">PharmacyHealthcareSpecialtyCS</a> und <a href="https://simplifier.net/resolve?scope=hl7.fhir.r4.core@4.0.1&amp;filepath=package/CodeSystem-service-type.json">ServiceType</a> abgeglichen und bei Übereinstimmung übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>HealthcareService.type</p></td>
<td style="text-align: left;"><p>Werte die nicht dem Valueset <a href="ValueSet-HealthcareServiceTypeVS.html">HealthcareServiceTypeVS</a> zugeordnet werden können, werden nicht gemappt. Die Synchronisation wird hierdurch nicht unterbrochen.</p></td>
<td style="text-align: left;"><p>ValueSets / Code Systems definiert: <a href="ValueSet-HealthcareServiceTypeVS.html">HealthcareServiceTypeVS</a><br />
type.coding.system = Codesystem<br />
Mapping erfolgt nach Entfernung des Prefix. Beispiel: "urn:psc:&lt;OID Codesystem&gt;"<br />
wird gemappt auf "urn:oid:&lt;OID Codesystem&gt;"<br />
type.coding.code = Code<br />
type.coding.display = &lt;added by FHIR-Proxy&gt;</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B Apotheken</p></td>
<td colspan="3" style="text-align: left;"><p>Für Besonderheiten von Apotheken siehe zusätzlich Tabelle "Synchronisierung der Attribute professionOID &amp; specialization für Apotheken"</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>domainID</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Bezeichner: domänenspezifisches Kennzeichen des Eintrags. kann mehrfach vorkommen (0..100)</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>identifier</p></td>
<td style="text-align: left;"><p>Es wird ein "genereller" Identifier Type für diese domainID verwendet. Annahme: Identifier.type = domainID</p>
<p>KZVA<br />
Relevante TelematikIds = "^2-2.*"</p>
<p>Validierung<br />
Die domainID muss dem Pattern "^KZV\\d{2}_\\d{1,6}$" (z.B. KZV30_123456) entsprechen: Bei der Synchronisation in den VZD FHIR wird die Darstellung der Abrechnungsnummer automatisch in das Format (Pattern "^[0-9]{9}$") gemäß <a href="http://fhir.de/StructureDefinition/identifier-kzva">Identifier-Profil für die Abbildung einer KZVAbrechnungsnummer</a> konvertiert (d.h. z.B. KZV30_123456 wird in 030123456 umgewandelt). Wird bereits ein nummerischer Wert entsprechend Regex "^[0-9]{9}$" angeliefert wird dieser ohne Änderung übernommen. Wird kein valider Wert entsprechend dem Regex "^[0-9]{9}$" angeliefert wird der Wert verworfen und eine Warnung geloggt.</p>
<p>BSNR<br />
Relevante TelematikIds = "^1-20." Die Inhalte werden nicht validiert</p>
<p>IKNR<br />
Relevante TelematikIds = "^5-.*" Die Inhalte werden nicht validiert</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>holder</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"><p>Legt fest, wer Änderungen an den Basisdaten des Eintrags vornehmen darf. Hat keinen Einfluss auf Fachdaten und Zertifikatsdaten.</p></td>
<td style="text-align: left;"><p>jeweilige Resource</p></td>
<td style="text-align: left;"><p>Wird in Meta-Info (Bereich Security) abgelegt</p></td>
<td style="text-align: left;"><p>-</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>maxKOMLEadr</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"><p>Maximale Anzahl von mail Adressen in den KOM-LE-Fachdaten. Falls kein Wert eingetragen wurde, können beliebig viele mail Adressen in den KOM-LE Fachdaten eingetragen werden. Falls ein Wert eingetragen wurde, können maximal so viele mail Adressen in den KOM-LE Fachdaten eingetragen werden.</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Wird aktuelle nicht synchronisiert, da dieses nur für den Kassenbereich relevant ist und in FHIR anderes geregelt werden kann.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>personalEntry</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"><p>Wird vom VZD eingetragen Wert == TRUE, wenn alle Zertifikate den entryType 1 haben (Berufsgruppe), sonst Wert == FALSE</p></td>
<td style="text-align: left;"><p>Das Feld steuert den FHIR-Zieldatentyp (true = PractitionerRole + Practitioner, false = HealthcareService + Organization)</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>dataFromAuthority</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"><p>wird vom VZD eingetragen Wert == TRUE, wenn der Verzeichnisdienst_Eintrag von dem Kartenherausgeber geschrieben wurde, Wert == FALSE sonst</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Wird über neues Berechtigungsmodell behandelet</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Zustand des LDAP HBA Eintrags</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>Wird aus LDAP übernommen, wenn im LDAP VZD gültige Zertifikate vorliegen. Ohne gültige Zertifikate im LDAP VZD wird der Eintrag im FHIR VZD auf inaktiv gesetzt (active=false).</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Zustand des LDAP SMC-B Eintrags</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>Wird aus LDAP übernommen, , wenn im LDAP VZD gültige Zertifikate vorliegen. Ohne gültige Zertifikate im LDAP VZD wird der Eintrag im FHIR VZD auf inaktiv gesetzt (active=false).</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>userCertificate</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: Enc-Zertifikat kann mehrfach vorkommen (0..50) Das Zertifikat wird gelöscht, wenn es ungültig geworden ist. Wenn kein Zertifikat vorliegt, dann kann der Eintrag nicht mittels LDAP-Abfrage gefunden werden. Format: DER, Base64-kodiert</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Da aktuell nur erst einmal der TIM-UserCase umgesetzt wird, werden keine KIM-Zertifikat genutzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Da aktuell nur erst einmal der TIM-UserCase umgesetzt wird, werden keine KIM-Zertifikat genutzt.</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>entryType</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: Eintragstyp Wird vom VZD anhand der im Zertifikat enthaltenen OID (Extension Admission, Attribut ProfessionOID) und der Spalte Eintragstyp in Tab_VZD_Mapping_Eintragstyp_und_ProfessionOID automatisch eingetragen. Siehe auch [gemSpecOID]# Tab_PKI_402 und Tab_PKI_403.</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Wird für EPA perspektivisch genutzt. Aus diesem Grund wird aktuell hier kein Mapping vorgesehen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>Wird für EPA perspektivisch genutzt. Aus diesem Grund wird aktuell hier kein Mapping vorgesehen.</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>telematikID</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Bezeichner: TelematikID Wird vom VZD anhand der im jeweiligen Zertifikat enthaltenen Telematik-ID (Feld registrationNumber der Extension Admission) übernommen. Ist in den Basisdaten und in den Zertifikatsdaten enthalten.</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>identifier.value = telematikID</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>identifier.value = telematikID</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>lanr</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>Lebenslange Arztnummer</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>identifier</p>
<p>type.coding.system=http://terminology.hl7.org/CodeSystem/v2-0203</p>
<p>identifier.system=https://fhir.kbv.de/sid/KBV_NS_Base_ANR</p></td>
<td style="text-align: left;"><p><a href="https://simplifier.net/packages/de.basisprofil.r4/1.5.2/files/2720747">Identifier-Profil für die Abbildung einer lebenslangen Arztnummer</a></p>
<p>Beispiel:</p>
<p>&lt;identifier&gt; &lt;type&gt; &lt;coding&gt; &lt;system value="http://terminology.hl7.org/CodeSystem/v2-0203" /&gt; &lt;code value="LANR" /&gt; &lt;/coding&gt; &lt;/type&gt; &lt;system value="https://fhir.kbv.de/sid/KBV_NS_Base_ANR" /&gt; &lt;value value="012345678" /&gt; &lt;/identifier&gt;</p></td>
</tr>
<tr>
<td rowspan="3" style="text-align: left;"><p>professionOID</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Wird aus dem Zertifikat übernommen, kann in LDAP (certificate, vzd_entry) 0..n mal vorkommen (im vzd_entry Gesamtmenge aller in allen Zertifikaten enthaltenen OIDs). Verhalten beim Löschen des letzten Zertifikats zu einem Basiseintrag: eine oder mehrere professionOIDs werden aus vzd_entry gelöscht.</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>qualification.code</p></td>
<td style="text-align: left;"><p>ValueSet: <a href="https://simplifier.net/vzd-fhir-directory/practitionerqualificationvs">https://simplifier.net/vzd-fhir-directory/practitionerqualificationvs</a></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>type.coding.system = <a href="https://simplifier.net/vzd-fhir-directory/organizationprofessionoid">https://simplifier.net/vzd-fhir-directory/organizationprofessionoid</a> type.coding.code = professionOID type.coding.display = display aus <a href="https://simplifier.net/vzd-fhir-directory/organizationtypevs">https://simplifier.net/vzd-fhir-directory/organizationtypevs</a></p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B Apotheken</p></td>
<td colspan="3" style="text-align: left;"><p>Für Besonderheiten von Apotheken siehe zusätzlich Tabelle "Synchronisierung der Attribute professionOID &amp; specialization für Apotheken"</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>usage</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>description</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>mail</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint</p></td>
<td style="text-align: left;"><p>address</p></td>
<td style="text-align: left;"><p>KIM Informationen werden als Endpoint kodiert, s. <a href="StructureDefinition-EndpointDirectory.html">https://simplifier.net/vzd-fhir-directory/endpointdirectory</a></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>KOM-LE-Version</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint</p></td>
<td style="text-align: left;"><p>connectionType</p></td>
<td style="text-align: left;"><p>KIM Informationen werden als Endpoint kodiert, s. <a href="StructureDefinition-EndpointDirectory.html">https://simplifier.net/vzd-fhir-directory/endpointdirectory</a></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>changeDateTime</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>jeweilige Resource</p></td>
<td style="text-align: left;"><p>Meta</p></td>
<td style="text-align: left;"><p>wird in die FHIR Meta Daten übernommen</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta</p></td>
<td style="text-align: left;"><p>HBA und SMC-B</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>wird ignoriert</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>entryActive / active</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td rowspan="2" style="text-align: left;"><p>Status-Flag wird ab VZD FHIR 1.2.0 synchronisiert.</p>
<p>Das Attribut wurde zur Aktivierung bzw. Deaktivierung eines Basiseintrags für die Identity Provider / Kartenherausgeber eingeführt.</p>
<p>Gültige Einträge können so temporär und langfristig ausgeblendet werden.</p>
<p>Das Attribut wird 1:1 auf das Active-Attribut der FHIR-Ressourcen Practitoner (bei HBA) und Organisation (bei SMCB) gemappt.</p></td>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>active</p></td>
<td rowspan="2" style="text-align: left;"><p>-</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>active</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>providedBy</p></td>
<td style="text-align: left;"><p>HBA</p></td>
<td style="text-align: left;"><p>nicht relevant</p></td>
<td style="text-align: left;"><p>-</p></td>
<td style="text-align: left;"><p>-</p></td>
<td rowspan="2" style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>SMC-B</p></td>
<td style="text-align: left;"><p>Mapping zur Verknüpfung von hierarchischen HealthcareServices.</p>
<p>Weitere Informationen zum Sonderfall der Zusammenführung von Organsiationen über die TelematikID</p></td>
<td style="text-align: left;"><p>HealthcareService</p></td>
<td style="text-align: left;"><p>providedBy</p></td>
</tr>
</tbody>
</table>

<table>
<caption>Synchronisierung der KIM-Daten</caption>
<colgroup>
<col style="width: 20%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 30%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">LDAP-Attribut</th>
<th style="text-align: left;">LDAP Attributwert</th>
<th style="text-align: left;">FHIR Attribut</th>
<th style="text-align: left;">FHIR Attributwert</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>kimData.mail</p></td>
<td style="text-align: left;"><p>KIM Mailadresse</p></td>
<td style="text-align: left;"><p>Endpoint.address</p></td>
<td style="text-align: left;"><p>KIM Mailadresse aus kimData.mail</p></td>
</tr>
<tr>
<td rowspan="3" style="text-align: left;"><p>kimData.version</p></td>
<td rowspan="3" style="text-align: left;"><p>KIM Version</p></td>
<td style="text-align: left;"><p>Endpoint.connectionType</p></td>
<td style="text-align: left;"><p>Abbildung auf <a href="CodeSystem-EndpointDirectoryConnectionType.html">EndpointConnectionTypeVS</a>. Für KIM-Adressen wird <code>kim</code> als Code eingetragen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Endpoint.connectionType Extension <code>kimVersion</code></p></td>
<td style="text-align: left;"><p>Die KIM Version wird aus dem LDAP Attribut kimData.version entnommen und in Endpoint connectionType Extension <code>kimVersion</code> übernommen.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Endpoint.connectionType Extension <code>xxlMailSupported</code></p></td>
<td style="text-align: left;"><p>Die KIM Option „große Mails“ wird aus dem LDAP Attribut kimData.version entnommen (<code>` am Ende des LDAP Attributs) und in connectionType Extension `xxlMailSupported` als `true` übernommen. + Falls kein `</code> am Ende des LDAP Attributs vorhanden ist, wird <code>xxlMailSupported</code> auf <code>false</code> gesetzt.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>ou</p></td>
<td style="text-align: left;"><p>FAD</p></td>
<td style="text-align: left;"><p>Endpoint.extension:endpointFADIdEx</p></td>
<td style="text-align: left;"><p>FAD (ID des KIM Anbieters)</p></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint.status</p></td>
<td style="text-align: left;"><p>active (immer true)</p></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint.meta.tag:Origin</p></td>
<td style="text-align: left;"><p>ldap</p></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint.endpointVisibility</p></td>
<td style="text-align: left;"><p>hide-versicherte „Eintrag für Versicherte verbergen“ (immer false)</p></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Endpoint.name</p></td>
<td style="text-align: left;"><p><code>KIM-Mailadresse</code> (kann im FHIR VZD später geändert werden, wenn die Administration der KIM Daten im FHIR VZD erfolgt)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>userCertificate</p></td>
<td style="text-align: left;"><p>&lt;ENC-Zertifikat&gt;</p></td>
<td style="text-align: left;"><p>Datenbanktabelle <code>CERTIFICATE</code></p></td>
<td style="text-align: left;"><p>Die Zertifikate werden in den VZD FHIR synchronisiert. Hierzu werden diese in einer separaten Datenbank-Tabelle mit TelematikId- und LDAP-UUID-Informationen unabhängig des HAPI-FHIR-Servers gespeichert und sind über die <a href="openapi-fhir-vzd-certificates.html">I_FHIR_VZD_Certificates REST-Schnittstelle</a> abfragbar. (base64 → X509Certificate)</p></td>
</tr>
</tbody>
</table>

<table>
<caption>Synchronisierung der Attribute professionOID &amp; specialization für Apotheken</caption>
<colgroup>
<col style="width: 14%" />
<col style="width: 26%" />
<col style="width: 18%" />
<col style="width: 21%" />
<col style="width: 21%" />
</colgroup>
<thead>
<tr>
<th colspan="2" style="text-align: left;">LDAP VZD</th>
<th colspan="3" style="text-align: left;">FHIR VZD</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>LDAP-Attribut</p></td>
<td style="text-align: left;"><p>LDAP Attributwert</p></td>
<td style="text-align: left;"><p>Organization.type</p></td>
<td style="text-align: left;"><p>HealthcareService.specialty (PharmacyHealthcareSpecialityCS)</p></td>
<td style="text-align: left;"><p>HealthcareService.type (PharmacyTypeCS)</p></td>
</tr>
<tr>
<td rowspan="4" style="text-align: left;"><p>professionOID</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.276.0.76.4.54 Öffentliche Apotheke</p></td>
<td style="text-align: left;"><p>1.2.276.0.76.4.54 Öffentliche Apotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.276.0.76.4.55 Krankenhausapotheke</p></td>
<td style="text-align: left;"><p>1.2.276.0.76.4.55 Krankenhausapotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.276.0.76.4.56 Bundeswehrapotheke</p></td>
<td style="text-align: left;"><p>1.2.276.0.76.4.56 Bundeswehrapotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>bundeswehrapotheke<br />
Bundeswehrapotheke</p></td>
</tr>
<tr>
<td rowspan="5" style="text-align: left;"><p>specialization<br />
(PharmacyTypeCS)</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><p>10 Offizin-Apotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>10 Handverkauf</p></td>
<td style="text-align: left;"><p>offizin-apotheke<br />
Offizin-Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>20 Krankenhausversorgende Apotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>krankenhausversorgende-apotheke<br />
Krankenhausversorgende Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>30 Heimversorgende Apotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>heimversorgende-apotheke<br />
Heimversorgende Apotheke</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>40 Versandapotheke</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>40 Versand</p></td>
<td style="text-align: left;"><p>versandapotheke<br />
Versandapotheke</p></td>
</tr>
</tbody>
</table>
