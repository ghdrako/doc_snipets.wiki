JWTs consist of the following three parts:
* ``Header—Composed`` of the type and the hashing algorithm
* ``Payload—Contains`` the user claims
* ``Signature—Used`` to verify the authenticity of the JWT

Those three parts—the header, payload, and signature—are separated by dots (.) and Base64 URL encoded, which makes a JWT perfect for use in HTTP requests.

```
Token claims
------------
{
"exp": 4743986578,  # Expiration time
"group": "user",    # "group" claim
"iat": 1590386578,  # Issue time
"iss": "testing@secure.istio.io", # Token issuer
"sub": "9b792b56-7dfa-4e4b-a83f-e20679115d79" # Subject or principal of the token
}
```
The claims enable the service to determine the identity and authorization of a client.

The JWT is issued by an authentication server that contains a private key for signing
the token and a public key for validating it. The public key is known as a **JSON Web
Key Set (JWKS)** and is exposed at a well-known **HTTP endpoint**. 

There are multiple solutions to set up an authentication server:
1. It can be implemented in the application backend framework.
2. It can be implemented as a service on its own, such as OpenIAM (openiam.com) or Keycloak (keycloak.org).
3. It can be implemented as an Identity-as-a-Service solution, such as Auth0 (auth0.com), Okta (okta.com), and so on.


Step to using JWT:
1. The client gets the JWT by authenticating to the authentication server.
2. The client using JWT in HTTP Request to Server
3. The server gets the JSON Web Key Set (JWKS) to validate the token sent by the client. The JWKS contains the public key that is used to decrypt the signature which is then compared to the hash of the token data. If those match, the token claims can be trusted.

