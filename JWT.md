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