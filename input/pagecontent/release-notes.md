### Umstellung auf den IG Publisher

Die Dokumentation des Verzeichnisdienstes wurde von AsciiDoc-Dokumenten in diesen mit dem HL7 IG Publisher erstellten Implementation Guide überführt. Inhaltlich wurden die Dokumente dabei nicht geändert. Im Einzelnen:

- Die Implementierungsleitfäden, HOWTOs und ergänzenden Dokumente aus dem Ordner `docs` des Repositorys [gematik/api-vzd](https://github.com/gematik/api-vzd), die Best Practices für die Suche und die Suchbeispiele sind jetzt Seiten dieses Implementation Guide.
- Die OpenAPI-Definitionen der Schnittstellen werden auf der Seite [Schnittstellen (OpenAPI)](openapi.html) dargestellt.
- Die PlantUML-Diagramme werden beim Erstellen des Implementation Guide gerendert.
- Verweise auf FHIR-Artefakte zeigen auf die Artefaktseiten dieses Implementation Guide statt auf Simplifier.
- Die Versionsangaben und Dokumenthistorien der bisherigen Einzeldokumente stehen unten auf dieser Seite. Künftige Änderungen werden in diesen Release Notes beschrieben.
- Das FHIR-Paket `de.gematik.fhir.directory` bleibt in Version 1.3.0 unverändert.

### FHIR-Paket de.gematik.fhir.directory

#### 2026-09-07 - Version 1.3.0
- `feat`: added `EndpointCertificateEx` extension on `Endpoint` carrying the X.509 certificate (DER, Base64-encoded) plus serial number, issuer DN, public key algorithm, validity period and active flag
- `feat`: added `EndpointCertificateEx` as a named extension slice `certificate` with cardinality `0..* MS` to `EndpointDirectory`
- `feat`: added CodeSystem `CertificatePublicKeyAlgorithmCS` (`#RSA`, `#EC`) and ValueSet `CertificatePublicKeyAlgorithmVS` for `EndpointCertificateEx.publicKeyAlgorithm`
- `feat`: added CodeSystem `PatientenbezogeneGesundheitsversorgung_OID_URL` (`urn:oid:1.3.6.1.4.1.19376.3.276.1.5.2`) with the codes `#APD`, `#APO`, `#BER`, `#PRA`, `#BAA`, `#BHR`, `#HEB`, `#HOS`, `#KHS`, `#MVZ`, `#HAN`, `#REH`, `#HEI`, `#PFL`, `#RTN`, `#SEL`, `#TMZ`
- `feat`: added CodeSystem `NichtPatientenbezogeneGesundheitsversorgung_OID_URL` (`urn:oid:1.3.6.1.4.1.19376.3.276.1.5.3`) with the codes `#BIL`, `#FOR`, `#GEN`, `#MDK`, `#PAT`, `#SPE`, `#VER`
- `feat`: added both CodeSystems to `HealthcareServiceTypeVS`, extending the value list for `HealthcareService.type` by the IHE-D healthcareFacilityTypeCodes
- `change`: updated dependency `de.gematik.terminology` to `1.0.9` and `de.gematik.ti` to `1.3.1`; no impact on VZD behavior, this change serves dependency alignment as `de.gematik.ti` already declares `de.gematik.terminology 1.0.9`

##### data migration
- not needed, the new extension is optional and all existing data is still valid
- the extension of `HealthcareServiceTypeVS` is additive, all existing `HealthcareService.type` codes remain valid

#### 2026-05-06 Version 1.2.0
- `feat`: added `sonderoeffnung` concept to `OpeningTimeQualifierCS` which is used to qualify extra opening times in the `SpecialOpeningTimesEX`Extension.

##### data migration
- not needed, all existing data is still valid

#### 2026-04-01 Version 1.1.1
- `feat`: added `EndpointFADIdEx` as a named extension slice `endpointFADId` with cardinality `0..* MS` to `EndpointDirectory`; was previously only included in examples
- `feat`: added Invariant `KimConnectionTypeRequiresVersionInv` to enforce `ConnectionTypeKimVersionEx` when `Endpoint.connectionType = #kim` from `EndpointDirectoryConnectionType`
- `feat`: applied `KimConnectionTypeRequiresVersionInv` on `EndpointDirectory.connectionType`
- `feat`: populated `EndpointDirectoryKIMappTags` with 34 appTag codes and changed CodeSystem content mode from `#not-present` to `#complete`
- `change`: updated dependency `de.gematik.ti` to `1.3.0`; no impact on VZD behavior, this change serves dependency alignment

#### 2026-02-26 Version 1.1.0
- `feat`: added `ConnectionTypeKimVersionEx` extension on `Endpoint.connectionType` to capture the KIM version (`KimVersionVS`) and xxl-mail support (`boolean`)
- `feat`: added `EndpointFADIdEx` extension on `Endpoint` to capture the Fachdienst-ID (FAD) of a KIM endpoint
- `feat`: added `EndpointFADIdEx` to `alias.fsh` as `$IdentifierFAD = https://gematik.de/fhir/sid/fachdienst-id`
- `feat`: added `ConnectionTypeKimVersionEx` as a named extension slice on `EndpointDirectory.connectionType`
- `feat`: added Invariant `KimConnectionTypeInv` enforcing that if `ConnectionTypeKimVersionEx` is used on `connectionType`, then `connectionType` must be `#kim` from `EndpointDirectoryConnectionType`
- `change`: `breaking` replaced version-specific KIM codes `#kim-1.0`, `#kim-1.5`, `#kim-2.0` in `EndpointDirectoryConnectionType` with a single generic `#kim "KIM Endpoint"` code; the KIM version is now expressed via `ConnectionTypeKimVersionEx`. This feature was not used yet for KIM, so no migration of existing data is needed.
- `change`: `breaking` reduced cardinality of `ownerTelematikId` on `HealthcareServiceDirectory` and `PractitionerRoleDirectory` from `0..*` to `0..1`
- `feat`: added `OwnerTelematikIdEx` (`ownerTelematikId 0..1 MS`) to `LocationDirectory`
- `change`: reorganized `alias.fsh` with section comments; removed unused identifier aliases (`$NamingSystemTelematikID`, `$IdentifierBSNR`, `$NamingSystemBSNR`, `$IdentifierKZVA`, `$NamingSystemKZVA`, `$IdentifierIKNR`, `$NamingSystemIKNR`, `$IdentifierLANR`, `$NamingSystemLANR`)
- `feat`: added `KimVersionCS` CodeSystem with codes `#1.0`, `#1.5`, `#2.0`
- `feat`: added `KimVersionVS` ValueSet including all codes from `KimVersionCS`
- `feat`: added `EndpointDirectoryKIMappTags` CodeSystem as placeholder for future KIM appTag codes (`#not-present`)
- `feat`: added `EndpointDirectoryKIMappTags` to `EndpointPayloadTypeVS`
- `feat`: added `KIMEndpointExample` example instance for a KIM 2.0 endpoint with `ConnectionTypeKimVersionEx` and `EndpointFADIdEx`
- `feat`: added `active MS` to `PractitionerDirectory`
- `fix`: set `PractitionerDirectory.identifier[TelematikID]` to min cardinality `1..`
- `fix`: removed `active 0..0` restriction from `PractitionerDirectoryStrict`
- `change`: set `LocationDirectory.address` to `1.. MS` (was `MS` only)

##### data migration
- `EndpointDirectoryConnectionType`: replace instances using `#kim-1.0`, `#kim-1.5` or `#kim-2.0` with `#kim`; set the KIM version via the new `ConnectionTypeKimVersionEx` extension on `Endpoint.connectionType` using codes from `KimVersionCS` (`kim-1.0`, `kim-1.5`, `kim-2.0`). As this feature was not used yet for KIM, no migration of existing data is needed.
- `HealthcareServiceDirectory` and `PractitionerRoleDirectory`: if multiple `ownerTelematikId` extensions are present, reduce to at most one

#### 2026-01-22 Version 1.0.1
- `fix`: OrganizationNCPeHCountrySP contained an incorrect Extension URL; the URL changed when the extension was moved to the `de.gematik.ti` package.
- The change of the OrganizationNCPeHCountrySP url was missing in the 1.0.0 changelog, it is included now.

#### 2025-09-10 Version 1.0.0
- `feat`: Added dependencies on `de.gematik.terminology` and `de.gematik.ti` to ensure alignment with other gematik IGs.  
  *Note*: This change does not affect the profiles themselves; it is purely a structural adjustment.
- **Update 22.01.2026**: `change` the url of OrganizationNCPeHCountrySP was changed as the extension was moved to the `de.gematik.ti` package.

##### data migration
- update instances of OrganizationDirectory: Organization.extension:ncpehCountryEx. The extension url was: `https://gematik.de/fhir/directory/StructureDefinition/NCPeHCountry` - new url is now: `https://gematik.de/fhir/ti/StructureDefinition/ncpeh-country-extension`

#### 2025-08-25 Version 0.11.26 (feat for 0.11.25 only)
- `feat`: relaxed binding of qualification.code on PractitionerDirectory to extensible, allowing the validation of any code as the current existing data instances are not compliant to the strict binding. This is a temporary solution until the data instances are migrated to the new codes and won't be changed in the current and more recent releases.

#### 2025-07-17 Version 0.16.0
- `feat`: Added fdv-relevant tag to Organisation resources and introduced the ResourceTag CodeSystem for all non-origin meta.tag values.
- `change`: updated de.basisprofil.r4 dependency to 1.5.4 which is fully compatible for the VZD

#### 2025-07-17 Version 0.15.0
- `change`: the new specialty codes from PharmacyHealthcareSpecialtyCS are now containg the definitons as part of the display value. e.g.: "Bluthochdruck" "Standardisierte Risikoerfassung bei Bluthochdruck" -> "Bluthochdruck: Standardisierte Risikoerfassung bei Bluthochdruck"
- `change`: the VS http://ihe-d.de/ValueSets/IHEXDShealthcareFacilityTypeCodePatientRelatedHealthcare was removed from the HealthcareServiceCategoryCodes as they are not used or needed for the VZD.

##### data migration
- update display values in HealthcareService instances for PharmacyHealthcareSpecialtyCS codes: 60, 70, 80, 90, 100
  
#### 2025-05-22 Version 0.14.0
- `change`: removed `erx-token-receiver`from VZDHealthCareServiceCharacteristicsCS. This code was not used in the VZD and was removed.
- `feat`: added new specialty codes to PharmacyHealthcareSpecialtyCS:
  - #60 "Bluthochdruck" "Standardisierte Risikoerfassung bei Bluthochdruck"
  - #70 "Inhalativa" "Üben der Inhalationstechnik"
  - #80 "Polymedikation" "Erweiterte Medikationsberatung bei Polymedikation"
  - #90 "Orale Krebstherapie" "Betreuung bei Einnahme von Krebsmedikamenten"
  - #100 "Organtransplantation" "Beratung nach Organtransplantation" PharmacyHealthcareSpecialtyCS

#### 2025-05-06 Version 0.13.1
- `change`: applied the CodingSytemCodeInv directly to .type slices instead of .type to avoid Snapshotting issues in some environments.

#### 2025-04-17 Version 0.13.0
- `change`: removed KBV_CS_SFHIR_BAR2_WBO_OID_URL (urn:oid:1.2.276.0.76.5.114) as these were replaced by IHE codes several years ago. 
- `change`: removed KBV_CS_SFHIR_BAR2_WBO_OID_URL (urn:oid:1.2.276.0.76.5.114) from PractitionerQualificationVS
- `fix`: set VS binding on correct element for Endpoint.connectionType. Was on code, but should be on connectionType(Coding)
- `fix`: changed OwnerTelematikIdSP base from Ressource to explicit resource types, enables the usage in hapi-fhir-server
- `feat`: added holderId Extension to PractitionerRoleDirectory and HealthcareServiceDirectory to represent the holderId.
- `feat`: added OwnerTelematikIdEx Extension
- `feat`: added OwnerTelematikIdEx to HealthcareServiceDirectory, PractitionerRoleDirectory and HealthcareServiceDirectory with 0..* cardinality
- `feat`: added SearchParameter HolderIdSP to enable search for holderIds
- `feat`: added SearchParameter OwnerTelematikIdSP to enable search for owners TelematikId
- `feat`: split VZD-Service-Opening-TimeInv in two Invariants to report better validation errors to implementers
- `change`: moved .telecom from Practitioner to PractitionerRole
- `change`: removed communication and appointmentRequired from examples, as these are currently not used
- `change`: remove deprecated codes from VZDHealthCareServiceCharacteristicsCS
- `change`: update PractitionerDirectory to change cardinality of 'given' field from 1..* to 0..* 

##### data migration
- copy .telecom from Practitioner to PractitionerRole(s), remove .telecom on Practitioner

#### 2025-02-27 Version 0.12.0
- `feat`: using SemVer for release versions
- `change`: new concepts added to: OrganizationProfessionOID
- `change`: new concepts added to: PractitionerProfessionOID
- `change`: display values of some PractitionerProfessionOID concepts were changed

##### data migration
- new Concepts OrganizationProfessionOID:
  - 1.2.276.0.76.4.311 "Betriebsstätte Hilfsmittelerbringer (Hinweis: Betriebsstätten der Hilfsmittelerbringer, welche nicht den Gesundheitshandwerken zugeordnet sind)"
  - 1.2.276.0.76.4.314 "Betriebsstätte Frisör"
  - 1.2.276.0.76.4.317 "Betriebsstätte Soziotherapie" 
- new Concepts PractitionerProfessionOID:
  - 1.2.276.0.76.4.312 "Hilfsmittelerbringer/-in (Hinweis: Berufsgruppen der Hilfsmittelerbringer/-innen, die nicht den Gesundheitshandwerken zugeordnet sind)"
  - 1.2.276.0.76.4.313 "Frisör/-in"
  - 1.2.276.0.76.4.316 "Leistungserbringer/-in Soziotherapie"
  - 1.2.276.0.76.4.318 "Leistungserbringer/in Stimm-, Sprech-, Sprach- und Schluck-Therapie"
  - 1.2.276.0.76.4.315 "Masseur/-in und medizinische/-r Bademeister/-in"
  - 1.2.276.0.76.4.319 "Diätassistent/-in"
- changed display values in PractitionerProfessionOID:
  - 1.2.276.0.76.4.237 "Augenoptiker/-in"
  - 1.2.276.0.76.4.277 "Leistungserbringer/-in Ernährungstherapie"
  - 1.2.276.0.76.4.308 "Augenoptiker/-in und Hörakustiker/-in"

#### 2025-02-06 Version 0.11.25
- `fix`: CodeSystem: AerztlicheBerufsvarianten contained codes with a wrong prefix of `#`, these prefixes were removed.
- `feat`: added ResultsFilteredEx Extension to represent how many results where filtered together with the reason of the filtering.

##### data migration
- remove `#`from code instances of the CodeSystem: `urn:oid:1.2.276.0.76.5.493` used on `Practitoner.qualification`

#### 2025-01-10  Version 0.11.24
- `fix`: relaxed cardinality of OrganizationDirectory.identifier[IKNR] from 0..1 -> 0..* allowing multiple IKNR for an Organization
- removed: PractitionerDirectory.identifier[ZANR]  as it is not required.
- `fix`: `breaking` Updated Contents of external IHE & KBV CodeSystems
- `fix`: `breaking` OrganizationVisibilityCS: renamed #hide-erezeptApp "Eintrag nicht in eRezeptApp darstellen" to #hide-versicherte "Eintrag für Versicherte verbergen"
- `fix`: changed status to active for CodeSystems:
  - AerztlicheBerufsvarianten
  - AerztlicheFachrichtungen_OID_URL
  - FacharzttitelDerAerztekammern_OID_URL
  - KBV_CS_SFHIR_BAR2_WBO_OID_URL
  - NichtAerztlicheFachrichtungen_OID_URL
  - QualifikationenNichtAerztlicherAutoren_OID_URL
  - QualifikatorenZahnaerztlicherAutoren_OID_URL
  - ZahnaerztlicheFachrichtungen_OID_URL
- `fix`: changed status to active for Valusets:
  - HealthcareServiceCategoryCodes
  - NCPeHHealthcareServiceSpecialityVS
- `fix`: changed status to active for Profiles:
  - CodingWithCodeAndSystem
  - EndpointDirectoryStrict
  - HealthcareServiceDirectoryStrict
  - LocationDirectoryStrict
  - OrganizationDirectoryStrict
  - PractitionerDirectoryStrict
  - PractitionerRoleDirectoryStrict
- `fix`: changed status to active for SearchParameter:
  - PractitionerRole-endpoint

##### data migration
- CodeSystem: OrganizationVisibilityCS (https://gematik.de/fhir/directory/CodeSystem/OrganizationVisibilityCS)
  - #hide-erezeptApp "Eintrag nicht in eRezeptApp darstellen" was changed to #hide-versicherte "Eintrag für Versicherte verbergen"
- CodeSystem: KBV_CS_SFHIR_BAR2_WBO Fachgruppen (urn:oid:1.2.276.0.76.5.114)
  - removed: 
    - 091 "SP Kinderkardiologie"
    - 196 "SP Kinderradiologie"
    - 304 "FA Kinderchirurgie"
    - 518 "FA Sprach-, Stimm- und kindliche Hörstörungen"
    - 530 "SP Kinder-Hämatologie und -Onkologie"
    - 542 "FA Plastische und Ästhetische Chirurgie"
    - 544 "FA Allgemeinchirurgie"
  - new:
    - 144 "Psychotherapeutisch tätige Ärztin/Psychotherapeutisch tätiger Arzt (Zusatzbezeichnung)"
    - 305 "Medizinische Genetik"
    - 306 "Medizinische Informatik"
    - 307 "Pathologische Physiologie"
    - 317 "Physiologische Chemie"
    - 350 "Biomathematik"
    - 351 "Biophysik"
    - 352 "Geschichte der Medizin"
    - 353 "Industrietoxikologie"
    - 354 "Klinische Strahlenphysik"
    - 355 "Medizinische Wissenschaftsinformation"
    - 356 "Medizinische Physik und Biophysik"
    - 358 "Fachbiologie der Medizin"
    - 371 "Fachwissenschaftlerin/Fachwissenschaftler Chemie und Labordiagnostik"
    - 372 "Fachwissenschaftlerin/Fachwissenschaftler Genetik"
    - 373 "Fachwissenschaftlerin/Fachwissenschaftler Immunologie"
    - 374 "Fachwissenschaftlerin/Fachwissenschaftler Zytologie/Histologie"
    - 470 "Psychologische Psychotherapeutin/Psychologischer Psychotherapeut"
    - 471 "Kinder- und Jugendlichenpsychotherapeutin/Kinder- und Jugendlichenpsychotherapeut"
    - 474 "Fachpsychotherapeutin/Fachpsychotherapeut für Erwachsene"
    - 475 "Fachpsychotherapeutin/Fachpsychotherapeut für Kinder und Jugendliche"
    - 476 "Fachpsychotherapeutin/Fachpsychotherapeut für Neuropsychologische Psychotherapie"
    - 573 "FÄ/FA Kinder -und Jugendchirurgie"
    - 574 "FÄ/FA Plastische, Rekonstruktive und Ästhetische Chirurgie"
    - 575 "FÄ/FA Phoniatrie und Pädaudiologie ((M-)WBO 2018)"
    - 576 "SP Kinder- und Jugend-Hämatologie und -Onkologie"
    - 577 "SP Kinder- und Jugend-Kardiologie"
    - 578 "SP Kinder- und Jugendradiologie"
    - 579 "FÄ/FA Innere Medizin und Infektiologie ((M-)WBO 2018)"
  - changed display values (listing the new display values):
    - 010 "FÄ/FA Allgemeinmedizin (alte (M-)WBO, kammerindividuell, EU-Ärzte)"
    - 020 "FÄ/FA Anästhesiologie"
    - 030 "FÄ/FA Augenheilkunde"
    - 050 "FÄ/FA Frauenheilkunde und Geburtshilfe"
    - 060 "FÄ/FA Hals-, Nasen-, Ohrenheilkunde"
    - 070 "FÄ/FA Haut- und Geschlechtskrankheiten"
    - 080 "FÄ/FA Innere Medizin" 
    - 102 "FÄ/FA Kinder- und Jugendpsychiatrie und -psychotherapie"
    - 110 "FÄ/FA Laboratoriumsmedizin"
    - 130 "FÄ/FA Mund-Kiefer-Gesichtschirurgie"
    - 142 "FÄ/FA Neurologie"
    - 200 "FÄ/FA Urologie"
    - 210 "FÄ/FA Arbeitsmedizin"
    - 220 "FÄ/FA Nuklearmedizin"
    - 230 "FÄ/FA Öffentliches Gesundheitswesen"
    - 240 "FÄ/FA Rechtsmedizin"
    - 250 "FÄ/FA Hygiene und Umweltmedizin"
    - 271 "FÄ/FA Neuropathologie"
    - 281 "FÄ/FA Klinische Pharmakologie"
    - 291 "FÄ/FA Strahlentherapie"
    - 301 "FÄ/FA Anatomie"
    - 302 "FÄ/FA Biochemie"
    - 303 "FÄ/FA Transfusionsmedizin"
    - 308 "FÄ/FA Physiologie"
    - 313 "FÄ/FA Herzchirurgie"
    - 314 "FÄ/FA Humangenetik"
    - 330 "FÄ/FA Physikalische und Rehabilitative Medizin"
    - 341 "FÄ/FA Kinder- und Jugendmedizin"
    - 359 "Fachzahnärztin/Fachzahnarzt für Mikrobiologie"
    - 360 "Fachzahnärztin/Fachzahnarzt für Kieferchirurgie (§ 6 Abs. 1 BMV-Ä)"
    - 361 "Fachzahnärztin/Fachzahnarzt für theoretisch-experimentelle Medizin (§ 6 Abs. 2 BMV-Ä)"
    - 511 "FÄ/FA Gefäßchirurgie"
    - 512 "FÄ/FA Orthopädie und Unfallchirurgie"
    - 513 "FÄ/FA Thoraxchirurgie"
    - 514 "FÄ/FA Visceralchirurgie/FÄ/FA Viszeralchirurgie"
    - 521 "FÄ/FA Innere Medizin und (SP) Angiologie"
    - 522 "FÄ/FA Innere Medizin und (SP) Endokrinologie und Diabetologie"
    - 523 "FÄ/FA Innere Medizin und (SP) Gastroenterologie"
    - 524 "FÄ/FA Innere Medizin und (SP) Hämatologie und Onkologie"
    - 525 "FÄ/FA Innere Medizin und (SP) Kardiologie"
    - 526 "FÄ/FA Innere Medizin und (SP) Nephrologie"
    - 527 "FÄ/FA Innere Medizin und (SP) Pneumologie"
    - 528 "FÄ/FA Innere Medizin und (SP) Rheumatologie"
    - 532 "FÄ/FA Mikrobiologie, Virologie und Infektionsepidemiologie"
    - 534 "FÄ/FA Psychosomatische Medizin und Psychotherapie"
    - 535 "FÄ/FA Radiologie (neue (M-)WBO)"
- CodeSystem: QualifikationenNichtAerztlicherAutoren_OID_URL (urn:oid:1.3.6.1.4.1.19376.3.276.1.5.11)
  - removed:
    - 5 "Tiermedizinischer Fachangestellter"
    - 93 "Medizinische Datenerhebung"
    - 142 "Veterinärmedizinischer-technischer Assistent"
    - 158 "Medien, Kultur, Gestaltung, Kunst (außer Pädagogen)"
    - 159 "Schutz und Sicherheit"
    - 162 "Verfahrens- und Produktentwicklung, technisches Zeichnen, Konstruktion"
    - 163 "Sprachen"
    - 164 "Produktion, Produktionsplanung, Produktionssteuerung, Instandhaltung"
    - 166 "Reinigung"
    - 167 "Bau, Architektur, Rohstoffe"
    - 168 "Verwaltungsberufe (außer medizinische), kaufmännische Berufe, Verkehr"
    - 170 "Elektro, Energie, Ver- und Entsorgung"
    - 171 "Gastgewerbe und Tourismus, Veranstaltungsmanagement und Hauswirtschaft"
    - 172 "IT"
  - new:
    - 175 "Fachgesundheits- und krankenpfleger für Intensivpflege und Anästhesie"
    - 176 "Fachgesundheits- und krankenpfleger im Operations-/Endoskopiedienst"
    - 177 "Fachgesundheits- und krankenpfleger für Hygiene"
    - 178 "Fachgesundheits- und krankenpfleger für Palliativ- und Hospizpflege"
    - 186 "Pflegefachmann/Pflegefachfrau"
    - 187 "Fachgesundheits- und krankenpfleger für Onkologie"
    - 188 "Fachgesundheits- und krankenpfleger für Psychiatrie"
  - changed display values (listing the new display values):
    - 24 "Assistenten für Gesundheitstourismus,  -prophylaxe"
    - 76 "Kinder- und Jugendlichenpsychotherapeut"
    - 184 "Fachpsychotherapeut für Kinder und Jugendliche"
    - 185 "Fachpsychotherapeut für Erwachsene" 
- CodeSystem QualifikatorenZahnaerztlicherAutoren_OID_URL (urn:oid:1.2.276.0.76.5.492):
  - changed display values (listing the new display values):
    -1 "Zahnarzt"

#### 2025-01-10  Version 0.11.23
- `feat`: added Invariant `CodingSytemCodeInv` throwing a warning if a Coding element is missing system or code. Added to:
  - EndpointDirectory.meta.tag
  - EndpointDirectory.connectionType
  - EndpointDirectory.payloadType.coding
  - OrganizationVisibility.valueCoding
  - EndpointVisibility.valueCoding
  - SpecialOpeningTimesEX.extension[qualifier].valueCoding
  - NCPeHCountryEx.valueCoding
  - HealthcareServiceDirectory.meta.tag
  - HealthcareServiceDirectory.category.coding
  - HealthcareServiceDirectory.type.coding
  - HealthcareServiceDirectory.specialty.coding
  - HealthcareServiceDirectory.communication.coding
  - HealthcareServiceDirectory.characteristic.coding
  - LocationDirectory.meta.tag
  - OrganizationDirectory.meta.tag
  - OrganizationDirectory.type.coding
  - PractitionerDirectory.meta.tag
  - PractitionerDirectory.qualification.code.coding
  - PractitionerDirectory.communication.coding
  - PractitionerRoleDirectory.meta.tag
- `feat`: added a data type profile `CodingWithCodeAndSystem` setting .code and .system to a min cardinality of 1. Applied in the derived strict profiles at the same elements as the `CodingSytemCodeInv` invariant.
- `fix`: added SearchParameters with Uplifted-Refchains extension for hapi fhir servers (was not included in 0.11.22 due to a technical issue)
- `fix`: added strict profiles: These profiles are derived from the VZD-profiles, are restricted non-MS elements to 0..0, add closed slicing. Purpose technical validation for VZD implementations (was not included in 0.11.22 due to a technical issue)
- `fix`: Extensions: OrganizationVisibility & EndpointVisibility had a required binding on Extension.value[x] which implies a min cardinality of 1. valueCoding is now set to 1.. explicitly.
- `feat`: upgraded dependency de.basisprofil.r4 to version 1.5.1. This has no direct impact on the vzd.

##### data migration
- none

#### 2024-12-20  Version 0.11.22

- `feat`: added SearchParameter for NCPeHCountryEx: OrganizationNCPeHCountrySP
- `feat`: added SearchParameter for Organization.alias: OrganizationAliasSP
- `feat`: added strict profiles: These profiles are derived from the VZD-profiles, are restricted non-MS elements to 0..0, add closed slicing. Purpose technical validation for VZD implementations
- `feat`: added SearchParameters with Uplifted-Refchains extension for hapi fhir servers

##### data migration
- none

#### 2024-12-03 - Version 0.11.21
- `feat`: restricted all extensible bindings to required:
  - EndpointDirectory.code
  - EndpointDirectory.payloadType
  - HealthcareServiceDirectory.type
  - HealthcareServiceDirectory.characteristic
  - LocationDirectory.state
  - PractitionerDirectory.qualification.code
- `feat`: removed ServiceType from Fhir core from HealthcareServiceSpecialtyVS
  - affects: HealthcareServiceDirectory.speciality
- `feat`: added NCPeHCountryEx to OrganizationDirectory to represent the NCPeH country in a coded form
- `feat`: added CodeSystems for HealthcareServiceTypeVS which weren't included before
- `feat`: added * OrganizationProfessionOID#1.2.276.0.76.4.292 "NCPeH Fachdienst" to HealthcareServiceCategoryCodes ValueSet

##### data migration
- check instances if they are using concepts outside of the bound ValueSets:
  - EndpointDirectory.code (NAME!!!)
  - EndpointDirectory.payloadType
  - HealthcareServiceDirectory.type
  - HealthcareServiceDirectory.characteristic
  - LocationDirectory.state
  - PractitionerDirectory.qualification.code
- check instances if they are using concepts from ServiceType on HealthcareServiceDirectory.speciality

#### 2024-11-15 - Version 0.11.20
- `fix`: SystemsEngineering:tim.gematik.de Example address is now a matrix uri

#### 2024-10-29 - Version 0.11.19
- `fix`: EndpointAddressSP search typ switched from uri -> string due to a hapi issue not beeing able to chain with uri SP

#### 2024-10-15 - Version 0.11.18
- `feat`: restrict HealthcareServiceDirectory.availableTime.daysOfWeek to ..1 to enforce a an availableTime per weekday
- `feat`: set HealthcareServiceDirectory.availableTime.allDay to ..0 to simplify implementations, all day can be entered as 0:00 - 23:59
- `feat`: added Invariant: VZD-Service-Opening-Time which only allows the specialOpeningTimes extension on availableTime if the other fields are empty

#### 2024-10-11 - Version 0.11.17
- `feat`: added SearchParameter: OrganizationTypeDisplaySP, EndpointAddressSP, OrganizationVisibilitySP, PractitionerQualificationSP, EndpointVisibilitySP, HealthcareServiceCoverageAreaPostalCodeSP
- `feat`: added serviceCoveragePostalCode Extension on HealthcareServiceDirectory.coverageArea
- `feat`: added #eRP-availability "Apotheke Verfügbarkeitsanfrage" to EndpointDirectoryConnectionType

#### 2024-09-24 - Version 0.11.16
- `fix`: added missing PhysicalFeaturesHealthCareServiceCS

#### 2024-09-20 - Version 0.11.15
- `fix`: version 0.11.14 didn't include dependencies

#### 2024-09-20 - Version 0.11.14
- `fix`: slicing discriminator type meta.tag. Was 'value', now: 'pattern'

#### 2024-07-26 - Version 0.11.13
- `feat`: added Synchronized from ApoVZD as concept to `https://gematik.de/fhir/directory/CodeSystem/Origin`

#### 2024-07-26 - Version 0.11.12
- `fix`: version 0.11.11 didn't include dependencies

#### 2024-07-26 - Version 0.11.11
- `feat`: added PharmacyTypeLDAPCS which represents the pharmacy type codes in the ldap-VZD
- `fix`: changed display of PharmacyHealthcareSpecialtyCS#50 from `Zytostatikaherstellung` to `Sterilherstellung`

#### 2024-07-22 - Version 0.11.10
- `feat`: added DataAbsentReason#not-applicable "Not Applicable" to the VS-Binding of EndpointDirectory.payloadType

#### 2024-07-19 - Version 0.11.9
- `fix`: EndpointDirectory.managingOrganization: removed MS
- `feat`: HealthcareServiceDirectoryDirectory.characteristic is now sliced into technical & physicalFeatures characteristics
- `feat`: HealthcareServiceDirectory.characteristic physicalFeatures characteristics added
- `feat`: HealthcareServiceDirectory.characteristic[technical] supports "Apotheken-Anfrage"
- `feat`: HealthcareServiceDirectory.location cardinality set to ..1
- `feat`: EndpointDirectoryConnectionType removed generic concept `erp-supported` and added the specific concepts `eRP-onPremise`, `eRP-delivery` , `eRP-shipment`
- `feat`: added HealthcareServiceSpecialtyCS used on HealthcareServiceDirectory.specialty
- `feat`: added SpecialOpeningTimesEX Extension to capture special opening periods (e.g. "Notdienst") used on `HealthcareServiceDirectory.availableTime`
- `feat`: added PhysicalFeaturesAdditionalNoteEX to capture additional free text info of `HealthcareServiceDirectory.characteristic` (e.g. description where the parking space is located)
- `fix`: removed MS from LocationDirectory.hoursOfOperation & availabilityExceptions , opening hours are captured in the HealthcareServiceDirectory
- `fix`: removed `apo-ident` from PharmacyHealthcareSpecialtyCS
- `feat`: added VZDHealthCareServiceCharacteristicsCS used on `HealthcareServiceDirectory.characteristic[technicalCharacteristic]`
- `feat`: added PhysicalFeaturesHealthCareServiceVS
- `fix`: removed irrelevant information from examples
- `feat`: added a complete pharmacy example

#### 2024-05-30 - Version 0.11.8
- `feat`: dependency basisprofile updated to 1.5.0 (no changes introduced by this update)

#### 2024-05-30 - Version 0.11.7
- `feat`: dependency basisprofile updated to 1.5.0-ballot2 
- `feat`: added support for Apotheken Ident Verfahren
  - added concept "Apotheken Ident Verfahren" to EndpointDirectoryConnectionType CodeSystem
  - added concept "Apotheken Ident Verfahren" to PharmacyHealthcareSpecialtyCS
- `feat`: added Extension https://gematik.de/fhir/directory/StructureDefinition/ServiceCoverageArea for capturing the ServiceArea of a pharmacy in meter 

#### 2024-05-07 - Version 0.11.6

- `fix`: HealthcareServiceDirectory.identifier Kardinalität optional -> 0..1

#### 2024-04-30 - Version 0.11.5

- `fix`: HealthcareServiceDirectory.identifier[TelematikId] optional -> 0..1

#### 2024-04-22 - Version 0.11.3

- `feat`: added "Heimversorgende Apotheke", "Versandapotheke" & "Sterilherstellung" to PharmacyTypeCS
- `feat`: added TelematikId identifier slice to HealthcareServiceDirectory
- `fix`: renamed PharmacyHealthcareSpecialityCS and HealthcareServiceSpecialityVS to PharmacyHealthcareSpecialtyCS and HealthcareServiceSpecialtyVS

#### 2024-03-16 - Version 0.11.2 & 0.11.1

- `fix`: dependency basisprofile auf stable version: 1.4.0 (war 1.5.0-ballot)
- `fix`: id MS auf allen Profilen

##### PractitionerRoleDirectory
- `feat`: healthcareService & Organization MS

##### Extensions
- fix EndpointVisibility.context war falsch gesetzt, jetzt korrekt (Organization -> Enpoint)

#### 2024-03-16 - Version 0.11.0

##### EndpointDirectory
- EndpointVisibility Extension hinzugefügt

##### Extensions
- OrganizationVisibility hinzugefügt
- EndpointVisibility hinzugefügt

##### LocationDirectory
- partOf `MS`
- managingOrganization `MS`

##### HealthcareServiceDirectory
- category `MS` & binding an: IHEXDShealthcareFacilityTypeCodePatientRelatedHealthcare
- type `MS` binding auf HealthcareServiceTypeVS (HealthcareServiceTypeVS enthält jetzt die Codes zuvor in HealthcareServiceSpecialtyVS enthalten waren)
- speciality binding auf neues VS: HealthcareServiceSpecialityVS
- characteristics `MS` & binding an: HealthCareServiceCharacteristicVS

##### OrganizationDirectory
- OrganizationVisibility Extension hinzugefügt
- type OrganizationTypeVS aufgeteilt in zwei ValueSets & Slices: type[providerType] & type[profession], dient nur der besseren Sichtbarkeit, keine Auswirkungen auf Dateninstanzen
- address `MS`
- partOf `MS`

##### PractitionerDirectory
- identifier[TelematikID] maximal Kardinalität auf `1` reduziert 

##### Terminology
###### ValueSets
- HealthcareServiceSpecialtyVS entfernt, Konzepte jetzt in: HealthcareServiceTypeVS enthalten
- OrganizationTypeVS enthält nicht mehr: OrganizationProfessionOID (wurde in VS OrganizationProfessionOIDTypeVS ausgelagert, kein Einfluss auf Dateninstanzen)
- Neu: HealthcareServiceSpecialityVS
- Neu: HealthcareServiceTypeVS (enthält die Konzepte aus dem entfernten VS: HealthcareServiceSpecialtyVS)
- Neu: IHEXDShealthcareFacilityTypeCodePatientRelatedHealthcare
- Neu: HealthCareServiceCharacteristicVS
- Neu: OrganizationProfessionOIDTypeVS
- Entfernt: PharmacyHealthcareServiceTypeVS (wurde nicht in Profilen genutzt)
- Entfernt: PharmacyTypeVS (wurde nicht in Profilen genutzt)

###### CodeSystems
- PharmacyHealthcareServiceTypeCS umbenannt: PharmacyHealthcareSpecialityCS (wurde nicht in Profilen genutzt)
- EndpointDirectoryConnectionType Liste der Konzepte angepasst
- PharmacyTypeCS Liste der Konzepte angepasst (wurde nicht in Profilen genutzt)

#### Version 0.9.1

- Changed cardinality of `Organisation.type` from 1..1 to 1..\*

- Add some basic examples

#### Version 0.9.0

- Add CodeSystem `PharmacyTypeCS`

- Add ValueSet `PharmacyTypeVS`

- Add CodeSystem `PharmacyHealthcareServiceTypeCS`

- Add ValueSet `PharmacyHealthcareServiceTypeVS`

- Add new values to `OrganizationProfessionOID`

  - `#1.2.276.0.76.4.284` "Betriebsstätte Weitere Kostenträger im Gesundheitswesen"

  - `#1.2.276.0.76.4.285` "Weitere Organisationen der Gesundheitsversorgung"

  - `#1.2.276.0.76.4.286` "KIM-Hersteller und -Anbieter"

#### Version 0.8.0-beta6

- Add ValueSet for `HealthcareService.specialty`

### Dokumenthistorie der bisherigen Einzeldokumente

Die folgenden Tabellen enthalten die Versionsangaben und Dokumenthistorien der Dokumente, die vor der Umstellung auf den IG Publisher einzeln veröffentlicht wurden.

#### FHIR VZD implementation guide (gemILF_VZD_FHIR_Directory)

Seite in diesem Implementation Guide: [FHIR VZD implementation guide](fhir-vzd.html)

| Version:     | 1.2.7                     |
|--------------|---------------------------|
| Referencing: | gemILF_VZD_FHIR_Directory |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Doc./ Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>28.07.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>25.08.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Corrections and update according current development</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.2</p></td>
<td style="text-align: left;"><p>11.09.23</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Authenticate</p></td>
<td style="text-align: left;"><p>added "Authenticate using the gematik Authenticator"</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.0</p></td>
<td style="text-align: left;"><p>27.10.23</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Search</p></td>
<td style="text-align: left;"><p>added chapter full-text search</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.0</p></td>
<td style="text-align: left;"><p>28.03.24</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Data</p></td>
<td style="text-align: left;"><p>Update for eRezept</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.1</p></td>
<td style="text-align: left;"><p>21.06.24</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Search</p></td>
<td style="text-align: left;"><p>added Added full-text search attribute pharmacyType<br />
Added description for "near" Search parameter for Location.position</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.2</p></td>
<td style="text-align: left;"><p>28.03.24</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Data</p></td>
<td style="text-align: left;"><p>Simplifier links fixed</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.3</p></td>
<td style="text-align: left;"><p>05.09.24</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Search</p></td>
<td style="text-align: left;"><p>Full text search index tables updated</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.4</p></td>
<td style="text-align: left;"><p>27.09.24</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Data</p></td>
<td style="text-align: left;"><p>Attribute description updated</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.5</p></td>
<td style="text-align: left;"><p>16.04.25</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_AVS</p></td>
<td style="text-align: left;"><p>Added link to AVS implementation guide</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.6</p></td>
<td style="text-align: left;"><p>02.12.25</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Data</p></td>
<td style="text-align: left;"><p>Updated according FHIR VZDSimplifier profile 1.0.0</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.7</p></td>
<td style="text-align: left;"><p>27.10.26</p></td>
<td style="text-align: left;"><p>FHIR_VZD_HOWTO_Search<br />
FHIR_VZD_HOWTO_Data</p></td>
<td style="text-align: left;"><p>Updated Full-text search &amp; FHIR Operations<br />
LDAP→FHIR Sync Info updated</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD HOWTO Authenticate

Seite in diesem Implementation Guide: [FHIR VZD HOWTO Authenticate](fhir-vzd-authenticate.html)

| Version:     | 1.0.6           |
|--------------|-----------------|
| Referencing: | gemILF_FHIR_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>28.07.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>25.08.23</p></td>
<td style="text-align: left;"><p>Chap. 2.4</p></td>
<td style="text-align: left;"><p>added chapter for owner auth</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.2</p></td>
<td style="text-align: left;"><p>11.09.23</p></td>
<td style="text-align: left;"><p>Chap. 2.5</p></td>
<td style="text-align: left;"><p>added chapter "2.5. Authenticate using the gematik Authenticator"</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.3</p></td>
<td style="text-align: left;"><p>06.12.24</p></td>
<td style="text-align: left;"><p>Chap. 2.1</p></td>
<td style="text-align: left;"><p>Update URLs in access token example</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.4</p></td>
<td style="text-align: left;"><p>25.02.25</p></td>
<td style="text-align: left;"><p>Chap. 2.6</p></td>
<td style="text-align: left;"><p>added chapter "2.6. Authenticate as Holder"</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.5</p></td>
<td style="text-align: left;"><p>02.04.25</p></td>
<td style="text-align: left;"><p>Chap. 2.1</p></td>
<td style="text-align: left;"><p>added information to fhir-vzd discovery functionality</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.6</p></td>
<td style="text-align: left;"><p>23.05.25</p></td>
<td style="text-align: left;"><p>Chap. 1.4</p></td>
<td style="text-align: left;"><p>added section endpoints and authentication</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD HOWTO Search

Seite in diesem Implementation Guide: [FHIR VZD HOWTO Search](fhir-vzd-search.html)

| Version:     | 1.1.13          |
|--------------|-----------------|
| Referencing: | gemILF_FHIR_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>28.07.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.0</p></td>
<td style="text-align: left;"><p>27.10.23</p></td>
<td style="text-align: left;"><p>Full-text search</p></td>
<td style="text-align: left;"><p>Added chapter full-text search</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.1</p></td>
<td style="text-align: left;"><p>21.06.24</p></td>
<td style="text-align: left;"><p>Full-text search<br />
"near" Search parameter</p></td>
<td style="text-align: left;"><p>Added full-text search attribute pharmacyType<br />
Added description for "near" Search parameter for Location.position</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.2</p></td>
<td style="text-align: left;"><p>05.09.24</p></td>
<td style="text-align: left;"><p>Full-text search</p></td>
<td style="text-align: left;"><p>Update of tables "_text attribute for organizations" and "_text attribute for persons"</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.3</p></td>
<td style="text-align: left;"><p>03.12.24</p></td>
<td style="text-align: left;"><p>Full-text search</p></td>
<td style="text-align: left;"><p>Update example "near" Search parameter</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.4</p></td>
<td style="text-align: left;"><p>21.03.25</p></td>
<td style="text-align: left;"><p>FHIR VZD Search - read resources via its [id]<br />
Full-text search</p></td>
<td style="text-align: left;"><p>Added this chapter<br />
<br />
Added description of _complexSearch=true</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.5</p></td>
<td style="text-align: left;"><p>11.07.25</p></td>
<td style="text-align: left;"><p>FHIR Operations - FHIR VZD endpoint /fdv/search<br />
FHIR Search Parameters - Overview<br />
FHIR Search Parameters - Custom Search Parameters</p></td>
<td style="text-align: left;"><p>Added this chapter<br />
Added some hints<br />
Added custom Search Parameters</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.6</p></td>
<td style="text-align: left;"><p>23.09.25</p></td>
<td style="text-align: left;"><p>Special Case: Search by ProfessionOIDs in the ePA Context</p></td>
<td style="text-align: left;"><p>Added this chapter</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.7</p></td>
<td style="text-align: left;"><p>03.02.26</p></td>
<td style="text-align: left;"><p>4.3 Relevant ProfessionOIDs</p></td>
<td style="text-align: left;"><p>Update fdv-relevant oid-list</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.8</p></td>
<td style="text-align: left;"><p>06.03.26</p></td>
<td style="text-align: left;"><p>2.1 FHIRDirectorySearchAPI</p></td>
<td style="text-align: left;"><p>Information about "total" HAPI bug added</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.9</p></td>
<td style="text-align: left;"><p>04.06.26</p></td>
<td style="text-align: left;"><p>5. FHIR Operations - FHIR VZD endpoint /fdv/search</p></td>
<td style="text-align: left;"><p>Add optional parameter specialty and characteristics to near-searches</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.10</p></td>
<td style="text-align: left;"><p>29.06.26</p></td>
<td style="text-align: left;"><p>5. FHIR Operations - FHIR VZD endpoint /fdv/search</p></td>
<td style="text-align: left;"><p>Add runtime hints for additional optional parameters in near searches</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.11</p></td>
<td style="text-align: left;"><p>10.07.26</p></td>
<td style="text-align: left;"><p>Full-text search</p></td>
<td style="text-align: left;"><p>Add hints for reserved characters (especially comma as OR operator) in complex full-text search</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.12</p></td>
<td style="text-align: left;"><p>23.10.26</p></td>
<td style="text-align: left;"><p>2.1.12 Full-text search</p></td>
<td style="text-align: left;"><p>Updated HealthcareService.specialty and HealthcareService.type description</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.13</p></td>
<td style="text-align: left;"><p>25.11.26</p></td>
<td style="text-align: left;"><p>4.3. Relevant ProfessionOIDs</p></td>
<td style="text-align: left;"><p>Description for OIDs corrected</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD HOWTO Provider

Seite in diesem Implementation Guide: [FHIR VZD HOWTO Provider](fhir-vzd-provider.html)

| Version:     | 1.0.3           |
|--------------|-----------------|
| Referencing: | gemILF_FHIR_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>28.07.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>25.08.23</p></td>
<td style="text-align: left;"><p>Chap. 2</p></td>
<td style="text-align: left;"><p>added link to auth page &amp; removed Bearer for info endpoint</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.2</p></td>
<td style="text-align: left;"><p>02.04.25</p></td>
<td style="text-align: left;"><p>Chap. 2</p></td>
<td style="text-align: left;"><p>added constraints for ik numbers, an example for redirect domain &amp; updated some response content</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.3</p></td>
<td style="text-align: left;"><p>30.04.25</p></td>
<td style="text-align: left;"><p>Chap. 2</p></td>
<td style="text-align: left;"><p>updated constraints for ik numbers</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD HOWTO Owner

Seite in diesem Implementation Guide: [FHIR VZD HOWTO Owner](fhir-vzd-owner.html)

| Version:     | 1.0.1           |
|--------------|-----------------|
| Referencing: | gemILF_FHIR_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>28.07.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>11.12.25</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>New section "General information"</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD implementation guide - Data Model

Seite in diesem Implementation Guide: [FHIR VZD implementation guide - Data Model](fhir-vzd-data.html)

| Version:     | 1.0.2                     |
|--------------|---------------------------|
| Referencing: | gemILF_VZD_FHIR_Directory |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Doc./ Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>0.0.1</p></td>
<td style="text-align: left;"><p>22.09.23</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initial document</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.2</p></td>
<td style="text-align: left;"><p>28.03.24</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Update for eRezept</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.3</p></td>
<td style="text-align: left;"><p>02.07.24</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Update according data from ApoVZD</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.4</p></td>
<td style="text-align: left;"><p>09.07.24</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Update</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.5</p></td>
<td style="text-align: left;"><p>29.07.24</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Simplifier links fixed</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.6</p></td>
<td style="text-align: left;"><p>27.09.24</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>HealthcareService.active #3.2 changeability updated, Updated several attribute descriptions</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.1.0</p></td>
<td style="text-align: left;"><p>01.07.25</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Update according Simplifier profile 0.14.0</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>02.12.25</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Update according Simplifier profile 1.0.0</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>06.03.26</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Links updated</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.2</p></td>
<td style="text-align: left;"><p>22.10.26</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Sync Info updated</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR-VZD HOWTO AVS

Seite in diesem Implementation Guide: [FHIR-VZD HOWTO AVS](fhir-vzd-avs.html)

| Version:     | 1.0.6           |
|--------------|-----------------|
| Referencing: | gemILF_FHIR_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Chap./ Page</strong><br />
</th>
<th style="text-align: left;"><strong>Change reason, special instructions</strong><br />
</th>
<th style="text-align: left;"><strong>Editing</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>0.0.1</p></td>
<td style="text-align: left;"><p>11.04.25</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Initiales Dokument</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>0.0.2</p></td>
<td style="text-align: left;"><p>07.05.25</p></td>
<td style="text-align: left;"><p>2.1<br />
2.5<br />
2.7</p></td>
<td style="text-align: left;"><p>Endpunkte (URLs) ergänzt<br />
Notdienste ergänzt<br />
Aktualisierung von Endpoints erläutert</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>14.05.25</p></td>
<td style="text-align: left;"><p>2.1<br />
2.3-2.6</p></td>
<td style="text-align: left;"><p>Endpunkte (URL) korrigiert<br />
Beispieldaten überarbeitet</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.1</p></td>
<td style="text-align: left;"><p>16.05.25</p></td>
<td style="text-align: left;"><p>2.5, 2.6</p></td>
<td style="text-align: left;"><p>HealthcareService.characteristic:technicalCharacteristic gestrichen, da für AVS nicht relevant</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.2</p></td>
<td style="text-align: left;"><p>21.05.25</p></td>
<td style="text-align: left;"><p>*</p></td>
<td style="text-align: left;"><p>Pull Request 164 übernommen (Formulierungen, Tippfehler,…​)</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.3</p></td>
<td style="text-align: left;"><p>16.12.25</p></td>
<td style="text-align: left;"><p>2.5</p></td>
<td style="text-align: left;"><p>Hinweis zum "Bug im VZD FHIR 1.2.0-15" aufgenommen</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.4</p></td>
<td style="text-align: left;"><p>09.04.26</p></td>
<td style="text-align: left;"><p>2.2</p></td>
<td style="text-align: left;"><p>Hinweis auf Implementierungsbeispiele entfernt, da die Beispiele veraltet sind.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.5</p></td>
<td style="text-align: left;"><p>02.07.26</p></td>
<td style="text-align: left;"><p>2.5</p></td>
<td style="text-align: left;"><p>Angabe von Zeiträumen bei Öffnungs- und Schließzeiten erläutert.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.0.6</p></td>
<td style="text-align: left;"><p>27.10.26</p></td>
<td style="text-align: left;"><p>2.5</p></td>
<td style="text-align: left;"><p>Absatz zu Öffnungs- und Schließzeiten angepasst.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### Implementierungsleitfaden zur Pflege der Daten des Verzeichnisdienstes (gemILF_Pflege_VZD)

Seite in diesem Implementation Guide: [Implementierungsleitfaden zur Pflege der Daten des Verzeichnisdienstes](ldap-pflege.html)

| Version:        | 1.5.18            |
|-----------------|-------------------|
| Referenzierung: | gemILF_Pflege_VZD |

<table>
<colgroup>
<col style="width: 11%" />
<col style="width: 11%" />
<col style="width: 7%" />
<col style="width: 57%" />
<col style="width: 13%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Version</strong><br />
</th>
<th style="text-align: left;"><strong>Stand</strong><br />
</th>
<th style="text-align: left;"><strong>Kap./ Seite</strong><br />
</th>
<th style="text-align: left;"><strong>Grund der Änderung, besondere Hinweise</strong>*<br />
</th>
<th style="text-align: left;"><strong>Bearbeitung</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>1.0.0</p></td>
<td style="text-align: left;"><p>10.12.19</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Ersterstellung</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.1.0</p></td>
<td style="text-align: left;"><p>29.03.20</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Anpassung Kapitel 3.3.1.1, diverse Ergänzungen und Klarstellungen</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.2.0</p></td>
<td style="text-align: left;"><p>13.07.20</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Anpassungen in Kapitel 3.1.1, Prozessbeschreibung zur Registrierung ausgearbeitet,<br />
Anpassungen in Kapitel 4, Link auf aktualisierte DirectoryAdministration.yaml, RU-URLs für die Schnittstellen</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.3.0</p></td>
<td style="text-align: left;"><p>31.08.20</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Prozessbeschreibung zur Registrierung angepasst, Link auf gematik-VZD-Client ergänzt, behobene Fehler dokumentiert, Beispiele für GET Requests ergänzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.3.1</p></td>
<td style="text-align: left;"><p>21.09.2020</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Änderung des Verhaltens, wenn mehr als 100 Einträge gefunden werden. Es werden nun 100 Einträge in der Antwort übergeben.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.3.2</p></td>
<td style="text-align: left;"><p>11.11.2020</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Korrektur des links zur yaml-Datei Version 1.1.2</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.3.3</p></td>
<td style="text-align: left;"><p>25.11.2020</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Wertebereich für das Attribut stateOrProvinceName ergänzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.4.0</p></td>
<td style="text-align: left;"><p>16.12.2020</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>Alle gefundenen Daten werden in der Response zurückgeliefert (bisher 100). Der GET-Request wurde um einen Parameter erweitert, der es ermöglicht, die Zertifikatsdaten in der Response nicht zu erhalten. Dadurch kann die Datenmenge der Response bei sehr vielen gefundenen Einträgen stark reduziert werden.<br />
Die Telematik-ID wurde zusätzlich in den Basisdaten aufgenommen. Dadurch kann direkt nach der Telematik-ID gesucht werden, ohne erst über die Zertifikate zu suchen.<br />
Das holder-Attribut wurde eingeführt; wird jedoch noch nicht in diesem Change vom VZD ausgewertet. Es wird aber bereits im yaml-File als Parameter aufgeführt, damit Client-Entwickler schon jetzt passenden Client-Code entwickeln können. Für die Umsetzung im VZD wird es einen separaten Change geben.<br />
Es wurde ein Ländercode-Attribut (countryCode) ins Datenmodell aufgenommen.<br />
Es wurde ein Attribut changeDateTime ins Datenmodell aufgenommen, das den Zeitpunkt der letzten Änderung an den Basisdaten angibt.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.4.1</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>3.1.1</p></td>
<td style="text-align: left;"><p>Konkretisierung: Credentials-Vergabe auf Organisationsebene. Anpassung des Ansprechpartners bei Arvato für Störungen an der Schnittstelle.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.0</p></td>
<td style="text-align: left;"><p>02.06.2021</p></td>
<td style="text-align: left;"><p>4.1<br />
4.4<br />
4.5</p></td>
<td style="text-align: left;"><p>- Erweiterung des Wertebereichs stateOrProvinceName für EU-Versandapotheken in Vorbereitung auf das E-Rezept<br />
- Anpassung der Überschrift für Kartenherausgabe SMC-B für Apotheken in Vorbereitung auf das E-Rezept<br />
- Ergänzung des Kapitels „Kartenherausgabe HBA für Apotheker“</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.1</p></td>
<td style="text-align: left;"><p>15.11.2021</p></td>
<td style="text-align: left;"><p>4.*<br />
<br />
3.3.3.1<br />
<br />
3.1.1<br />
4.9<br />
4.10</p></td>
<td style="text-align: left;"><p>- Attribut maxKOMLEadr in die Attributtabellen aufgenommen<br />
- Zusätzliche Suchparameter und Filtermöglichkeiten aufgenommen<br />
- Aktualisierung des Kontakts zur Beantragung für Client Credentials<br />
- Aktualisierung Tabelle Tab_VZD_Datenbeschreibung_BZÄK (street Address, postalCode, localityName jetzt optional)<br />
- Aktualisierung Tabellen VZD_Datenbeschreibung_Tab_VZD_Datenbeschreibung_GKV-SV_SMC-B KTR und GKV-SV_SM-B_KTR ePA</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.2</p></td>
<td style="text-align: left;"><p>14.02.2022</p></td>
<td style="text-align: left;"><p>4.2-4.11<br />
3.1.1<br />
3.2<br />
3.3.1.3<br />
<br />
4.11<br />
4.12, 4.13</p></td>
<td style="text-align: left;"><p>Struktur KOM-LE-Version in komLeData geändert.<br />
Verwendung der client_id (vorher claim scope) besser erläutert<br />
<br />
<br />
Update zum SMC-B ORG-Eintrag der gematik<br />
Neu für eGBR HBA und SMC-B</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.3</p></td>
<td style="text-align: left;"><p>23.06.2022</p></td>
<td style="text-align: left;"><p>3.6, 3.3.1.3</p></td>
<td style="text-align: left;"><p>Rückverfolgbarkeit der Einträge (Holder-Attribute) - C_11048</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.4</p></td>
<td style="text-align: left;"><p>26.09.2022</p></td>
<td style="text-align: left;"><p>4</p></td>
<td style="text-align: left;"><p>- Verwendung des holder Attributs für eGBR Einträge ergänzt<br />
- Optimierung der komLeData Datenstruktur - C_11165<br />
- Fehlende Attribute "holder" und "dataFromAuthority" in den Attributtabellen ergänzt<br />
- Attribut userCertificate.active ergänzt<br />
- "4.14 gematik - Weitere ärztliche Institutionen (SMC-B-Eintrag)" ergänzt<br />
- Datenerfassung für Apotheken erweitert</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.5</p></td>
<td style="text-align: left;"><p>12.05.2023</p></td>
<td style="text-align: left;"><p>3,<br />
4</p></td>
<td style="text-align: left;"><p>- „read only“ Zugang aufgenommen (Kap. 3.1.1, 3.2) - C_11187<br />
- Pflege von Attribut personalEntry optimiert - C_11227<br />
- Attribute active und meta aufgenommen in Attributtabellen - C_11183<br />
- Operation stateSwitch_Directory_Entry in Kap. 3.3.1 aufgenommen - C_11183<br />
- Operation readLog in Kap. 3.3.4 aufgenommen - C_11221<br />
- Attribut changeDateTime vereinheitlicht (Kap. 4) - C_11183<br />
- Attributtabellen aktualisiert: notBefore, notAfter, serialNumber, issuer, publicKeyAlgorithm (Kap. 4) - C_11179<br />
- Beschreibung der Attribute aktualisiert<br />
(givenName, sn, cn, displayName, entryType) - DIR-214, DIR-236<br />
- Ergänzungen von dktig in Kap. 4.6 - DIR-339<br />
- Anpassungen in Kap. 4.14 - DIR-339<br />
- Tab_VZD_Datenbeschreibung_KZVen: Attribut domainID aktualisiert (KZBV Mail 8.12.2022)<br />
- eGBR Tabellen 13, 14 Attribut holder aktualisiert - DIR-412<br />
- eGBR Tabelle 14 Attribut domainID aktualisiert - DIR-412<br />
- Tabelle 5: Spezialisierung Pharmazieingenieur &amp; Apothekerassistent ergänzt - DIR-438<br />
- kimData in allen Tabellen eingeführt (Anwendungskennzeichen) - C_11193<br />
- Tabellen "Kostenträger PKV (SMC-B-Eintrag)" &amp; "DiGA (SMC-B-Eintrag)" erstellt - DIR-489</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.6</p></td>
<td style="text-align: left;"><p>17.01.2024</p></td>
<td style="text-align: left;"><p>3.3.3</p></td>
<td style="text-align: left;"><p>- Operation read_Directory_Entry_for_Sync_paging "GET /v2/DirectoryEntriesSync" aufgenommen</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.7</p></td>
<td style="text-align: left;"><p>23.02.2024</p></td>
<td style="text-align: left;"><p>5.4<br />
3.3.1<br />
4</p></td>
<td style="text-align: left;"><p>- Version der Referenzen ergänzt<br />
- Kap. 3.3.1: POST /DirectoryEntries: Attribut entryType muss angeben werden, wenn kein Zertifikat übergeben wird<br />
- Kap. 4 Attribut "entryType" Wird kein Zertifikat übergeben, ist entryType Pflichtparameter - DIR-497<br />
- Tab_VZD_Datenbeschreibung_DKTIG - Beschreibung domainID überarbeitet - JF gematik/dktig 2.06.2023<br />
- Kap. 4 Attribut "usage" aus den Tabellen entfernt - Kommentierung 20230421_KIM_Maintenance_23.2_KIM1.5.3<br />
- Kap. 4 Tabellen Tab_VZD_Datenbeschreibung_der_SMC-B_HWK &amp; Tab_VZD_Datenbeschreibung_BA_HWK ergänzt.<br />
- Kap. 4 holder Attribut ist - entsprechend „Richtlinie Verzeichnisdienst Datenübermittlung und Befüllung“ - in den Tabellen obligatorisch geworden.<br />
- Kap. 4 Beschreibung von Attribut personalEntry erweitert.<br />
- Kap. 4.4 Attribut "specialization" Beschreibung verbessert.<br />
- Kap. 4.15, 4.16 Beschreibung von Attributen "sn" und "cn" aktualisiert.<br />
- Kap. 3.3.2 Hinweis aufgenommen, dass Zertifikate vor Freischaltung eingetragen werden dürfen - DIR-497<br />
- Kap. 3.7 Prüfungen inklusive Status aktualisiert<br />
- Kap. 3.3.4. Log Beschreibung erweitert.</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.8</p></td>
<td style="text-align: left;"><p>20.03.2024</p></td>
<td style="text-align: left;"><p>3.7<br />
4.4</p></td>
<td style="text-align: left;"><p>- Simplifier Link für PharmacyTypeCS mit expliziter Version versehen</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.9</p></td>
<td style="text-align: left;"><p>04.04.2024</p></td>
<td style="text-align: left;"><p>4.4</p></td>
<td style="text-align: left;"><p>- specialization - in Abspreche mit der ABDA - auf Pflichtfeld gesetzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.10</p></td>
<td style="text-align: left;"><p>26.04.2024</p></td>
<td style="text-align: left;"><p>4.</p></td>
<td style="text-align: left;"><p>- kimData - Korrektur der Beispiele für das Anwendungskennzeichen (Versionen und Nachrichtentypen sind nicht Bestandteil)</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.11</p></td>
<td style="text-align: left;"><p>26.07.2024</p></td>
<td style="text-align: left;"><p>4.4</p></td>
<td style="text-align: left;"><p>- specialization - CodeSysteme PharmacyTypeCS umbenannt in PharmacyTypeLDAPCS und "Sterilherstellung" ergänzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.12</p></td>
<td style="text-align: left;"><p>11.09.2024</p></td>
<td style="text-align: left;"><p>4</p></td>
<td style="text-align: left;"><p>- givenName - Verhalten bei der Administration von Attribut givenName genauer beschrieben</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.13</p></td>
<td style="text-align: left;"><p>12.03.2025</p></td>
<td style="text-align: left;"><p>3.7<br />
<br />
<br />
4.<br />
4.15<br />
<br />
4.19</p></td>
<td style="text-align: left;"><p>- Belegung - nicht genutzter - optionaler Attribute ergänzt.<br />
- Zuordnung von VZD Einträgen (TelematikIDs) zu Attributtabellen ergänzt.<br />
- Prüfung V004: Link auf Simplifier aktualisiert<br />
- Attribut "lanr" ergänzt<br />
- Kapitel umbenannt in "gematik - Weitere Kostenträger und PKV (SMC-B-Eintrag)"<br />
- Tab_VZD_Datenbeschreibung_der_SMC-B_KT_PKV Beschreibung domainID erweitert<br />
- Tabelle für NCPeH ergänzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.14</p></td>
<td style="text-align: left;"><p>08.04.2025</p></td>
<td style="text-align: left;"><p>3.7<br />
4.17</p></td>
<td style="text-align: left;"><p>- Prüfung V004: Link auf Simplifier aktualisiert<br />
- Korrektur Fachrichtungen/ specialization für Handwerkskammern</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.15</p></td>
<td style="text-align: left;"><p>20.05.2025</p></td>
<td style="text-align: left;"><p>3.7<br />
<br />
<br />
4.15</p></td>
<td style="text-align: left;"><p>- regEx für Kap. 4.8 aktualisiert<br />
- Regel V009 auf umgesetzt gestellt<br />
- Regel 15 bzgl. CountryCode-Setzung ergänzt<br />
- Tab_VZD_Datenbeschreibung_der_SMC-B_KT_PKV - domain Beschreibung aktualisiert</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.16</p></td>
<td style="text-align: left;"><p>19.09.2025</p></td>
<td style="text-align: left;"><p>4.17 &amp; 4.18</p></td>
<td style="text-align: left;"><p>- Beschreibung "holder" Attribut aktualisiert</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.17</p></td>
<td style="text-align: left;"><p>23.09.2025</p></td>
<td style="text-align: left;"><p>4.1</p></td>
<td style="text-align: left;"><p>- Default Wert für countryCode entfernt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>1.5.18</p></td>
<td style="text-align: left;"><p>11.03.2026</p></td>
<td style="text-align: left;"><p>4.1</p></td>
<td style="text-align: left;"><p>- Für SMC-B Einträge givenName in Spalte "Pflichtfeld" auf "unzulässig" gesetzt</p></td>
<td style="text-align: left;"><p>gematik</p></td>
</tr>
</tbody>
</table>

#### FHIR VZD Best Practices für die Suche

Seite in diesem Implementation Guide: [FHIR VZD Best Practices für die Suche](fhir-vzd-search-best-practices.html)

| Version | Stand | Status | Autor |
|---|---|---|---|
| 1.0.0 | 23.11.2026 | veröffentlicht | gematik |

### Produktreleases des Verzeichnisdienstes

#### v3.1.0-14 (31.5.2022)

- **professionOID und entryType in die Basisdaten spiegeln**  
  Die professionOID und entryType soll analog zur telematik-ID in die Basisdaten gespiegelt werden um somit durchsuchbar zu sein.

- **REST-SST Info Operation gemäß yaml**  
  Die Schnittstelle soll um die Info-Operation entsprechend der Spezifikation erweitert werden um die Version der yaml-Datei und den Link zum Downloadpunkt auszugeben.

- **Prüfung auf das Holder-Attribut an der REST-SST**  
  Die Auswertung des holder-Attributes kann per Konfiguration aktiviert werden.

- **Warnung maxKOMLE-Adressen**  
  Meldung (Warnung) beim Setzen von maxKOMLEadr über REST-Schnittstelle wenn zu setzende Zahl kleiner als Anzahl bereits hinterlegter Adressen.

- **I_Directory_Administration REST: professionOID/entryType**  
  Erweiterung der GET-Operation: professionOID und entryType müssen aufgenommen/umgesetzt werden (Suche und Response).

- **professionOID in Basisdaten: Migration Bestandsdaten**  
  Migration zu ZTI-11074

- **KOM-LE-Version Datenmigration**  
  Die Umsetzung erfolgt nicht, da das Attribut KOM-LE-Version im Folge CR durch die Struktur KomLEData refakturiert wird.

- **Mapping professionOID konfigurierbar**

- **SOAP/REST Plausi: Keine RU/TU-Zertifikate in PU**  
  Konfigurativ aktivierbare Prüfung ob der Zertifikats-Issuer in der aktiven TSL enthalten ist.

- **I_Directory_Administration REST: Filterung und Wildcard**  
  Suche mit Wildcard "\*" in den Parametern

- **I_Directory_Administration REST: Suchparameter**  
  Die durch das Datenmodell zusätzlich im Entry eingeführten Attribute sollen gesucht werden können.

- **I_Directory_Administration REST: paging**  
  Fortssetzung einer Suche mit Cookie (RFC 2696).

- **I_Directory_Administration REST: Suche nach leeren Werten**  
  Suche nach Vorhandensein oder leerem Inhalt eines Attributs eines VZD Datensatzes.

- **Fehlermeldungen sind nicht als UTF-8 kodiert**  
  VZD REST-SST Header-Inhalte dürfen keine Umlaute enthalten.

- **Bugfix für fehlerhafte Löschung nicht gesperrter Zertifikate**

#### v3.1.0-11 (17.2.2022)

- Anpassung REST-SST mit Umsetzung yaml 1.8.0

- Wiederaktivierung der Delete-Operation für Zertifikate aus Release 3.1.0-9

- Neue Sync-Schnittstelle für Paging (nur definiert nicht implementiert)

#### Release 1.6.3-0 (2023-09-01)

- Initiale Version des Implementierungsleitfadens für den Verzeichnisdienst der TI gemäß Spezifikation [TI-Directory_v1.6.3-0](https://fachportal.gematik.de/hersteller-anbieter/komponenten-dienste/verzeichnisdienst)
