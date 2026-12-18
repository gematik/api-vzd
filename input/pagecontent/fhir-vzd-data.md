### Classification of the document

#### Objective

This document describes how the interfaces of the FHIR directory service can be implemented and used on the client side.

#### Target group

The document is aimed at software developers who are involved in implementing a client of the FHIR directory service.

### Directory of people

This part of the directory contains information about persons.  
  
**Technical illustration - Directory of people**

{% include ClassDiagram.PractitionerDirectory.svg %}

#### Practitioner-Resource

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Attributes</strong><br />
</th>
<th style="text-align: left;"><strong>Value</strong><br />
</th>
<th style="text-align: left;"><strong>Cardinality</strong><br />
</th>
<th style="text-align: left;"><strong>Remark</strong><br />
</th>
<th style="text-align: left;"><strong>Sync from LDAP-VZD</strong><br />
</th>
<th style="text-align: left;"><strong>Changable by owner</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>id</p></td>
<td style="text-align: left;"><p>Logical id of this artifact</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.<br />
The only time that a resource does not have an id is when it is being submitted to the server using a create operation.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>If the resource was synchronized from LDAP, meta.tag is automatically set to "ldap".</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>identifier</p></td>
<td style="text-align: left;"><p>TelematikID</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>According FHIR Profil <a href="https://simplifier.net/packages/de.basisprofil.r4/1.3.2/files/564537">Identifier-Telematik-Id</a></p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>LANR</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Lifetime doctor number "Lebenslange Arztnummer".<br />
(Not yet used)</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>State of the resource</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Indicates whether the person is active or not. Inactive resources may not be found in the /search interface.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Name of the Practitioner</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Name of the Practitioner</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>gender</p></td>
<td style="text-align: left;"><p>Practitioner gender</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>birthDate</p></td>
<td style="text-align: left;"><p>Practitioner birthDate</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>photo</p></td>
<td style="text-align: left;"><p>Practitioner photo</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>qualification.code</p></td>
<td style="text-align: left;"><p>Coded representation of the qualification.</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>According to Practitioner.qualification.code in FHIR profile <a href="StructureDefinition-PractitionerDirectoryStrict.html">TIPractitionerQualificationVS</a></p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>communication</p></td>
<td style="text-align: left;"><p>Supported languages</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
</tbody>
</table>

Simplifier: [Practitioner-Resource](StructureDefinition-PractitionerDirectory.html)  
Example of a [Practitioner resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=Practitioner)  
  

#### PractitionerRole-Resource

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Attributes</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Value</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Cardinality</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Remark</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Sync from LDAP-VZD</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Changable by owner</strong><br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>id</p></td>
<td style="text-align: left;"><p>Logical id of this artifact</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.<br />
The only time that a resource does not have an id is when it is being submitted to the server using a create operation.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>If the resource was synchronized from LDAP, meta.tag is automatically set to "ldap".</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No (Must be set to "owner" for owner resources)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:holderID</p></td>
<td style="text-align: left;"><p><a href="StructureDefinition-holder-id-ex.html">Holder ID Extension</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Holder of this PractitionerRole. The holder can change or delete the PractitionerRole.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:ownerTelematikId</p></td>
<td style="text-align: left;"><p><a href="StructureDefinition-OwnerTelematikIdEx.html">OwnerTelematikIdEx</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Owner of this PractitionerRole. The owner can change or delete the PractitionerRole.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>practitioner</p></td>
<td style="text-align: left;"><p>Reference to Practitioner resource</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>A PractitionerRole is always created for the Practitioner.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>location</p></td>
<td style="text-align: left;"><p>Reference to location resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Address of the Practitioner.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>healthcareService</p></td>
<td style="text-align: left;"><p>Reference to healthcareService resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>The list of healthcare services that this worker provides for this role’s Organization/Location(s).</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes (see [gemSpec_VZD_FHIR_Directory#"5.6 Erstellen einer Verlinkungsanfrage",5.7,5.8])</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>organization</p></td>
<td style="text-align: left;"><p>Reference to organization resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Not yet used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>endpoint</p></td>
<td style="text-align: left;"><p>Reference to endpoint resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>One endpoint is created per KIM-/TIM-address.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>telecom</p></td>
<td style="text-align: left;"><p>A contact detail for the PractitionerRole</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
</tbody>
</table>

Simplifier: [PractitionerRole-Resource](StructureDefinition-PractitionerRoleDirectory.html)  
Example of a [PractitionerRole resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=PractitionerRole&sortBy=LastUpdateDate_desc)  
  

#### Location-Resource {#location-resource}

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Attributes</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Value</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Cardinality</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Remark</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Sync from LDAP-VZD</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Changable by owner</strong><br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>id</p></td>
<td style="text-align: left;"><p>Logical id of this artifact</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.<br />
The only time that a resource does not have an id is when it is being submitted to the server using a create operation.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Is set to "ldap" for all synchronized addresses from LDAP.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>This Element ist not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>description</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>This Element ist not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>address</p></td>
<td style="text-align: left;"><p>Address</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>The exact structure of the address can be found in the <a href="ldap2fhir-sync.html">LDAP sync mapping</a>.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>position</p></td>
<td style="text-align: left;"><p>The absolute geographic location</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>The absolute geographic location of the Location</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>managingOrganization</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>This Element ist not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>partOf</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>This Element ist not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
</tbody>
</table>

Simplifier: [Location-Resource](StructureDefinition-LocationDirectory.html)  
Example of a [Location resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=Location&sortBy=LastUpdateDate_desc)  
  

#### Endpoint-Resource {#endpoint-resource}

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Attributes</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Value</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Cardinality</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Remark</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Sync from LDAP-VZD</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Changable by owner</strong><br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Is set to "owner" for all endpoints, created by the owner of the VZD entry.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No (Must be set to "owner" for owner resources)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:endpointVisibility</p></td>
<td style="text-align: left;"><p><a href="CodeSystem-EndpointVisibilityCS.html">EndpointVisibilityCS</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Visibility of an Endpoint in the FHIR-VZD. This Extensions includes codes of use-cases im which this Endpoint SHALL not be visible.<br />
For example it can be used to hide the endpoint from a part of users.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:ownerTelematikId</p></td>
<td style="text-align: left;"><p><a href="StructureDefinition-OwnerTelematikIdEx.html">OwnerTelematikIdEx</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Owner of this endpoint. Only the owner can change or delete the endpoint.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>status</p></td>
<td style="text-align: left;"><p>state</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Endpoint status flag. Set by the owner to control the visibility of the endpoint.<br />
Possible values:<br />
active | suspended | error | off | entered-in-error | test</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>connectionType</p></td>
<td style="text-align: left;"><p>Type of the endpoint</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Values according to <a href="CodeSystem-EndpointDirectoryConnectionType.html">EndpointConnectionType</a></p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>name of the endpoint</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Name assigned by the owner.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>payloadType</p></td>
<td style="text-align: left;"><p>Type of use</p></td>
<td style="text-align: left;"><p>1..*</p></td>
<td style="text-align: left;"><p>For which processes the address can be used.<br />
According to <a href="ValueSet-EndpointPayloadTypeVS.html">EndpointPlayloadTypeVS</a>.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>address</p></td>
<td style="text-align: left;"><p>address (e.g. MX-ID, KIM mail address)</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Address of the endpoint in URL notation.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
</tbody>
</table>

Simplifier: [Endpoint-Resource](StructureDefinition-EndpointDirectory.html)  
Example of an [Endpoint resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=Endpoint&sortBy=LastUpdateDate_desc)  
  

### Directory of organizations

This part of the directory contains information about organizations.  
  
**Technical illustration - Directory of organizations**

{% include ClassDiagram.OrganizationDirectory.svg %}

#### Organization-Resource

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;"><strong>Attributes</strong><br />
</th>
<th style="text-align: left;"><strong>Value</strong><br />
</th>
<th style="text-align: left;"><strong>Cardinality</strong><br />
</th>
<th style="text-align: left;"><strong>Remark</strong><br />
</th>
<th style="text-align: left;"><strong>Sync from LDAP-VZD</strong><br />
</th>
<th style="text-align: left;"><strong>Changable by owner</strong><br />
</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>id</p></td>
<td style="text-align: left;"><p>Logical id of this artifact</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.<br />
The only time that a resource does not have an id is when it is being submitted to the server using a create operation.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>If the resource was synchronized from LDAP, meta.tag is automatically set to "ldap".</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No (Must be set to "owner" for owner resources)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>FdV</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>Indicates whether this organization can be authorized in the ePA FdV (code: "fdv-relevant"). This is set internally by the VZD based on Organization.type:profession. Searching using this flag replaces a search parameter that uses an OR operator for multiple OIDs (which should be avoided for performance reasons).</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:organizationVisibility</p></td>
<td style="text-align: left;"><p><a href="CodeSystem-OrganizationVisibilityCS.html">OrganizationVisibilityCS</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Visibility of an Organization in the FHIR-VZD. This Extensions includes codes of use-cases in which this Organization SHALL not be visible.<br />
Values</p>
<p>- <strong>hide-erezeptApp</strong>: The organization and linked ressources will be not returned in the /fdv/search interface</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>extension:ncpehCountryEx</p></td>
<td style="text-align: left;"><p><a href="StructureDefinition-OrganizationDirectory.html">National Contact Point of Health (NCPeH) Country Extension - Organization.extension:ncpehCountryEx</a></p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>The country for which the National Contact Point of Health (NCPeH) is responsible.<br />
Values: <a href="http://hl7.org/fhir/ValueSet/iso3166-1-2">Iso3166-1-2</a></p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td rowspan="4" style="text-align: left;"><p>identifier</p></td>
<td style="text-align: left;"><p>TelematikID</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>According FHIR Profil <a href="https://simplifier.net/packages/de.basisprofil.r4/1.3.2/files/564537">Identifier-Telematik-Id</a></p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>BSNR</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Betriebsstättennummer. Used in some sectors.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>KZVA</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>KZVAbrechnungsnummer</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>IKNR</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Institutionskennzeichen</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>active</p></td>
<td style="text-align: left;"><p>State of the resource</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Indicates whether the organization is active or not. Inactive resources may not be found in the /search interface.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td rowspan="2" style="text-align: left;"><p>type</p></td>
<td style="text-align: left;"><p>providerType</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>According to FHIR profile <a href="StructureDefinition-OrganizationDirectory.html">Organization.type:providerType</a><br />
Mandatory if it is not an Organization.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>profession</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Kind of organization. According to FHIR profile <a href="https://simplifier.net/vzd-fhir-directory/organizationprofessionoid">OrganiszationProfessionOID</a><br />
Mandatory if organization is not a provider</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Name of the Organization</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>Name is synchronized from LDAP VZD.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>alias</p></td>
<td style="text-align: left;"><p>Alternative name of the Organization</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>address</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Not used in the FHIR VZD</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>partOf</p></td>
<td style="text-align: left;"><p>Not used</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>Not yet used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>contact</p></td>
<td style="text-align: left;"><p>Contact for the organization for a certain purpose</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
</tbody>
</table>

Simplifier: [Organization-Resource](StructureDefinition-OrganizationDirectory.html)  
Example of a [Organization-Resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=Organization&sortBy=LastUpdateDate_desc)  
  

#### HealthcareService-Resource

<table>
<colgroup>
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 11%" />
<col style="width: 33%" />
<col style="width: 8%" />
<col style="width: 8%" />
</colgroup>
<tbody>
<tr>
<td style="text-align: left;"><p><strong>Attributes</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Value</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Cardinality</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Remark</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Sync from LDAP-VZD</strong><br />
</p></td>
<td style="text-align: left;"><p><strong>Changable by owner</strong><br />
</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>id</p></td>
<td style="text-align: left;"><p>Logical id of this artifact</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.<br />
The only time that a resource does not have an id is when it is being submitted to the server using a create operation.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>meta.tag</p></td>
<td style="text-align: left;"><p>Origin</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>If the resource was synchronized from LDAP, meta.tag is automatically set to "ldap".</p></td>
<td style="text-align: left;"><p>Yes (Set to "ldap" for synchronized resources)</p></td>
<td style="text-align: left;"><p>No (Must be set to "owner" for owner resources)</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>identifier</p></td>
<td style="text-align: left;"><p>TelematikID</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>According FHIR Profil <a href="https://simplifier.net/packages/de.basisprofil.r4/1.3.2/files/564537">Identifier-Telematik-Id</a></p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>providedBy</p></td>
<td style="text-align: left;"><p>Organization</p></td>
<td style="text-align: left;"><p>1..1</p></td>
<td style="text-align: left;"><p>A HeathcareService is always created for an organization.<br />
Owner resources must necessarily reference the resource synchronized by LDAP.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>category</p></td>
<td style="text-align: left;"><p>Category of service being performed or delivered</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>Only used for the "NCPeH Fachdienst" in the FHIR VZD (code: "1.2.276.0.76.4.292").</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>type</p></td>
<td style="text-align: left;"><p>Type of service that may be delivered or performed</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Type of service according to HealthcareServiceTypeVS <a href="ValueSet-HealthcareServiceTypeVS.html">https://simplifier.net/vzd-fhir-directory/healthcareservicetypevs</a><br />
Owners are allowed to assign a subset of the values ​​defined by the LDAP VZD synchronized resource (available with FHIR VZD Release 1.2.0-9).</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>speciality</p></td>
<td style="text-align: left;"><p>speciality</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>According to <a href="ValueSet-HealthcareSpecialtyTypeVS.html">HealthcareServiceSpecialityVS</a>.<br />
For pharmacies it contains the specialities according <a href="CodeSystem-PharmacyHealthcareSpecialtyCS.html">https://simplifier.net/vzd-fhir-directory/pharmacyhealthcarespecialtycs</a> (e.g. Handverkauf, Versand, Botendienst,…​).<br />
For all HealthcareServices it may contain the specialities according to <strong>ServiceType</strong> (<a href="http://terminology.hl7.org/CodeSystem/service-type">http://terminology.hl7.org/CodeSystem/service-type</a>).<br />
<br />
</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No, Yes for pharmacies, Yes for owner-resources</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>location</p></td>
<td style="text-align: left;"><p>Reference to location resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>See <a href="#location-resource">Location-Resource</a>.<br />
Not allowed for owner resources.</p></td>
<td style="text-align: left;"><p>Yes</p></td>
<td style="text-align: left;"><p>No</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>name</p></td>
<td style="text-align: left;"><p>Name of the HealthcareService</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Description of service as presented to a consumer while searching.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes for owder resources.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>telecom</p></td>
<td style="text-align: left;"><p>A contact detail for the organization</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Is used for pharmacies. May contain website, email, telephone, fax.<br />
For other organizations: Not used in the FHIR VZD.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes for pharmacies.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>coverageArea.extension:<br />
serviceCoverageArea</p></td>
<td style="text-align: left;"><p>Delivery area of the service.</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>Is used for pharmacies.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>characteristic</p></td>
<td style="text-align: left;"><p>Collection of characteristics (attributes)</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>According to <a href="ValueSet-healthcareservice-technical-characteristic-vs.html">https://simplifier.net/vzd-fhir-directory/healthcareservice-technical-characteristic-vs</a><br />
E.g. used for the eRezept (eRX Token Receiver is taken from the ApoVZD / pharmacy portal)<br />
and can also show some physical characteristic <a href="ValueSet-PhysicalFeaturesHealthCareServiceVS.html">https://simplifier.net/vzd-fhir-directory/physicalfeatureshealthcareservicevs</a>.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes for pharmacies.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>communication</p></td>
<td style="text-align: left;"><p>The language that this service is offered in</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes for pharmacies.</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>appointmentRequired</p></td>
<td style="text-align: left;"><p>If an appointment is required for access to this service</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availableTime</p></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Times the Service Site is available. More detailed availability information may be provided in the subordinate attributes.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availableTime.daysOfWeek</p></td>
<td style="text-align: left;"><p>day(s)</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>Indicates which days of the week are available between the start and end Times.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availableTime.availableStartTime</p></td>
<td style="text-align: left;"><p>Opening time of day</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>The opening time of day. Note: If the AllDay flag is set, then this time is ignored.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availableTime.availableEndTime</p></td>
<td style="text-align: left;"><p>Closing time of day</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>The closing time of day. Note: If the AllDay flag is set, then this time is ignored.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availableTime.extension:specialOpeningTimes</p></td>
<td style="text-align: left;"><p>Special opening times</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p><a href="StructureDefinition-SpecialOpeningTimesEX.html">SpecialOpeningTimesEX</a>E.g. emergency service (Notdienst)</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>availabilityExceptions</p></td>
<td style="text-align: left;"><p>Description of availability exceptions</p></td>
<td style="text-align: left;"><p>0..1</p></td>
<td style="text-align: left;"><p>A description of site availability exceptions, e.g. public holiday availability.</p></td>
<td style="text-align: left;"><p>No</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
<tr>
<td style="text-align: left;"><p>endpoint</p></td>
<td style="text-align: left;"><p>Reference to endpoint resource</p></td>
<td style="text-align: left;"><p>0..*</p></td>
<td style="text-align: left;"><p>See <a href="#endpoint-resource">Endpoint-Resource</a>.<br />
One endpoint is created per address (e.g. TIM-MXID, KIM-mail address).</p></td>
<td style="text-align: left;"><p>No (TIM-address)</p></td>
<td style="text-align: left;"><p>Yes</p></td>
</tr>
</tbody>
</table>

Simplifier: [HealthcareService-Resource](StructureDefinition-HealthcareServiceDirectory.html)  
Example of a [HealthcareService-Resource](https://simplifier.net/vzd-fhir-directory/~resources?category=Example&exampletype=HealthcareService&sortBy=LastUpdateDate_desc)  
  

#### Location-Resource in organization directory

See [Location-Resource](#location-resource)

#### Endpoint-Resource in organization directory

See [Endpoint-Resource](#endpoint-resource)

### Use of the data model in applications

#### eRezept

Overview of the special data for the eRezept application.

##### Kind of organization/pharmacy

The kind of organization is stored in the Organization.type attribute. For pharmacies the following codes from [Organization.type:profession](StructureDefinition-OrganizationDirectory.html) are relevant:

- 1.2.276.0.76.4.54 Öffentliche Apotheke

- 1.2.276.0.76.4.55 Krankenhausapotheke

- 1.2.276.0.76.4.56 Bundeswehrapotheke

##### Services of the pharmacy

The services of the pharmacy is stored in the HealthcareService.specialty attribute. For pharmacies the codes from [PharmacyHealthcareSpecialityCS](CodeSystem-PharmacyHealthcareSpecialtyCS.html) are relevant.  
  
The ability of the pharmacy to receive eRX Token is encoded in an attribute HealthcareService.characteristic. The codes are contained here [HealthCareServiceCharacteristicVS](ValueSet-HealthcareSpecialtyTypeVS.html)  
  
**Note**: An organization can create additional HealthcareServices itself. The HealthcareService with the pharmacy services can be recognized by the attribute "meta.tag" = "ldap".

##### opening hours

The opening times of pharmacies are stored in the HealthcareService.availableTime attribute.  
Exceptions to these opening times are described in HealthcareService.availabilityExceptions.  
  
**Note**: An organization can create additional HealthcareServices itself. The HealthcareService with the opening hours of the pharmacy can be recognized by the attribute "meta.tag" = "ldap".  
  
The opening times attributes in the Location resources are not used.  
  
Example for opening times

``` text
"availableTime": [
        {
            "daysOfWeek": [
                "mon"
            ],
            "availableStartTime": "08:00:00",
            "availableEndTime": "13:00:00"
        },
        {
            "daysOfWeek": [
                "mon"
            ],
            "availableStartTime": "14:30:00",
            "availableEndTime": "18:30:00"
        },
        {
            "daysOfWeek": [
                "tue"
            ],
            "availableStartTime": "08:00:00",
            "availableEndTime": "13:00:00"
        },
        {
            "daysOfWeek": [
                "tue"
            ],
            "availableStartTime": "14:30:00",
            "availableEndTime": "18:30:00"
        },
        {
            "daysOfWeek": [
                "wed"
            ],
            "availableStartTime": "08:00:00",
            "availableEndTime": "13:00:00"
        },
        {
            "daysOfWeek": [
                "thu"
            ],
            "availableStartTime": "08:00:00",
            "availableEndTime": "13:00:00"
        },
        {
            "daysOfWeek": [
                "thu"
            ],
            "availableStartTime": "14:30:00",
            "availableEndTime": "18:30:00"
        },
        {
            "daysOfWeek": [
                "fri"
            ],
            "availableStartTime": "08:00:00",
            "availableEndTime": "13:00:00"
        },
        {
            "daysOfWeek": [
                "fri"
            ],
            "availableStartTime": "14:30:00",
            "availableEndTime": "18:00:00"
        },
        {
            "daysOfWeek": [
                "sat"
            ],
            "availableStartTime": "09:00:00",
            "availableEndTime": "12:30:00"
        }
    ],
```

##### Geographic location

The absolute geographic location of pharmacies are stored in the Location.position attribute.  
The Location.position.longitude and Location.position.latitude attributes are used, Location.position.altitude is not used.  
  
Example for Location.position

``` text
    "position": {
        "latitude": 52.51630,
        "longitude": 13.37796
    }
```
