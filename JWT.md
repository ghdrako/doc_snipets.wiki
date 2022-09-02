debuger  https://jwt.io/  

JWTs consist of the following three parts:
* ``Header`` — Composed of the type and the hashing algorithm
* ``Payload`` — Contains the user claims
* ``Signature`` — Used to verify the authenticity of the JWT

Those three parts—the header, payload, and signature—are separated by dots (.) and Base64 URL encoded, which makes a JWT perfect for use in HTTP requests.

JWT typically looks like the following.
```
xxxxx.yyyyy.zzzzz
```
#### Header 
```
{
  "alg": "HS256",   # or "RS256"
  "typ": "JWT"
}
```
This JSON is Base64Url encoded to form the first part of the JWT

#### Payload
The second part of the token is the payload, which contains the claims. Claims are statements about an entity (typically, the user) and additional data. There are three types of claims: registered, public, and private claims.
* [Registered claims](https://tools.ietf.org/html/rfc7519#section-4.1): These are a set of predefined claims which are not mandatory but recommended, to provide a set of useful, interoperable claims. Some of them are: iss (issuer), exp (expiration time), sub (subject), aud (audience), and [others](https://tools.ietf.org/html/rfc7519#section-4.1).
* [Public claims](https://tools.ietf.org/html/rfc7519#section-4.2): These can be defined at will by those using JWTs. But to avoid collisions they should be defined in the [IANA JSON Web Token Registry](https://www.iana.org/assignments/jwt/jwt.xhtml) or be defined as a URI that contains a collision resistant namespace.
* [Private claims](https://tools.ietf.org/html/rfc7519#section-4.3): These are the custom claims created to share information between parties that agree on using them and are neither registered or public claims.

Example Registered claims
```
{
"exp": 4743986578,  # Expiration time
"group": "user",    # "group" claim
"iat": 1590386578,  # Issue time
"iss": "testing@secure.istio.io", # Token issuer
"sub": "9b792b56-7dfa-4e4b-a83f-e20679115d79" # Subject or principal of the token
}
```
The claims enable the service to determine the identity and authorization of a client.

The payload is then Base64Url encoded to form the second part of the JSON Web Token.

#### Signature
To create the signature part you have to take the encoded header, the encoded payload, a secret, the algorithm specified in the header, and sign that.

JWTs can be signed using a secret (with the HMAC algorithm) or a public/private key pair using RSA or ECDSA.

**Signed tokens** can verify the integrity of the claims contained within it, while **encrypted tokens** hide those claims from other parties. When tokens are signed using public/private key pairs, the signature also certifies that only the party holding the private key is the one that signed it.
```
signature = Crypto(secret, base64(header), base64(payload))
```
To use the HMAC SHA256 algorithm, the signature will be created in the following way:
```
HMACSHA256(
  base64UrlEncode(header) + "." +
  base64UrlEncode(payload),
  secret)
```

#### How JWT work

The JWT is issued by an authentication server that contains a private key for signing
the token and a public key for validating it. The public key is known as a **JSON Web
Key Set (JWKS)** and is exposed at a well-known **HTTP endpoint**. 

There are multiple solutions to set up an authentication server:
1. It can be implemented in the application backend framework.
2. It can be implemented as a service on its own, such as OpenIAM (openiam.com) or Keycloak (keycloak.org).
3. It can be implemented as an Identity-as-a-Service solution, such as Auth0 (auth0.com), Okta (okta.com), and so on.


Step to using JWT:
1. The client gets the JWT by authenticating to the authentication server.
2. The client using JWT in HTTP Request to Server - Whenever the user wants to access a protected route or resource, the user agent should send the JWT, typically in the Authorization header using the Bearer schema. The content of the header should look like the following:
```
Authorization: Bearer <token>
```
3. The server gets the JSON Web Key Set (JWKS) to validate the token sent by the client. The JWKS contains the public key that is used to decrypt the signature which is then compared to the hash of the token data. If those match, the token claims can be trusted.





#### Property

Property in the key is defined by the JWK specification [RFC 7517 Section 4](https://tools.ietf.org/html/rfc7517#section-4) or, for algorithm-specific properties, in [RFC 7518](https://tools.ietf.org/html/rfc7518)].



Property name | Description
-- | --
alg | The specific cryptographic algorithm used with the key.
kty | The family of cryptographic algorithms used with the key.
use | How the key was meant to be used; sig represents the signature.
x5c | The x.509 certificate chain. The first entry in the array is the  certificate to use for token verification; the other certificates can be  used to verify this first certificate.
n | The modulus for the RSA public key.
e | The exponent for the RSA public key.
kid | The unique identifier for the key.
x5t | The thumbprint of the x.509 cert (SHA-1 thumbprint).


#### Validating signature
JWS -  a signed representation of the JWT
a signed JWT (i.e. JWS)  has base64 encoded header, payload, and signature separated by dot (.) . Since the signature is created by using the private key, its validation requires access to the corresponding public key.

A JSON Web Key (JWK) is a JSON data structure that represents a cryptographic key. A JWK Set JSON data structure as the name suggests, represents a set of JWKs.

JWK will have members that are key type specific , the idea being that it provides enough information to the consumer to verify signature.


----
The “x5c” (X.509 certificate chain) Header Parameter contains the X.509 public key certificate or certificate chain corresponding to the key used to digitally sign the JWS (JSON Web Signature).

x5c means x509 certificate chain, represented as an array of certificates. The first certificate in the array is the one that contains the public key represented by this JWK.

1. Reads the x5c[0] member and parses it into a Certificate
2. Reads the public key from that cert
3. Creates a public key from the modulus (member n) and exponent (member e) of the JWK
4. Compares that the two keys are indeed the same


#### Reference to RFC
* JWT – JSON Web Token – The resulting signed Identity Assertion – [RFC 7519](https://tools.ietf.org/html/rfc7519)
* JWA – JSON Web Algorithm – A set of supported algorithms for signing a JWT – [RFC 7518](https://tools.ietf.org/html/rfc7518)
* JWS – JSON Web Signature – Officially a superset to describe JSON data structures secured with digital signatures, but the relevant part is that the spec defines the how to describe the process used for signing  – [RFC 7515](https://tools.ietf.org/html/rfc7515)
* JWK – JSON Web Key – A mechanism for representing keys for validating JWTs – [RFC 7517](https://tools.ietf.org/html/rfc7517)

JSON Web Token (JWT) is a means of representing claims to be transferred between two parties. The claims in a JWT are encoded as a JSON object that is digitally signed using JSON Web Signature (JWS) and/or encrypted using JSON Web Encryption (JWE).


#### JWKs – JSON Web Keys
A JSON Web Key provides a mechanism for distributing the public keys that can be used to verify JWTs. As a result, identity providers will typically provide an API endpoint to allow clients to retrieve a JWK, which they can then use to verify tokens issued by that identity provider.

Typically, as it relates to JWT verification, a JWK will look like this (though technically this is a JWK Set, containing a single JWK entry):
```
{
  "keys": [
    {
      "kty": "RSA",
      "use": "sig",
      "x5t": "M2maFm3VYlMBOn3GetVWGXkrKrk",
      "kid": "SIGNING_KEY",
      "x5c": [
        "MIIE………(base64 encoded cert)………..zM=",
        "MIIC………(base64 encoded cert)………..tow=="
      ],
      "alg": "RS256"
    }
  ]
}
```

```
{
"keys": [
  {
    "alg": "RS256",
    "kty": "RSA",
    "use": "sig",
    "x5c": [    "..."
    ],
    "n": "...",
    "e": "AQAB",
    "kid": "NjVBRjY5MDlCMUIwNzU4RTA2QzZFMDQ4QzQ2MDAyQjVDNjk1RTM2Qg",
    "x5t": "NjVBRjY5MDlCMUIwNzU4RTA2QzZFMDQ4QzQ2MDAyQjVDNjk1RTM2Qg"
  }
]}

```
JWKs were intended to allow clients to select an appropriate key for whatever JWTs are presented to them, and so most of these attributes are used to describe how to select the appropriate key. 

https://redthunder.blog/2017/06/08/jwts-jwks-kids-x5ts-oh-my/


#### Refresh Tokens
Upon initial authentication, the user will receive two tokens (note that the names might differ per auth provider):
1. Access Token: Your typical JSON Web Token that is sent with every request. Contains the user claim.
2. Refresh Token: This special kind of token is persisted in a database, mostly owned by an Authentication Service of some sort. This is often not a JWT — but rather a unique hash.

Access Token will be sent with every request (fetch blog posts, create blog post, add comment etcetera) and at some point the token will expired. Then, the front-end will send a refresh request with the refresh token. The auth server will generate a new Access Token (JWT) with the most up-to-date claims, and send it back to the user. The user will use this token until it’s expired, and then refresh again. Over and over.

Refresh tokens can be valid for months, and that is often the case. When the refresh token expires, the user will be signed out and need to authenticate again. 