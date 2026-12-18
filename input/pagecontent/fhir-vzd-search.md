### Classification of the document

#### Objective

This document gives a brief overview and examples for the FHIR search API that is provided by the VZD-FHIR-Directory.

#### Target group

The document is aimed at software developers who are involved in implementing search functionality for a client of the FHIR directory service.

### API Documentation

#### FHIRDirectorySearchAPI: Search for Practitioners and Organizations

To access the search API a valid searchaccess_token is needed that can be obtained by authenticating via [Authenticate for search](fhir-vzd-authenticate.html#authenticate-for-the-search-endpoint-with-your-homeserver-login)

<div class="alert alert-warning" markdown="1">

**Important:** Note regarding a bug in the HAPI server: In responses to search queries, "total" refers to filtering via Elasticsearch when using full-text search and not to subsequent filtering via the database (non-full-text attributes).

</div>

##### FHIR Search Basics

The REST interface /search allows you to search for practitioners and organizations. The standard FHIR search operation is used <https://build.fhir.org/search.html>  

GET \[baseUrl\]/\[resourceType\]?\[optional parameters\]  
  
As resourceType are supported

- HealthcareService (search for organizations)

- PractitionerRole (search for practitioners)

- Endpoint (search for endpoints)

The overview about the supported data model can be found here: <https://simplifier.net/vzd-fhir-directory>

Only resources with the status "active" may be displayed. For this reason, the \[resource\].active=true parameter must be specified for all search operations. The minimal variant of the search operations thus looks like this:

- GET \[baseUrl\]/search/HealthcareService?organization.active=true

- GET \[baseUrl\]/search/PractitionerRole?practitioner.active=true

As result, the client receives a FHIR [Bundle](http://hl7.org/fhir/bundle.html) resource with the search result.  
  
  

In addition to the HL7 FHIR specification, the FHIR VZD supports the following search parameters

- practitioner.qualification

- location.address (e.g. to search for TI-Messenger addresses)

The following HL7 FHIR search parameters are not yet support (but are in work):

- [\_text](https://hl7.org/fhir/search.html#_text)

- [\_content](https://hl7.org/fhir/search.html#_content)

<div class="alert alert-warning" markdown="1">

**Important:** For all search operations a valid searchaccess_token is needed that can be achieved by following the authentication flow: [Get search token](fhir-vzd-authenticate.html#authenticate-for-the-search-endpoint-with-your-homeserver-login)

</div>

##### FHIR Search Organizations

To search for organizations, use "HealthcareService" as the resource type and at least "organization.active=true" as the parameter:

``` text
GET [baseUrl]/search/HealthcareService?organization.active=true
```

Additional parameters can be added to refine the search.  
  

##### FHIR Search Practitioners

To search for people, use "PractitionerRole" as the resource type and at least "practitioner.active=true" as the parameter:

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true
```

Additional parameters can be added to refine the search.  

##### FHIR Search Parameters - Overview

FHIR defines which search parameters can be used for each resource. For each resource the is a "Search Parameters" section. Examples:  

- For practitioners <https://www.hl7.org/fhir/practitioner.html#search>

- For organizations <https://www.hl7.org/fhir/organization.html#search>

- For endpoints <https://www.hl7.org/fhir/endpoint.html#search>

- For locations <https://www.hl7.org/fhir/location.html#search>

An overview about all resources with its search parameters can be found here: <https://www.hl7.org/fhir/searchparameter-registry.html>  
  
The behavior of the search parameter depends from the parameter type and is documented here: <https://www.hl7.org/fhir/search.html#ptypes>  
  
Some hints:

- The search with code & CodeSystem may be can be helpful when codes occur in multiple code systems. Example coding of such a search parameter: "&specialty=http://loinc.org\|57833-6"

- Using the "\_tag" search parameter, you can filter for system resources (\_tag=ldap) or owner created resources (\_tag=owner).

##### FHIR Search Parameters - Custom Search Parameters

The following custom search parameters are supported in addition to the standard FHIR search parameters

- Endpoint.address

- Practitioner.qualification

  - Practitioner.qualification.code.coding.code

  - Practitioner.qualification.code.coding.display

- endpoint.endpointVisibility

##### FHIR VZD Search - "practitioner.name" attribute

To search a resource the "name" attribute of it can be used in the search operation:

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&practitioner.name=Timjamin
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| practitioner.name | Timjamin | The string "Timjamin" is searched for attribute "name" of the "practitioner" resource. |

<div class="formalpara" markdown="1">

**Response of this Request:**

[Search_PractitionerRole_name](fhir-vzd-search-example-practitionerrole-name.html)  
  

</div>

##### FHIR VZD Search - "endpoint.payload-type" attribute (code based search)

To search a resource which supports a defined type of communication the "endpoint.payload-type" attribute can be used in the search operation:

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&_include=PractitionerRole:practitioner&_include=PractitionerRole:location&_include=PractitionerRole:endpoint&endpoint.payload-type=tim-chat&endpoint.status=active
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| endpoint.payload-type | tim-chat | The ["payload-type"](https://hl7.org/fhir/endpoint.html#search) is used to search for resources, supporting the TI-Messenger chat communication. The definition of the ["endpoint"](https://hl7.org/fhir/endpoint.html) is refined in simplifier for the ["FHIR VZD"](https://simplifier.net/vzd-fhir-directory/). For the payloadType the ["ValueSet EndpointPayloadTypeVS"](ValueSet-EndpointPayloadTypeVS.html) imports all values from ["EndpointDirectoryPayloadType"](CodeSystem-EndpointDirectoryPayloadType.html). |
| \_include | PractitionerRole:practitioner | "practitioner" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:location | "location" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:endpoint | "endpoint" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| endpoint.status | active | The search parameter ["status"](https://hl7.org/fhir/endpoint.html#search) ensures, that only active endpoints are returned. If endpoints are needed, then only active endpoints have to be used/displayed. This has to be ensured by all clients. Please note that with this parameter resources with no active endpoints are not returned. |

<div class="formalpara" markdown="1">

**Response of this Request:**

[Search_PractitionerRole_payload-type](fhir-vzd-search-example-practitionerrole-payload-type.html)  
  

</div>

##### FHIR VZD Search - "endpoint.payload-type" attribute (display text based search)

For the display text of a coded attribute can be searched with the modifier [":text"](https://hl7.org/fhir/search.html#modifiers):

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&_include=PractitionerRole:practitioner&_include=PractitionerRole:location&_include=PractitionerRole:endpoint&endpoint.payload-type:text=TI-Messenger chat&endpoint.status=active
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| endpoint.payload-type:text | TI-Messenger chat | The ["payload-type"](https://hl7.org/fhir/endpoint.html#search) is used to searched for resources, supporting the TI-Messenger chat communication. The definition of the ["endpoint"](https://hl7.org/fhir/endpoint.html) is refined in simplifier for the ["FHIR VZD"](https://simplifier.net/vzd-fhir-directory/). For the payloadType the ["ValueSet EndpointPayloadTypeVS"](ValueSet-EndpointPayloadTypeVS.html) imports all values from ["EndpointDirectoryPayloadType"](CodeSystem-EndpointDirectoryPayloadType.html). |
| \_include | PractitionerRole:practitioner | "practitioner" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:location | "location" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:endpoint | "endpoint" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| endpoint.status | active | The search parameter ["status"](https://hl7.org/fhir/endpoint.html#search) ensures, that only active endpoints are returned. If endpoints are needed, then only active endpoints have to be used/displayed. This has to be ensured by all clients. Please note that with this parameter resources with no active endpoints are not returned. |

Response of this Request: [Search_PractitionerRole_payload-type:text](fhir-vzd-search-example-practitionerrole-payload-type-text.html)  
  

##### FHIR VZD Search - complex search request

Search in a city for a practitioner with a defined qualification and offers the communication via TI-Messenger:

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&_include=PractitionerRole:practitioner&_include=PractitionerRole:location&_include=PractitionerRole:endpoint&location.address-city=Gelsenkirchen&location.address=45884&practitioner.qualification=1.2.276.0.76.4.241&endpoint.payload-type=tim-chat&endpoint.status=active
```

<table>
<caption>Table Used search parameters</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">FHIR search parameter</th>
<th style="text-align: left;">Parameter Value</th>
<th style="text-align: left;">Explanation</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>_include</p></td>
<td style="text-align: left;"><p>PractitionerRole:practitioner</p></td>
<td style="text-align: left;"><p>"practitioner" resources, linked to the "PractitionerRole" resources of the search request are included in the search response.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>_include</p></td>
<td style="text-align: left;"><p>PractitionerRole:location</p></td>
<td style="text-align: left;"><p>"location" resources, linked to the "PractitionerRole" resources of the search request are included in the search response.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>_include</p></td>
<td style="text-align: left;"><p>PractitionerRole:endpoint</p></td>
<td style="text-align: left;"><p>"endpoint" resources, linked to the "PractitionerRole" resources of the search request are included in the search response.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>location.address-city</p></td>
<td style="text-align: left;"><p>Gelsenkirchen</p></td>
<td style="text-align: left;"><p>Search for practitioners with search parameter <a href="https://www.hl7.org/fhir/location.html#search">"address-city"</a> in the city "Gelsenkirchen". "address-city" limits the search to the address attribute "city", search parameter "address" searches all address attributes for the string.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>location.address</p></td>
<td style="text-align: left;"><p>45884</p></td>
<td style="text-align: left;"><p>Search for practitioners with search parameter <a href="https://www.hl7.org/fhir/location.html#search">"address"</a> in all address attributes for "45884".</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>practitioner.qualification</p></td>
<td style="text-align: left;"><p>1.2.276.0.76.4.241</p></td>
<td style="text-align: left;"><p>Search for practitioners with search parameter "qualification" for qualification code "1.2.276.0.76.4.241".<br />
Note: For humans a readable text should be used for selection and display of coded attributes.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>endpoint.payload-type</p></td>
<td style="text-align: left;"><p>tim-chat</p></td>
<td style="text-align: left;"><p>The <a href="https://hl7.org/fhir/endpoint.html#search">"payload-type"</a> is used to searched for resources, supporting the TI-Messenger chat communication. The definition of the <a href="https://hl7.org/fhir/endpoint.html">"endpoint"</a> is refined in simplifier for the <a href="https://simplifier.net/vzd-fhir-directory/">"FHIR VZD"</a>. For the payloadType the <a href="ValueSet-EndpointPayloadTypeVS.html">"ValueSet EndpointPayloadTypeVS"</a> imports all values from <a href="CodeSystem-EndpointDirectoryPayloadType.html">"EndpointDirectoryPayloadType"</a>.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>endpoint.status</p></td>
<td style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>The search parameter <a href="https://hl7.org/fhir/endpoint.html#search">"status"</a> ensures, that only active endpoints are returned. If endpoints are needed, then only active endpoints have to be used/displayed. This has to be ensured by all clients. Please note that with this parameter resources with no active endpoints are not returned.</p></td>
</tr>
</tbody>
</table>

Response of this Request: [Search_PractitionerRole_complex](fhir-vzd-search-example-practitionerrole-complex.html)  
  

##### FHIR VZD Search - HealtcareService by telematikID

Search an organization with a telematikID:

``` text
GET [baseUrl]/search/HealthcareService?organization.active=true&_include=*&endpoint.status=active&organization.identifier=1-2arvtst-ap000052
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| \_include \* | All resources, linked to the "HealthcareService" resources of the search request are included in the search response. | endpoint.status |
| active | The search parameter ["status"](https://hl7.org/fhir/endpoint.html#search) ensures, that only active endpoints are returned. If endpoints are needed, then only active endpoints have to be used/displayed. This has to be ensured by all clients. Please note that with this parameter resources with no active endpoints are not returned. | organization.identifier |

Response of this Request: [Search_HealthcareService_telematikID](fhir-vzd-search-example-healthcareservice-telematikid.html)  
  

##### FHIR VZD Search results

The Client can manage the content of the FHIR search response with several parameters. In this section some examples are shown. The full list of parameters for managing search results can be found here: <https://www.hl7.org/fhir/search.html#return>  
  

###### \_include Parameter

The response of the 'FHIR VZD Search with "name" attribute' contains only resources of type "PractitionerRole".  
With the ["\_include"](https://www.hl7.org/fhir/search.html#revinclude) parameter also resources linked with the search result resources are returned:  
  

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&practitioner.name=Timjamin&_include=PractitionerRole:practitioner&_include=PractitionerRole:location&_include=PractitionerRole:endpoint&endpoint.status=active
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| practitioner.name | Timjamin | The string "Timjamin" is searched for attribute "name" of the "practitioner" resource. |
| \_include | PractitionerRole:practitioner | "practitioner" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:location | "location" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| \_include | PractitionerRole:endpoint | "endpoint" resources, linked to the "PractitionerRole" resources of the search request are included in the search response. |
| endpoint.status | active | The search parameter ["status"](https://hl7.org/fhir/endpoint.html#search) ensures, that only active endpoints are returned. If endpoints are needed, then only active endpoints have to be used/displayed. This has to be ensured by all clients. Please note that with this parameter resources with no active endpoints are not returned. |

Response of this Request: [Search_PractitionerRole_name_include](fhir-vzd-search-example-practitionerrole-name-include.html)  
  

###### \_summary Parameter - count the results

Using the parameter [\_summary](https://www.hl7.org/fhir/search.html#summary) the client can request the server to return only a portion of the resources:

``` text
GET [baseUrl]/search/PractitionerRole?practitioner.active=true&_summary=count
```

**Table Used search parameters**

| FHIR search parameter | Parameter Value | Explanation |
|------------------------|------------------------|------------------------|
| \_summary | count | only the number of the matching resources is returned |

Response of this Request: [Search_Result_count](fhir-vzd-search-example-result-count.html)  

##### Full-text search

The aim of the full-text search is to replace the cumbersome parameter-based search with a simple full-text search. By entering a simple search string, a user should be shown suitable results without having to know the technical internals of the underlying FHIR resources.  
  
The full-text search feature from HAPI is used and extended for the [\_text](https://www.hl7.org/fhir/search.html#_text) search parameter.  

- The HAPI/FHIR full-text search supports the search for texts in the base resource. This HAPI/FHIR full-text search can be used with the [\_content](https://www.hl7.org/fhir/search.html#_content) search parameter.  

- This HAPI/FHIR full-text search is extended in the following way to support also the full-text search for linked resources ([\_text](https://www.hl7.org/fhir/search.html#_text) search parameter).:

  1.  The values of the text attributes of all linked resources are stored in the \_text field of HealthcareSevice for organizations and PractitionerRole for people. This happens when indexing the attributes of all linked resources after data changes.

  2.  Because of this values in \_text field the HAPI full-text search will also match the values of the linked resources, which are stored in the \_text field of the main ressources.

###### Contents of the \_text attribute for organizations

The content of the \_text attribute is taken into account in the full-text search.

<table>
<caption>_text attribute for organizations</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Resource</th>
<th style="text-align: left;">Attribute</th>
<th style="text-align: left;">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Organization name</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>type.display<br />
type.code</p></td>
<td style="text-align: left;"><p>Name and code of institution type /<br />
Name and code of the provider type</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>HealthcareService</p></td>
<td style="text-align: left;"><p>specialty.display</p></td>
<td style="text-align: left;"><p>Type of the specialization <a href="ValueSet-HealthcareSpecialtyTypeVS.html">HealthcareService Specialties</a><br />
(technically the display values ​​of all codings stored in the attribute)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>HealthcareService</p></td>
<td style="text-align: left;"><p>type.display</p></td>
<td style="text-align: left;"><p>Type of the HealthcareService <a href="ValueSet-HealthcareServiceTypeVS.html">HealthcareService Types</a><br />
(technically the display values ​​of all codings stored in the attribute)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>HealthcareService</p></td>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Name assigned by the owner for the service</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.line</p></td>
<td style="text-align: left;"><p>Street including house number</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.city</p></td>
<td style="text-align: left;"><p>City</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.postalCode</p></td>
<td style="text-align: left;"><p>postalCode</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>identifier.value (Type Telematik_ID or DomainID)</p></td>
<td style="text-align: left;"><p>Telematik_ID and DomainID<br />
<br />
Only identifier codings from the code systems that are technically assigned to the telematics ID or the domain IDs should be used. These CodeSystems are:</p>
<p><a href="https://gematik.de/fhir/sid/telematik-id">https://gematik.de/fhir/sid/telematik-id</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-bsnr">http://fhir.de/StructureDefinition/identifier-bsnr</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-kzva">http://fhir.de/StructureDefinition/identifier-kzva</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-iknr">http://fhir.de/StructureDefinition/identifier-iknr</a></p></td>
</tr>
<tr>
<td style="text-align: left;"><p>HealthcareService</p></td>
<td style="text-align: left;"><p>identifier.value (Type Telematik_ID or DomainID)</p></td>
<td style="text-align: left;"><p>Telematik_ID and DomainID at HealthcareServices level. The mapping applies to healthcare services, this information is usually available in this attribute when several TelematikIDs are merged into one organization.<br />
<br />
Only identifier codings from the code systems that are technically assigned to the telematics ID or the domain IDs should be used. These CodeSystems are:</p>
<p><a href="https://gematik.de/fhir/sid/telematik-id">https://gematik.de/fhir/sid/telematik-id</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-bsnr">http://fhir.de/StructureDefinition/identifier-bsnr</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-kzva">http://fhir.de/StructureDefinition/identifier-kzva</a><br />
<a href="http://fhir.de/StructureDefinition/identifier-iknr">http://fhir.de/StructureDefinition/identifier-iknr</a></p></td>
</tr>
</tbody>
</table>

###### Contents of the \_text attribute for persons

The content of the \_text attribute is taken into account in the full-text search.

<table>
<caption>_text attribute for persons</caption>
<colgroup>
<col style="width: 33%" />
<col style="width: 33%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Resource</th>
<th style="text-align: left;">Attribute</th>
<th style="text-align: left;">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Practitioner name</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>qualification.display</p></td>
<td style="text-align: left;"><p>Name of the professional group (ProfessionalOID) /<br />
Name of the specialization</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.line</p></td>
<td style="text-align: left;"><p>Street including house number</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.city</p></td>
<td style="text-align: left;"><p>City</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Location</p></td>
<td style="text-align: left;"><p>address.postalCode</p></td>
<td style="text-align: left;"><p>postalCode</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>Practitioner</p></td>
<td style="text-align: left;"><p>identifier</p></td>
<td style="text-align: left;"><p>Telematik_ID</p></td>
</tr>
</tbody>
</table>

**Full-text search and normal search**

The full-text search can be combined with normal search parameters.

The \_text attribute of the main resource is used for the full-text search. That’s why the performance for full-text search is significantly better, i.e. for attributes from linked resources.  
If attributes are required in the search filter - which cannot be searched using the full-text search (see tables) - then they can be combined with a full-text search using normal FHIR search parameters.  
  
In this example the \_text full-text search parameter is used to search for the telematikID and the endpoint.status search parameter for active endpoints.

{% raw %}
``` text
{{fhir_server}}/search/HealthcareService?organization.active=true&_include=HealthcareService:organization&_include=HealthcareService:endpoint&_include=HealthcareService:location&_text="1-2arvtst-ap104233"&endpoint.status=active
```
{% endraw %}

**Interesting facts about indexing**

- Dot "." at the end of one word (e.g. Dr. or Str. )  
  When indexing, the period is removed because it is interpreted as the end of a sentence.

- Slash ( / ) (e.g. Arzt/Ärztin)  
  When indexing, two words are generated by the slash (e.g. Arzt/Ärztin, two words Arzt and Ärztin but not the word incl. / as "Arzt/Ärztin").  
  Therefore, “Arzt/Ärztin” is not found in the search.

**Simple full-text search**

Typically no complex search is needed by clients. For this reason, HAPI-FHIR defined special characters in the full-text search \_text attribute are ignored by default.  
  
In the current VZD FHIR 1.2.0-11

- the special characters “-” and “,” are automatically replaced by spaces

In the next FHIR VZD release the following extensions are planned

- Remove further special characters (dots with a following space)

- Standard use of a fuzzy full-text search

**Complex full-text search**

If the client wants to use the complex search this can be done by specifying the search parameter \_complexSearch=true.  
In this case, the HAPI-FHIR rules apply, some of them are explained below.

<div class="alert alert-warning" markdown="1">

**Important:** In complex full-text search, reserved characters are interpreted as operators. This applies in particular to comma `,`, which acts as an OR operator. Further reserved characters with special meaning include for example `+`, `-`, `|`, `"`, `(`, `)`, `*`, `~`.

As a consequence, search strings containing these characters can return broader results than expected.

**Solutions to handle commas and other reserved characters:**

1.  If you need exact multi-part phrase matching (e.g., address with commas), split into separate quoted terms:

    - `_text="Musterweg 10" "10178" "Berlin"+Mustermann&_complexSearch=true`

2.  Use the `:contains` modifier for more precise matching:

    - `_text:contains="Musterweg 10, 10178, Berlin"+Mustermann&_complexSearch=true`

3.  Remove commas from the search string and use space-separated terms (AND logic):

    - `_text=Musterweg 10 10178 Berlin Mustermann&_complexSearch=true`

Backslash escaping is not supported in the VZD-FHIR-Directory and will not work as expected.

</div>

**Characters with special meaning in the complex full-text search**  
Special characters can be used to specify search queries. For example, if you put the search query in quotation marks, only the results that exactly match the string will be shown. Additional symbols can be used to exclude or combine search terms, for example. Below are the signs:  
  

**Quotation marks ("…​")**  
If the search text is put in quotation marks, only results with the exact same text will be found.  

Special characters (which otherwise have a special meaning) within the quotation marks are interpreted as normal characters.  
For example, the telematikID should always be put in quotation marks for full-text searches. It contains characters like "-".  

<div class="alert alert-warning" markdown="1">

**Important:** Not all special characters are reliably treated as literals within quotation marks. In particular, the comma `,` continues to act as an OR operator even when enclosed in quotation marks.

Backslash escaping (e.g., `_text="Musterweg 10\, 10178\, Berlin"`) is not supported by the VZD-FHIR-Directory and returns no results.

**Recommended alternatives for exact phrase matching:**

1.  Use separate quoted terms without commas:

    - `_text="Musterweg 10" "10178" "Berlin"+Mustermann`

2.  Use the `:contains` modifier with proper quoting:

    - `_text:contains="Musterweg 10, 10178, Berlin"+Mustermann&_complexSearch=true`

**Examples:**

- `_text="Musterweg 10, 10178, Berlin"` – The commas are interpreted as OR operators, returning resources matching any part.

- `_text="Musterweg 10\, 10178\, Berlin"` – Does NOT work; returns no results.

</div>

A full-text search with a string will match all linked resource with this string in an indexed attribute, also if the search string is a substring in an indexed attribute.  
A search with \_text=Berlin will e.g. match resources with "city": "Bernau bei Berlin" or "line": \["Berlingeröder Str. 13"\].  
A search with \_text="Berlin" matches only resources with the exact string "Berlin" in the indexed attributes.  

Examples where the use of Quotation marks is necessary:  

- Search parameters with hyphens "-". For example the telematikID:  
  A telematikID looks like 1-1023410034573  
  In the full-text search this "-" is a NOT operation. Without Quotation marks a full-text search will not match correctly such a value. Use \_text="1-1023410034573"  
  An othe example is the street name, e.g. Karl-Marx-Straße  

- Search parameters with special characters. For example the dot "."

**AND operations (+ SPACE)**  
AND operations in search strings: The search strings are separated with the following characters

- "+" (Plus) e.g. string1+string2

- " " (Space) e.g. string1 string2

``` text
Examples: _text=Berlin "Organisation 1-2arvtst-ap000139"
          _text=Berlin +"Organisation 1-2arvtst-ap000139"
          _text=Berlin+"Organisation 1-2arvtst-ap000139"
```

All these searches match, if both strings are contained in the linked resources. In this expample "Berlin" is contained in the Location resource and "Organisation 1-2arvtst-ap000139" in the Organization name.  
  

**OR operations (,)**  
OR operations in search strings: The search strings are separated with the following characters

- "\|" (pipe) has to be URL-encoded e.g. string1%20%7C%20string2

- "," (comma) e.g. string1,string2

``` text
Examples: _text="1-2arvtst-ap104233"%20%7C%20"1-2arvtst-ap051582"
          _text="1-2arvtst-ap104233","1-2arvtst-ap051582"
```

All these searches match, if at least one of the strings is contained in the linked resources.  

\+ Example from operations: `_text="Musterweg 10, 10178, Berlin"+Mustermann` can lead to broader result sets because comma-separated parts are processed with OR semantics.  
Note: The use of the Or-operator decreases the search performance and should be avoided if possible.

**NOT operations (-)**  
For the NOT operation, the string must begin with "-" hyphen, e.g. -string1

``` text
Example: _text=Niedersachsen -Hannover
```

Matches, if string Niedersachsen is contained in the linked resources but not Hannover.  
  

**Fuzzy-Search (~)**  
~N after a word signifies edit distance (fuzziness), e.g. string~  
The optional number N is the [Levenshtein Edit Distance](https://en.wikipedia.org/wiki/Levenshtein_distance). See [Fuzziness](https://www.elastic.co/guide/en/elasticsearch/reference/current/common-options.html#fuzziness) for valid values and more information.

``` text
Example: _text=Coppenbruegge~
```

Matches, if string Coppenbruegge or similar strings are contained in the linked resources.  
This example matches e.g.

- Coppenbrügge

- Coppenbruegge

- Coppenbrüge

**Full-text search examples**  

| full-text-search-request | found | description |
|------------------------|------------------------|------------------------|
| \_text=Bessinger Str. 42 | nothing found | Because the dot "." has a special meaning, nothing is found. |
| \_text="Bessinger Str. 42" | Bessinger Str. 42 | Found, because the string with "." is in quotation marks. |
| \_text=Bessinger "Str." 42 | Bessinger Str. 42 | Found, because word with "." is in quotation marks. |
| \_text=Bessinger Str 42 | Bessinger Str. 42 | Found, because all tokens of the search string are contained, no special character is used in the search string and the tokens of the search string are combined with an AND " ". |
| \_text=Franz\*+Wallraf\*+Str\* | Franz-Wallraff-Str. 2 |  |
| \_text=Franz+Wallraf+Str | Franz-Wallraff-Str. 2 | Found, implicitly looking for the beginning of a word (Wallraf finds Wallraff) |
| \_text="Franz Wallraf Str" | nothing found | Because the exact search is for “Wallraf”. |
| \_text="Franz Wallraff Str" | Franz-Wallraff-Str. 2 |  |
| \_text=Franz+Wallraff+Str. | nothing found | Because the dot "." has a special meaning, nothing is found. |
| \_text=Franz-Wallraff-Str | nothing found | Hyphen is not interpreted as a search character here. It has a special meaning. |
| \_text="Franz-Wallraff-Str." | Franz-Wallraff-Str. 2 |  |
| \_text="Franz"+"Wallraff"+"Str." | Franz-Wallraff-Str. 2 |  |
| \_text=Aachen+Wallraf | Aachen 52078 Franz-Wallraff-Str. 2 |  |
| \_text="Aachen"+Wallraf | nothing found | Because of the quotation marks for the first word, the search is made for exactly for all words. |
| \_text="Aachen"+"Wallraf" | nothing found | The search is made for exactly for all words. |
| \_text="Aachen"+Wallraf\* | Aachen 52078 Franz-Wallraff-Str. 2 | The search is carried out exactly per word. With the \* at the end of Wallraf also Wallraff is found. |
| \_text="Aachen"+"Wallraf\*" | nothing found | A \* in quoted words is not interpreted as a wildcard. |
| \_text="aAChen"+wALlraf\* | Aachen 52078 Franz-Wallraff-Str. 2 | Upper and lower case letters are ignored. |

##### FHIR VZD Search - "near" search parameter for Location.position

Search for locations where the location.position is near to, or within a specified distance of, the provided coordinates expressed as \[latitude\]\|\[longitude\]\|\[distance\]\|\[units\].

``` text
GET [baseUrl]/search/HealthcareService?organization.active=true&location.near=50.1503|8.6168|10|km&_include=HealthcareService:location
```

**Please note that for the FHIR VZD "near" search all "near" search parameters (\[latitude\]\|\[longitude\]\|\[distance\]\|\[units\]) are mandatory.**  
The maximum distance is limited to 100 km.  

<div class="alert alert-info" markdown="1">

**Note:** This operation returns the search result without sorting. If you need a list of organizations sorted by distance, please use operation XXXXX.

</div>

##### FHIR VZD Search - read resources via its \[id\]

The FHIR VZD allows to read resources via its \[id\]

``` text
GET [base]/[type]/[id]

- base: The Service Base URL
- type: The name of a resource type (e.g. "Endpoint")
- id: The Logical Id of a resource
```

<div class="alert alert-warning" markdown="1">

**Important:** This operation returns the resource without checking the attributes "active" of the Organization or Practitioner resources or the "state" attribute of the Endpoint" resource. The client is responsible for filtering out inactive resources and resources referred by inactive resources (e.g. active endpoints refrred by an inactive organization or practitioner).

</div>

Some Examples:

{% raw %}
``` text
{{fhir_server}}/search/Location/869056f7-17e7-4d87-bb4e-3af5cbda3d7e
{{fhir_server}}/search/Organization/e6e4dee3-687b-4591-9f34-6a89efbbc8bb
{{fhir_server}}/search/Endpoint/c6ca0089-d2ea-40c2-ae54-966020ad2668
```
{% endraw %}

##### FHIR VZD Search - Checking active and status attribute

At the FHIR VZD interfaces /search and /fdv/search only those resources from the search result are allowed to be used for which the following conditions apply

- organization.active=true - All linked ressources (Organization, HealthcareService, Location, Endpoint) are allowed to be used only if the "active" attribute has value "true".

- practitioner.active=true - All linked ressources (Practitioner, PractitionerRole, Location, Endpoint) are allowed to be used only if the "active" attribute has value "true".

- endpoint.status=active - Endpoints are allowed to be used only if the "status" attribute has value "active". Attribute endpoint.status has no influence on the use of the other resources (Organization, HealthcareService, Practitioner, PractitionerRole, Location).

Depending from the used resourceType for the search operation the checks are performed partly by the FHIR VZD (according the search paramaters):

- resourceType HealthcareService - The check of the organization.active attribut is included in the search operation: "GET \[baseUrl\]/search/HealthcareService?organization.active=true"

- resourceType PractitionerRole - The check of the practitioner.active attribut is included in the search operation: "GET \[baseUrl\]/search/PractitionerRole?practitioner.active=true"

- resourceType Endpoint - The check of the endpoint.status attribut is included in the search operation: "GET \[baseUrl\]/search/Endpoint?status=active"

###### FHIR VZD Search - Checking active and status attribute - \_include

The operation can be extended by a search parameter e.g. endpoint.status=active. Then the FHIR VZD return all matching ressources with at least one endpoint in status "active". GET \[baseUrl\]/search/HealthcareService?organization.active=true&\_include=HealthcareService:organization&\_include=HealthcareService:endpoint&endpoint.status=active

``` text
GET [baseUrl]/search/HealthcareService?organization.active=true&endpoint.status=active&_include=HealthcareService:endpoint
```

But the \_include=HealthcareService:endpoint returns also the endpoints with other values in the "status" attribute. Therefore the client has to check the "status" attribut of all included endpoints and may only use the "active" endpoints.

###### FHIR VZD Search - Checking active and status attribute -individual endpoint loading

If \_include=HealthcareService:endpoint is not used in the search operation then the endpoints are not included in the search result. But the references to the endpoints are contained in the HealthcareService or PractitionerRole resource.

``` text
                "endpoint": [
                    {
                        "reference": "Endpoint/c6ca0089-d2ea-40c2-ae54-966020ad2668"
                    }
                ]
```

Then the endpoints can be loaded wit the id:

``` text
GET [baseUrl]/search/Endpoint/c6ca0089-d2ea-40c2-ae54-966020ad2668
```

For the endpoint the client has to check the "status" attribut and may only use the "active" endpoints.

###### FHIR VZD Search - Checking active and status attribute - Loading all "active" endpoints of one resource

If the client already found the HealthcareService or PractitionerRole resource and want to load all endpoints with "status" attribute containing value "active", it can use a FHIR VZD search operation like this:

``` text
GET [baseUrl]/search/Endpoint?status=active&_revinclude=HealthcareService:endpoint&_has:HealthcareService:endpoint:identifier=5ad211ed-cdde-4149-8e64-930e69e8a49e
```

- status=active - search for endpoints with status=active

- \_revinclude=HealthcareService:endpoint - Includes the HealthcareService refering to the endpoint

- \_has:HealthcareService:endpoint:identifier=5ad211ed-cdde-4149-8e64-930e69e8a49e - search for all endpoints refered in the HealthcareService with the defined identifier value

<div class="alert alert-warning" markdown="1">

**Important:** The client has to ensure, that the "active" attribute of the Organization or Practitioner resource has value "true".

</div>

### Recommendations for Optimizing FHIR Searches

For efficiency reasons, it is recommended to keep FHIR searches as short as possible, as each search query triggers a corresponding database query. Similar to SQL queries, optimizing search performance can significantly improve response times. The following measures are recommended:

- **Use of the `_text` search attribute**: This allows for full-text search optimization (see section on full-text search).

- **Separate location-based search from `_text` attribute usage**: This ensures a clear distinction between "search for a doctor in \<Location\>" and "search for Dr. \<Location\>."

- **Use `_include` for dependent sub-resources**: This reduces the number of additional queries needed to retrieve related data.

#### Example Query

The following is an example of an optimized FHIR search query:

``` text
GET https://fhir-directory-tu.vzd.ti-dienste.de/fdv/search/HealthcareService?organization.active=true
&_text=Mustermann
&_include=HealthcareService:organization
&_include=HealthcareService:location
```

### Special Case: Search by ProfessionOIDs in the ePA Context

Some clients use fdv-search to filter organizations by specific ProfessionOIDs. These queries often include a large number of OIDs combined with logical OR conditions. Such requests can cause significant runtime load during query execution.

As part of new requirement, it was decided to introduce internal query mapping for this use case. This allows the system to handle such searches more efficiently, providing significant performance improvements.

#### Example Query Transformation

**Input Query:**

``` text
https://fhir-directory-ref.vzd.ti-dienste.de/fdv/search/HealthcareService?organization.active=true&_include=HealthcareService:organization&_include=HealthcareService:location&_text=3-02.2.0000005004.16.738&organization.type=1.2.276.0.76.4.50,1.2.276.0.76.4.51,1.2.276.0.76.4.52,1.2.276.0.76.4.53,1.2.276.0.76.4.54,1.2.276.0.76.4.245,1.2.276.0.76.4.246,1.2.276.0.76.4.247,1.2.276.0.76.4.255,1.2.276.0.76.4.256,1.2.276.0.76.4.257
```

**Transformed Query:**

``` text
https://fhir-directory-ref.vzd.ti-dienste.de/fdv/search/HealthcareService?organization.active=true&_include=HealthcareService:organization&_include=HealthcareService:location&_text=3-02.2.0000005004.16.738&_tag=fdv-relevant
```

#### Technical Details

In alignment with the requirement ePA-AFO A_24306-02 (Constraint Management – Policy for authorized user groups and users), the following ProfessionOIDs are automatically enriched with a dedicated marker `_tag = "fdv-relevant"` (system = [https://gematik.de/fhir/directory/CodeSystem/ResourceTag](CodeSystem-ResourceTag.html)) during the LDAP synchronization process. Existing resources have been updated via a migration job.

Incoming search requests containing these ProfessionOIDs (excluding Diga) are automatically internally mapped to the flag. Any additional ProfessionOIDs that are transferred are discarded during the search. All other search parameters remain unchanged, ensuring transparent client behavior with improved performance.

#### Relevant ProfessionOIDs

| OID | Enriches fdv-relevant-Flag in ldap-synchronisation | Is required for fdv-search-mapping | Description |
|---------------|---------------|---------------|----------------------------|
| 1.2.276.0.76.4.50 | x | x | Arztpraxis |
| 1.2.276.0.76.4.51 | x | x | Zahnarztpraxis |
| 1.2.276.0.76.4.52 | x | x | Psychotherapeut |
| 1.2.276.0.76.4.53 | x | x | Krankenhaus |
| 1.2.276.0.76.4.54 | x | x | Apotheke |
| 1.2.276.0.76.4.245 | x | x | Betriebsstätte Gesundheits-, Kranken- und Altenpflege |
| 1.2.276.0.76.4.246 | x | x | Betriebsstätte Geburtshilfe |
| 1.2.276.0.76.4.247 | x | x | Betriebsstätte Physiotherapie |
| 1.2.276.0.76.4.255 | x | x | Betriebsstätte Öffentlicher Gesundheitsdienst |
| 1.2.276.0.76.4.256 | x | x | Betriebsstätte Arbeitsmedizin |
| 1.2.276.0.76.4.257 | x | x | Betriebsstätte Vorsorge- und Rehabilitation |
| 1.2.276.0.76.4.282 | x | x | DIGA (Digital Health Application) |
| 1.2.276.0.76.4.278 | x | x | Ergotherapiepraxis |
| 1.2.276.0.76.4.279 | x | x | Logopaedische Praxis |
| 1.2.276.0.76.4.280 | x | x | Podologiepraxis |
| 1.2.276.0.76.4.281 | x | x | Ernährungstherapeutische Praxis |

Note: The OID for representative roles (oid_versicherter) is currently not available and cannot be mapped.

### FHIR Operations - FHIR VZD endpoint /fdv/search

The aim of the search operations is not only to offer users an individual interface, according to specific needs. Instead of a universal approach, tailored search operations that are specifically tailored to different use cases are implemented.  
  
These optimized interfaces reduce the workload for users and enable simple interaction with the system.  
  
Hints for all operations

- All search parameters that are not marked "optional" are mandatory parameters and must be specified. If a mandatory parameter is missing, the FHIR VZD responds with error HTTP 400.

- These operations only support the search parameters specified here.

#### Pharmacy radius search (\_query=nearPharmacy)

FHIR operation with full-text search for pharmacies sorted by distance.  
  
Search for all organizations in the specified radius, sorted by distance, filtering for active and visible organizations and optionally

- filtering by address information if provided (location parameter),

- Full-Text search on the narrative data of the HealthcareService. Both a case-insensitive word component search (contains) and a fuzzy search based on the Levenshtein distance (default 2) of word components are carried out (text parameter),

- Search is carried out with maximum distance (see "distance" search parameter). If the specified parameter exceeds the configured value, the search radius is limited.

- filtering entries outside opening hours if they are stored in HealthcareServices. When comparing opening times defined with the target time defined by the current time and the target time defined by the "isOpenInMinutes" parameter, a configurable tolerance (default value: 1 min) is used to compensate for query and display latencies,

- filtering for active and visible organizations,

- filtering for Organisationen of type "https://gematik.de/fhir/directory/CodeSystem/OrganizationProfessionOID\|1.2.276.0.76.4.54" (pharmacy)

- filtering by specialty code(s) when one or more specialty parameters are provided ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)),

- filtering by characteristics code(s) when one or more characteristics parameters are provided ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)),

- the search result is reduced to the number of organizations, defined in the "\_count" parameter. The number of hits defined by the \_count parameter is limited to 1 or 100 if it is outside this range,

- the search result lists the linked resources Organization, HealthcareService and Location.

For specialty and characteristics, repeated usage of the same parameter is supported and combined with AND logic. Both parameters are provided as free-text input, but must contain valid codes from the relevant coding systems (for example `10`, `20`, `impfung`). Unknown values lead to no hits.

<div class="alert alert-info" markdown="1">

**Note:** Using additional optional parameters such as `specialty` and `characteristics` increases search complexity and can increase runtime. Depending on radius, combined filters, and additional parameters such as `text` and `isOpenInMinutes`, response times of several seconds are possible.

Observed examples:

- Around 2-3 seconds: `./fdv/search/HealthcareService?_query=near&latitude=47.9147&longitude=12.7191&distance=1&specialty=10`

- Around 5-6 seconds: `./fdv/search/HealthcareService?_query=nearPharmacy&latitude=47.9147&longitude=12.7191&distance=100&specialty=10&specialty=30&isOpenInMinutes=7322&text=Apo`

- In rare cases, runtimes up to around 8 seconds were observed.

Runtime behavior should be reviewed by implementing party.

</div>

**Table Pharmacy radius search parameters**

| Search parameter | Description | Data typ |
|------------------------|------------------------|------------------------|
| **latitude** | Latitude of the relevant coordinate. | number, double |
| **longitude** | Longitude of the relevant coordinate. | number, double |
| **distance** | Radius in km. Maximum radius ist limited to 100 km. | number, int |
| **text** (optional) | Search text, will be compared to full text attribute of FHIR resource. The search does not match the syntax for the “\_text” attribute defined in the FHIR standard. Instead, a case-insensitive word component search and a fuzzy search are carried out based on the Levenshtein distance (default 2) of word components. | String |
| **location** (optional) | Address information (city, zip code OR street). Only one type of information is supported in a search request. | String |
| **isOpenInMinutes** (optional) | Only entries that indicate opening times that are open in x minutes AND that have not maintained opening times. 0 can be delivered to receive the current opened organizations/pharmacies. | int |
| **specialty** (optional) | Code filter for specialty. The parameter can be used multiple times; all specified values are combined with AND logic ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)). | String |
| **characteristics** (optional) | Code filter for characteristics. The parameter can be used multiple times; all specified values are combined with AND logic ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)). | String |
| **\_count** (optional) | Desired number of search results. | int |

Output: Bundle of healthcare services sorted by distance as well as the associated organization and location resources.  
  

Example pharmacy radius search query:

{% raw %}
``` text
GET {{fhir_server}}/fdv/search/HealthcareService?_query=nearPharmacy
    &longitude=13.3912516
    &latitude=52.5128455
    &distance=10
    &_count=8
    &text=Botendienst
    &specialty=10
    &specialty=20
    &characteristics=parkmoeglichkeit
```
{% endraw %}

#### Organization radius search (\_query=near)

<div class="alert alert-info" markdown="1">

**Note:** This operation is similar to the Pharmacy radius search operation but allows to search for any kind of organization.

</div>

FHIR operation with full-text search for organizations sorted by distance.  
  
Search for all organizations in the specified radius, sorted by distance, filtering for active and visible organizations and optionally

- filtering by address information if provided (location parameter),

- Full-Text search on the narrative data of the HealthcareService. Both a case-insensitive word component search (contains) and a fuzzy search based on the Levenshtein distance (default 2) of word components are carried out (text parameter),

- Search is carried out with maximum distance (see "distance" search parameter). If the specified parameter exceeds the configured value, the search radius is limited.

- filtering entries outside opening hours if they are stored in HealthcareServices. When comparing opening times defined with the target time defined by the current time and the target time defined by the "isOpenInMinutes" parameter, a configurable tolerance (default value: 1 min) is used to compensate for query and display latencies,

- filtering for active and visible organizations,

- filtering for organizations of specified type (see search parameter "organization.type"),

- filtering by specialty code(s) when one or more specialty parameters are provided ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)),

- filtering by characteristics code(s) when one or more characteristics parameters are provided ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)),

- the search result is reduced to the number of organizations, defined in the "\_count" parameter. The number of hits defined by the \_count parameter is limited to 1 or 100 if it is outside this range,

- the search result lists the linked resources Organization, HealthcareService and Location.

For specialty and characteristics, repeated usage of the same parameter is supported and combined with AND logic. Both parameters are provided as free-text input, but must contain valid codes from the relevant coding systems (for example `10`, `20`, `impfung`). Unknown values lead to no findings.

<div class="alert alert-info" markdown="1">

**Note:** Using additional optional parameters such as `specialty` and `characteristics` increases search complexity and can increase runtime. Depending on radius, combined filters, and additional parameters such as `text` and `isOpenInMinutes`, response times of several seconds are possible.

Observed examples:

- Around 2-3 seconds: `./ti-fhir-provider/fdv/search/HealthcareService?_query=near&latitude=47.9147&longitude=12.7191&distance=1&specialty=10`

- Around 5-6 seconds: `./ti-fhir-provider/fdv/search/HealthcareService?_query=nearPharmacy&latitude=47.9147&longitude=12.7191&distance=100&specialty=10&specialty=30&isOpenInMinutes=7322&text=Apo`

- In rare cases, runtimes up to around 8 seconds were observed.

Runtime behavior should be reviewed by implementing party.

</div>

**Table Organization radius search parameters**

| Search parameter | Description | Data typ |
|------------------------|------------------------|------------------------|
| **latitude** | Latitude of the relevant coordinate. | number, double |
| **longitude** | Longitude of the relevant coordinate. | number, double |
| **distance** | Radius in km. Maximum radius ist limited to 100 km. | number, int |
| **text** (optional) | Search text, will be compared to full text attribute of FHIR resource. The search does not match the syntax for the “\_text” attribute defined in the FHIR standard. Instead, a case-insensitive word component search and a fuzzy search are carried out based on the Levenshtein distance (default 2) of word components. | String |
| **location** (optional) | Address information (city, zip code OR street). Only one type of information is supported in a search request. | String |
| **isOpenInMinutes** (optional) | Only entries that indicate opening times that are open in x minutes AND that have not maintained opening times. 0 can be delivered to receive the current opened organizations/pharmacies. | int |
| **specialty** (optional) | Code filter for specialty. The parameter can be used multiple times; all specified values are combined with AND logic ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)). | String |
| **characteristics** (optional) | Code filter for characteristics. The parameter can be used multiple times; all specified values are combined with AND logic ([VZD FHIR 1.2.0-17 and higher](https://wiki.gematik.de/spaces/DIRSERV/pages/577939788/Operative+betriebliche+Changes+inkl.+Release+Notes#Operative/betrieblicheChangesinkl.ReleaseNotes-VZDFHIR1.2.0-17)). | String |
| **\_count** (optional) | Desired number of search results. | int |
| **organization.type** (optional) | Comma separated list of codes from [OrganizationProfessionOID](https://simplifier.net/vzd-fhir-directory/organizationprofessionoid) | int |

Output: Bundle of healthcare services sorted by distance as well as the associated organization and location resources.  
  

Example pharmacy radius search query:

{% raw %}
``` text
GET {{fhir_server}}/fdv/search/HealthcareService?_query=near
    &longitude=13.3912516
    &latitude=52.5128455
    &distance=10
    &_count=8
    &organization.type=1.2.276.0.76.4.50
    &specialty=10
    &specialty=20
    &characteristics=parkmoeglichkeit
```
{% endraw %}
