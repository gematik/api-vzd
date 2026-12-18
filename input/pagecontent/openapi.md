Diese Seite listet die OpenAPI-Definitionen der REST-Schnittstellen des Verzeichnisdienstes. Jede Unterseite stellt eine Definition dar und bietet sie zum Download an. Die Definitionen werden im Repository [gematik/api-vzd](https://github.com/gematik/api-vzd) im Ordner `src/openapi` gepflegt.

### LDAP-Verzeichnisdienst

| Schnittstelle | Beschreibung |
|---|---|
| [I_Directory_Administration](openapi-directory-administration.html) | REST-Schnittstelle zur Pflege der Verzeichniseinträge durch Kartenherausgeber und TSP, siehe [Pflege der Daten](ldap-pflege.html) |
| [I_Directory_Application_Maintenance](openapi-directory-application-maintenance.html) | REST-Schnittstelle zur Pflege der Fachdaten durch Fachanwendungsanbieter, z. B. KIM-Adressen |

### FHIR-Directory

| Schnittstelle | Beschreibung |
|---|---|
| [I_FHIR_VZD_Certificates](openapi-fhir-vzd-certificates.html) | REST interface to retrieve certificates |
| [I_FHIR_VZD_Fachliches_Log](openapi-fhir-vzd-fachliches-log.html) | REST-Schnittstelle zum Abruf des fachlichen Logs |
| [I_FHIR_VZD_token_FD](openapi-fhir-vzd-token-fd.html) | REST interface between application servers and their clients to request FHIR VZD search tokens |
| [I_VZD_Holder_Authenticate_Service](openapi-vzd-holder-authenticate-service.html) | REST interface to authenticate Holder |
| [I_VZD_Owner](openapi-vzd-owner.html) | REST interface for owner-authenticate |
| [I_VZD_Person_Institution_linking](openapi-vzd-person-institution-linking.html) | REST interface for linking person and institution entries |
| [I_VZD_Service_Authenticate_Service](openapi-vzd-service-authenticate-service.html) | REST interface to authenticate services |
| [I_VZD_TI_Provider_Authenticate_Service](openapi-vzd-ti-provider-authenticate-service.html) | REST interface to authenticate TI providers |
| [I_VZD_TIM_Authenticate](openapi-vzd-tim-authenticate.html) | REST interface to retrieve the TI-Messenger authenticate token |
| [I_VZD_TIM_Provider_Services](openapi-vzd-tim-provider-services.html) | REST interface to retrieve the TI-Messenger federation list and to administrate the TI-Messenger domains |

Die Verwendung der Schnittstellen des FHIR-Directory beschreiben die Seiten unter [FHIR-VZD](fhir-vzd.html), insbesondere [Authentifizierung](fhir-vzd-authenticate.html).
