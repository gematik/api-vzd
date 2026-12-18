### Classification of the document

#### Objective

This document describes how the different authentication interfaces of the FHIR directory service can be used to obtain access_tokens.

#### Target group

The document is aimed at software developers who are involved in implementing a client of the FHIR directory service and need access_tokens to interact with the API.

#### Overview about FHIR VZD endpoints and needed Authentication

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 80%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Endpoint</th>
<th style="text-align: left;">Authentication</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><p>search</p></td>
<td style="text-align: left;"><ul>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-for-the-search-endpoint-with-your-homeserver-login">TIM Homeserver Login (isInsurance=false → HBA owner)</a></p></li>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-for-the-owner-endpoint-as-an-user">Authentication via HBA/SMC-B</a></p></li>
<li><p>All Tokens from "owner" endpoint</p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p>fdv/search</p></td>
<td style="text-align: left;"><ul>
<li><p><a href="https://gemspec.gematik.de/docs/gemSpec/gemSpec_VZD_FHIR_Directory/latest/#4.2.1.5">Application provider Client Credentials (Service-Authenticate)</a><br />
</p></li>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-for-the-search-endpoint-with-your-homeserver-login">TIM Homeserver Login (isInsurance=true → eGK owner/Versicherter)</a></p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p>owner</p></td>
<td style="text-align: left;"><ul>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-with-an-regservice-openid-token">TIM RegService-OpenID-Token</a></p></li>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-for-the-owner-endpoint-as-an-user">Authentication via HBA/SMC-B</a></p></li>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-as-holder">Holder Client Credentials</a></p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><a href="openapi-vzd-tim-provider-services.html">tim-provider-services</a></p></td>
<td style="text-align: left;"><ul>
<li><p><a href="fhir-vzd-authenticate.html#authenticate-for-the-provider-api">TIM provider Client Credentials</a></p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><a href="openapi-fhir-vzd-certificates.html">certificates</a></p></td>
<td style="text-align: left;"><ul>
<li><p>Token from "search", "fdv/search" or "owner" endpoint.</p></li>
</ul></td>
</tr>
<tr>
<td style="text-align: left;"><p><a href="openapi-fhir-vzd-fachliches-log.html">log</a></p></td>
<td style="text-align: left;"><ul>
<li><p>Token from "owner" endpoint.</p></li>
</ul></td>
</tr>
</tbody>
</table>

### FHIRDirectoryAuthenticationAPIs

#### Authenticate for the search endpoint with your Homeserver Login

To use this authentication flow the homeservers userinfo endpoint has to be accessible for the vzd-fhir-directory.  
  
With the following procedure an access token can be obtained:

**Get authentication methods supported by the Matrix homeserver**

``` text
 curl -X GET "[Matrix homeserver url]/_matrix/client/v3/login"
```

The request returns the supported authentication methods

``` text
200
{
  "flows": [
    {
      "type": "m.login.password"
    },
    {
      "type": "m.login.application_service"
    },
    {
      "type": "uk.half-shot.msc2778.login.application_service"
    }
  ]
}
```

**Perform login and get Matrix Access Token**

The login operation depends from the selected authentication methods which can be dependent from the used environment.

``` text
curl -X POST "[Matrix homeserver url]/_matrix/client/v3/login" \
    -H "Content-Type: application/json" \
    -d @- << EOF
{
  "type": "m.login.password",
  "user": "username",
  "password": "password of the user"
}
EOF
```

The request returns a matrix access_token

``` text
200
{
  "user_id": "username",
  "access_token": "syt_ZXR0cjAy_JVJehocKZFlYyRbtTdiz_18uj52",
  "home_server": "matix.home.server.de",
  "device_id": "ABCDEFGHIJ"
}
```

<details open markdown="1">
<summary>Search-Acccesstoken Flow</summary>

{% include SequenceDiagram.FHIR-Directory.search_auth.svg %}

</details>

**\[01\] Request a Matrix OpenID Token**

``` text
curl -X POST "[Matrix homeserver url]/_matrix/client/v3/user/{user_id}/openid/request_token?access_token=syt_ZXR0cjAy_JVJehocKZFlYyRbtTdiz_18uj52" \
    -H "Content-Type: application/json" \
    -d @- << EOF
{}
EOF
```

In this operation the "username" has to be replaced with the user_id received in the response above.  
For the access_token parameter the access_token returned in the response above has to be used.  
  
**\[02\] The request returns a matrix access_token**

``` text
200
{
  "access_token": "zbKsYFDoZBWcKJMylLjCcMcR",
  "token_type": "Bearer",
  "matrix_server_name": "matix.home.server.de",
  "expires_in": 3600
}
```

**\[03\] Get the access token from the FHIR-Directory**

``` text
curl -X GET "[FHIRbaseUrl]/tim-authenticate?mxId=matrix.dev.service-ti.de" \
    -H "X-Matrix-OpenID-Token: zbKsYFDoZBWcKJMylLjCcMcR"
```

For the X-Matrix-OpenID-Token parameter the access_token aquired by the "Request Matrix OpenID Token" operation has to be used.  
  
**\[08\] The request returns a access token from the FHIR-Directory**

``` text
200
{
  "access_token":
"eyJ0eXAiOiJKV1QiLCJhbGciOiJFUzI1NiJ9.e2lzcyI6Imh0dHBzOi8vZmhpci1kaXJlY3RvcnktdGVzdC52emQudGktZGllbnN0ZS5kZS90aW0tYXV0aGVudGljYXRlIiwiYXVkIjoiaHR0cHM6Ly9maGlyLWRpcmVjdG9yeS10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlL3NlYWNoIiwic3ViIjoiQGFiY2RlOm1hdHJpeC5kZXYuc2VydmljZS10aS5kZSIsImlhdCI6MTY2NDEyMjY3MywiZXhwIjoxNjY0MjA5MDczfQ.CoTwrZmZJyfVYVJFD068QJNFo0YLemhfPVER_lW5h3MU2hgoiSj1lkD6yDHPDQAs4JJ6PlBWIUHtoGoYAwVOVw",
  "token_type": "bearer",
  "expires_in": 86400
}
```

<div class="alert alert-info" markdown="1">

**Tip:** Please note, that this example access token has an invalid signature (sub claim anonymized).

</div>

The access token is a JWT with the following structure:

``` text
Header:
{
  "typ": "JWT",
  "alg": "ES256"
}

Payload:

{
 "iss": "https://fhir-directory-tu.vzd.ti-dienste.de/tim-authenticate\",
 "aud": "https://fhir-directory-tu.vzd.ti-dienste.de/search",
 "sub": "@abcde:matrix.dev.service-ti.de",
 "iat": 1664122673,
 "exp": 1664209073
 }

Signature:
...
```

For search examples see: [Search Examples](fhir-vzd-search.html)

##### How is the correct URL created to request the userinfo endpoint?

1\. When a domain is added to the federation list the vzd-fhir directory will query

``` text
<Domain>:443/.well-known/matrix/server
```

<div class="alert alert-info" markdown="1">

**Note:** In case the well-known document is provided by another domain, because redirects are used. The domains used in the redirects must be added to the allowlist of the firewall that protects the vzd-fhir directory. Please use [Federation API](fhir-vzd-provider.html#example-for-adding-a-domain-with-redirects) to add your redirect domains.

</div>

2\. The vzd-fhir directory extracts the url and port value of m.server

3\. After a configured interval (24h at the moment) the discovery process is repeated and changes regarding the url or port are stored.

4\. When a request is made to the /tim-authenticate endpoint the vzd-fhir directory uses the stored url and port to create the full userinfo endpoint url.

<div class="alert alert-info" markdown="1">

{% raw %}**Note:** The call made to the tim-authenticate endpoint i.e. {{fhir_server}}/tim-authenticate?mxId={{matrix_domain}} must contain the domain that is used in the federation list. (Not the discovered one, which will be looked up and used for the request to the userinfo endpoint. i.e. "https://{url from discovery}:{port from discovery}/\_matrix/federation/v1/openid/userinfo?access_token={value of X-Matrix-OpenID-Token header field in /tim-authenticate request}"){% endraw %}

</div>

#### Authenticate for the provider API

To use the TIM-PROVIDER-API, a corresponding TIM-Provider-API Token is needed. The following sequence diagram shows the flow to obtain such a token

<details open markdown="1">
<summary>Search-Acccesstoken Flow</summary>

{% include SequenceDiagram.FHIR-Directory.tim_provider_auth.svg %}

</details>

**\[01\] With the following request a ti-provider-accesstoken can be obtained:**  
(The Authorization string contains the base64 encoded client credentials.)

``` text
 curl -X POST "[baseUrl]:9443/auth/realms/TI-Provider/protocol/openid-connect/token" \
      -H "Content-Type: application/x-www-form-urlencoded" \
      -H "Authorization: Basic VElNUHJvdmlkZXI6YjEyMzMxZTktYWJjZC00NTY3LTZhaWUtZGY4ZTY4Y2E0ZmZj=" \
      -d @- << EOF
grant_type=client_credentials
EOF
```

**\[03\] The request returns a ti-provider-accesstoken.**

``` text
{
 "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJiMkJXT0w2dmN2QjluMjhnYVRwQ19fQllnXzI1aDljMkN2UGVXbmFGYUVNIn0.eyJqdGkiOiI5YjFkYjQ2ZC0yOThmLTQ0ZGItOTQ3ZC0wODdmYTNkYjQ2YzMiLCJleHAiOjE2Nzg4NjcwMjQsIm5iZiI6MCwiaWF0IjoxNjc4ODY2NzI0LCJpc3MiOiJodHRwOi8vYXV0aC10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlOjk0NDMvYXV0aC9yZWFsbXMvVEktUHJvdmlkZXIiLCJzdWIiOiI2MWJjODJiOC0yN2VlLTRkMDUtYTc0OC1iNmQ3Zjc4NDk4ZmIiLCJ0eXAiOiJCZWFyZXIiLCJhenAiOiJnZW1hdGlrIiwiYXV0aF90aW1lIjowLCJzZXNzaW9uX3N0YXRlIjoiMjg4NTc4MDgtNWIyNS00NWJhLWIzMDEtOGVkYjQzNTA4Mzc4IiwiYWNyIjoiMSIsInNjb3BlIjoidGktcHJvdmlkZXIiLCJjbGllbnRJZCI6ImdlbWF0aWsiLCJjbGllbnRIb3N0IjoiMTcyLjI0LjQ2LjEwIiwiY2xpZW50QWRkcmVzcyI6IjE3Mi4yNC40Ni4xMCJ9.LUbOr4XlICADdYuyT_SgviTBdXkSKdXQ43Fnp9VF7lr71Zrf0ELWiXkr1SplrMUmJrrbff8SaEzZTyy9Fx32xFTJnkX_Dw3uugbWXcARC-895lotzJ1Je4CJZSNSUSv4m6e86M8L7dfXjXxrbPAh4hH8IFWpudgF0mPG12VQMhaupJu13o2gIzB1GL7dk567_RVWXML8hi4ib6DT5dgZjIHFKKSAeuw99Xq0m1XdkwPCL9t8aIemY9lShQ2obvj70C8jBaIjquNGAScIrn3oTTLXs54XBN-t839M5wU0fxpwwHhuaDpRF-uLmPdQA3zE7MCNJYXkzl9nWdh2dLD31w",
  "expires_in":300,
  "refresh_expires_in":1800,
  "refresh_token":
 "eyJhbGciOiJIUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICIwMjk2NzMzNC1hOGJhLTQyNWYtYWQyOC1jYzAyOWE4YThhZDAifQ.eyJqdGkiOiIxMGY4ZjAyNi1iMzA1LTRjYmMtOWU4Yi1hZWE5MWY0YTRiMTciLCJleHAiOjE2Nzg4Njg1MjQsIm5iZiI6MCwiaWF0IjoxNjc4ODY2NzI0LCJpc3MiOiJodHRwOi8vYXV0aC10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlOjk0NDMvYXV0aC9yZWFsbXMvVEktUHJvdmlkZXIiLCJhdWQiOiJodHRwOi8vYXV0aC10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlOjk0NDMvYXV0aC9yZWFsbXMvVEktUHJvdmlkZXIiLCJzdWIiOiI2MWJjODJiOC0yN2VlLTRkMDUtYTc0OC1iNmQ3Zjc4NDk4ZmIiLCJ0eXAiOiJSZWZyZXNoIiwiYXpwIjoiZ2VtYXRpayIsImF1dGhfdGltZSI6MCwic2Vzc2lvbl9zdGF0ZSI6IjI4ODU3ODA4LTViMjUtNDViYS1iMzAxLThlZGI0MzUwODM3OCIsInNjb3BlIjoidGktcHJvdmlkZXIifQ.FlfHbsFoC26fcwVzsQ4-m_D7ZaKigWvP7We-X5IlBaA",
  "token_type":"bearer",
  "not-before-policy":0,
  "session_state":"28857808-5b25-45ba-b301-8edb43508378",
  "scope":"ti-provider"
}
```

**\[04\] Exchange the ti-provider-accesstoken for the tim-providerAPI-accesstoken**

``` text
curl -X GET "[baseUrl]/ti-provider-authenticate" -H "Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJiMkJXT0w2dmN2QjluMjhnYVRwQ19fQllnXzI1aDljMkN2UGVXbmFGYUVNIn0.eyJqdGkiOiI5YjFkYjQ2ZC0yOThmLTQ0ZGItOTQ3ZC0wODdmYTNkYjQ2YzMiLCJleHAiOjE2Nzg4NjcwMjQsIm5iZiI6MCwiaWF0IjoxNjc4ODY2NzI0LCJpc3MiOiJodHRwOi8vYXV0aC10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlOjk0NDMvYXV0aC9yZWFsbXMvVEktUHJvdmlkZXIiLCJzdWIiOiI2MWJjODJiOC0yN2VlLTRkMDUtYTc0OC1iNmQ3Zjc4NDk4ZmIiLCJ0eXAiOiJCZWFyZXIiLCJhenAiOiJnZW1hdGlrIiwiYXV0aF90aW1lIjowLCJzZXNzaW9uX3N0YXRlIjoiMjg4NTc4MDgtNWIyNS00NWJhLWIzMDEtOGVkYjQzNTA4Mzc4IiwiYWNyIjoiMSIsInNjb3BlIjoidGktcHJvdmlkZXIiLCJjbGllbnRJZCI6ImdlbWF0aWsiLCJjbGllbnRIb3N0IjoiMTcyLjI0LjQ2LjEwIiwiY2xpZW50QWRkcmVzcyI6IjE3Mi4yNC40Ni4xMCJ9.LUbOr4XlICADdYuyT_SgviTBdXkSKdXQ43Fnp9VF7lr71Zrf0ELWiXkr1SplrMUmJrrbff8SaEzZTyy9Fx32xFTJnkX_Dw3uugbWXcARC-895lotzJ1Je4CJZSNSUSv4m6e86M8L7dfXjXxrbPAh4hH8IFWpudgF0mPG12VQMhaupJu13o2gIzB1GL7dk567_RVWXML8hi4ib6DT5dgZjIHFKKSAeuw99Xq0m1XdkwPCL9t8aIemY9lShQ2obvj70C8jBaIjquNGAScIrn3oTTLXs54XBN-t839M5wU0fxpwwHhuaDpRF-uLmPdQA3zE7MCNJYXkzl9nWdh2dLD31w"
```

**\[06\] This request returns the tim-providerAPI-accesstoken.**

``` text
{
 "access_token":
 "eyJ0eXAiOiJKV1QiLCJhbGciOiJFUzI1NiJ9.eyJpc3MiOiJodHRwczovL2ZoaXItZGlyZWN0b3J5LXRlc3QudnpkLnRpLWRpZW5zdGUuZGUvdGktcHJvdmlkZXItYXV0aGVudGljYXRlIiwiYXVkIjoiaHR0cHM6Ly9maGlyLWRpcmVjdG9yeS10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlL3RpbS1wcm92aWRlci1zZXJ2aWNlcyIsInN1YiI6ImdlbWF0aWsiLCJpYXQiOjE2Nzg4NzI5NjAsImV4cCI6MTY3ODk1OTM2MCwiY2xpZW50SWQiOiJnZW1hdGlrIn0.hZDJXa-l1OK_B2NE54znl5FYWa5mW01Fw7LOiDo2kNIJOx2HPDCnEqxixd-7m9L34wq8WE4qVaA9jB6BNwX7qw",
  "client_id":"gematik",
  "token_type":"bearer",
  "expires_in":86400
}
```

For provider api usage examples see: [Provider Examples](fhir-vzd-provider.html)

#### Authenticate for the owner endpoint as an organization

To use the API operations, a corresponding TI-Provider API Token from the FHIRDirectoryAuthorizationService must be available.  
  
With the following operation an access token can be obtained:

##### Authenticate with an RegService-OpenID-Token

One way to authenticate an organization is the possibility to exchange an RegService-OpenID-Token for an owneraccess-token.

The RegService-OpenID-Token must have the following structure:

<details markdown="1">
<summary>RegService-OpenID-Token structure</summary>

``` json
HEADER
{
  "alg": "BP256R1",
  "typ": "JWT",
  "x5c": [
     "<X.509 Sig-Cert, base64-encoded DER>"
 ]
}
PAYLOAD
{
  "sub": "1234567890",
  "iss": "<url des Registrierungs-Dienst-Endpunkts, über den das Token ausgestellt wurde>",
  "aud": "https://vzd-fhir-directory.vzd.ti-dienste.de/owner-authenticate",
  "professionOID": "<professionOID der Organisation>",
  "idNummer": "<telematikID der Organisation>",
  "iat": "1516239022",
  "exp": "1516239022"
}
```

</details>

The RegService-OpenID-Token can be exchanged for an owneraccess-token

``` text
curl -X GET "[baseUrl]/owner-authenticate" -H "Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCIgOiAiSldUIiwia2lkIiA6ICJiMkJXT0w2dmN2QjluMjhnYVRwQ19fQllnXzI1aDljMkN2UGVXbmFGYUVNIn0.eyJqdGkiOiI5YjFkYjQ2ZC0yOThmLTQ0ZGItOTQ3ZC0wODdmYTNkYjQ2YzMiLCJleHAiOjE2Nzg4NjcwMjQsIm5iZiI6MCwiaWF0IjoxNjc4ODY2NzI0LCJpc3MiOiJodHRwOi8vYXV0aC10ZXN0LnZ6ZC50aS1kaWVuc3RlLmRlOjk0NDMvYXV0aC9yZWFsbXMvVEktUHJvdmlkZXIiLCJzdWIiOiI2MWJjODJiOC0yN2VlLTRkMDUtYTc0OC1iNmQ3Zjc4NDk4ZmIiLCJ0eXAiOiJCZWFyZXIiLCJhenAiOiJnZW1hdGlrIiwiYXV0aF90aW1lIjowLCJzZXNzaW9uX3N0YXRlIjoiMjg4NTc4MDgtNWIyNS00NWJhLWIzMDEtOGVkYjQzNTA4Mzc4IiwiYWNyIjoiMSIsInNjb3BlIjoidGktcHJvdmlkZXIiLCJjbGllbnRJZCI6ImdlbWF0aWsiLCJjbGllbnRIb3N0IjoiMTcyLjI0LjQ2LjEwIiwiY2xpZW50QWRkcmVzcyI6IjE3Mi4yNC40Ni4xMCJ9.LUbOr4XlICADdYuyT_SgviTBdXkSKdXQ43Fnp9VF7lr71Zrf0ELWiXkr1SplrMUmJrrbff8SaEzZTyy9Fx32xFTJnkX_Dw3uugbWXcARC-895lotzJ1Je4CJZSNSUSv4m6e86M8L7dfXjXxrbPAh4hH8IFWpudgF0mPG12VQMhaupJu13o2gIzB1GL7dk567_RVWXML8hi4ib6DT5dgZjIHFKKSAeuw99Xq0m1XdkwPCL9t8aIemY9lShQ2obvj70C8jBaIjquNGAScIrn3oTTLXs54XBN-t839M5wU0fxpwwHhuaDpRF-uLmPdQA3zE7MCNJYXkzl9nWdh2dLD31w"
```

<details open markdown="1">
<summary>RegService-OpenID-Token validation steps</summary>

1.  jwt structure must follow [RFC7519 Validating a JWT](https://www.rfc-editor.org/rfc/rfc7519#section-7.2)

2.  validating certificate

    1.  type is C.FD.SIG

    2.  technical role is "oid_tim"

3.  validating the used algorithm(BP256R1) and the expiration time

4.  checking for existence of field idnummer containing the TelematikID

**Optional and mandatory starting with FHIR VZD 1.2**

1.  compare the signature certificate with the one handed over while registering for the provider services endpoint credentials

2.  OCSP check of the signature certificate

3.  validating signature certificate against the X.509-Root-CA certificate

</details>

#### Authenticate for the owner endpoint as an user

The user can authenticate himself by using his smartcard(HBA/SMC-B). The following diagram shows the interaction between a client, the Auth-Service of the VZD-FHIR Directory, a smartcard and the IDP.

<div class="alert alert-danger" markdown="1">

**Caution:** The diagramm displays the most important interaction parts. For detailed information on the checks performed by the IDP or the detailed smartcard interaction steps please consult the product specific specification.

</div>

<details open markdown="1">
<summary>owner-authenticate Flow</summary>

{% include SequenceDiagram.FHIR-Directory.owner_auth.svg %}

</details>

#### Authenticate using the gematik Authenticator

The [gematik Authenticator](https://fachportal.gematik.de/hersteller-anbieter/komponenten-dienste/authenticator) is a windows application that can be used to simplify the interaction with a connector, the card terminals and the users smartcards(SMC-B/HBA). The authenticator app can be started using a deeplink call (authenticator://) and the authenticator app takes over control. The authenticator offers 2 possibilities to interact with the caller:

- calling the redirect_uri using the registered application for http calls

- calling the redirect_uri directly using a HTTP get Request

The first option would require that the redirect_uri provided by the VZD-FHIR directory has to return application specific content that fits the callers needs. As the caller can be any application, this flow is not an option. For the second option the caller needs information on the actual status of the authenticator authorization process.To fullfill this need the VZD-FHIR directory will provide an endpoint that can be used by clients to query the actual authorization process status. The following sequence diagramm shows the process in detail.

<details open markdown="1">
<summary>owner-authenticate with the gematik Authenticator</summary>

{% include SequenceDiagram.FHIR-Directory.owner_auth_authenticator.svg %}

</details>

#### Authenticate as Holder

A holder uses its holder client secrets for authentication.  

\[gemSpec_VZD_FHIR_Directory\] describes this authentication [here](https://gemspec.gematik.de/docs/gemSpec/gemSpec_VZD_FHIR_Directory/latest/#5.12).  
  
The authentication is similar to the process in chapter "2.2. Authenticate for the provider API" with the following changes:  

- \[01\] With the following request a ti-provider-accesstoken can be obtained  
  This URL has to be used: curl -X POST "\[baseUrl\]:9443/auth/realms/**RSDirectoryAdministration**/protocol/openid-connect/token"

- \[04\] Exchange the ti-provider-accesstoken for the tim-providerAPI-accesstoken  
  This URL has to be used: curl -X GET "\[baseUrl\]/**holder-authenticate**" -H "Authorization: Bearer …​"
