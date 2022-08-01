### SHow user politics
```
vault read auth/token/lookup-self -field=policies
```

### Namespace 
Mozna podac ```-ns=<namespace>``` przy kazdym poleceniu lubzmienia srodowiskowa ```VAULT_NAMESPACE=<namespace>``` i dla calej sesji bedzie
```
vault login -method=ldap -ns=<namespace> username=<uname>  # logujac sie ldapem generuje sie token waazny 30 dni - mozna go uzyc do logowania
vault login token=<token>
vault kv put -ns <namespace> <path to secret> @plik.json

```

### Create path

```
export VAULT_CERT=/opt/vault/TLS/ca.pem
export VAULT_ADDR='https://<ip>:8200
export PATH=$PATH:/usr/local/bin
```
```
vault login -method=userpass username=<user>
```
```
# add secrets from command line
vault write /secrets/<path> <key1>=<value1> 
                            <key2>=<value2>

# add secrets from json file:
Vault kv put  <path to secret> @plik.json

cat data.json
{
"key1":"value1",
"key2":"value2"
}

$ echo $MY_TOKEN | vault write consul/config/access token=-
```
```
vault kv list sectets/<path>
vault read /secrets/<path>
vault kv get <path to secret> 
```
```
# need admin rights
vault read auth/ldap/groups/test_acp_ad

vault read auth/token/lookup-self -field=policies

```
```
https://<ivault ip or url>:8200  logowanie ldap
```
### Authorisation auth methods
```
vault auth enable userpass
```
*  GitHub auth method
```
vault login -method=github token=<token>
```

* AppRole  
  * https://www.vaultproject.io/docs/auth/approle
  * https://www.hashicorp.com/blog/authenticating-applications-with-vault-approle
The approle auth method allows machines or apps to authenticate with Vault-defined roles.

An "AppRole" represents a set of Vault policies and login constraints that must be met to receive a token with those policies. The scope can be as narrow or broad as desired. An AppRole can be created for a particular machine, or even a particular user on that machine, or a service spread across machines. The credentials required for successful login depend upon the constraints set on the AppRole associated with the credentials.
```
vault write auth/approle/login \    
role_id=db02de05-fa39-4855-059b-67221c5c2f63 \    
secret_id=6a174c20-f6de-a53c-74d2-6018fcceff64
```
The default path is /approle. The default endpoint is auth/approle/login.

```
$ curl \    --request POST \    
--data '{"role_id":"988a9df-...","secret_id":"37b74931..."}' \    
http://127.0.0.1:8200/v1/auth/approle/login
```
The response will contain the token at auth.client_token.

### Tokens
Tokens can be used directly or auth methods can be used to dynamically generate tokens based on external identities.

Token Types
* service tokens and 
* batch tokens

### App Role
Register an approle auth backend using a self-chosen name (e.g. Jenkins). This approle is identified by a **role-id** and secured with a **secret_id**. If you have both of those values you can ask Vault for a token that can be used to access vault. When registering the approle backend you can set a couple of different parameters:
* How long should the secret_id live (can be indefinite)
* how often can one use a token that is obtained via this backend
* which IP addresses can obtain a token using role-id and secret-id?

#### Take token to authenticate in Vault

```
$ vault write auth/approle/login \
    role_id=db02de05-fa39-4855-059b-67221c5c2f63 \
    secret_id=6a174c20-f6de-a53c-74d2-6018fcceff64

Key                Value
---                -----
token              65b74ffd-842c-fd43-1386-f7d7006e520a
token_accessor     3c29bc22-5c72-11a6-f778-2bc8f48cea0e
token_duration     20m0s
token_renewable    true
token_policies     [default]
```
```
curl \
    --request POST \
    --data '{"role_id":"988a9df-...","secret_id":"37b74931..."}' \
    http://127.0.0.1:8200/v1/auth/approle/login
{
  "auth": {
    "renewable": true,
    "lease_duration": 2764800,
    "metadata": {},
    "policies": ["default", "dev-policy", "test-policy"],
    "accessor": "5d7fb475-07cb-4060-c2de-1ca3fcbf0c56",
    "client_token": "98a4c7ab-b1fe-361b-ba0b-e307aacfd587"
  }
}
```

#### Using  AppRole
https://www.vaultproject.io/docs/auth/approle
```
$ vault auth enable approle
$ vault write auth/approle/role/my-role \
    secret_id_ttl=10m \
    token_num_uses=10 \
    token_ttl=20m \
    token_max_ttl=30m \
    secret_id_num_uses=40

$ vault read auth/approle/role/my-role/role-id       # Get a RoleID of the AppRole
$ vault write -f auth/approle/role/my-role/secret-id # Get a SecretID of the AppRole

```

```
# licznik uzyc secret_id - moze byc np 1 i nie da sie uzyc kolejny raz
$role_id=$(vault read auth/approle/role/<approle name>/role-id)
$secret_id=$(vault write -force auth/approle/role/<approle name>/secret-id)
vault write auth/approle/login role_id="$role_id" secret_id="$secret_id"
```

Lita przypisanych polityk do usera/approli
```
vault read auth/token/lookup-self -field=policies
```

### HCL
W przypadku Vaulta język HCL wykorzystywany jest do opisu polityk ACL (ACL policies). Przy pomocy tych polityk opisywane są ścieżki oraz 
prawa do tych ścieżek.Przedstawiona przykładowa polityka definiuje prawa (capabilities) do tworzenia, odczytywania, aktualizacji,
 kasowania i listowania sekretów w ścieżce secrets/prod/app/newapp/* oraz listowania zawartości ścieżki secrets/prod/app/newapp2:
```
path "secrets/prod/app/newapp/*" {  
capabilities = ["create", "read", "update", "delete", "list"]
}
path "secrets/prod/app/newapp2/" {  
capabilities = ["list"]
}
--
```
Powyższa polityka daje również prawa do tworzenia podścieżek w 
ścieżce secrets/prod/app/newapp/ . Jak widać należy wyspecyfikować 
każdą ścieżkę z osobna.
W tabeli zestawiono mapowanie praw do odpowiadających im wywołań http.

Capability | Associated HTTP verbs
-- | --
create | POST/PUT
read | GET
update | POST/PUT
delete | DELETE
list | LIST

Szczegółowe omówienie każdego z praw znajduje się [policies](https://www.vaultproject.io/docs/concepts/policies.html#capabilities), a szczegółowe omówienie składni polityk [policy-syntax](https://www.vaultproject.io/docs/concepts/policies.html#policy-syntax).


```
vault read auth/approle_path/role/approle_name/role-id
vault read auth/approle/role/<nazwa_roli>/role-id # wyswietlenie role-id
vault write -force auth/approle/role/<nazwa_roli>/secret-id # generuje token secret id
vault write auth/approle/login role_id="" secret_id=""  # logujemy sie role-id i secret-id z poprzednich uprawnien
```

```
VAULT_SKIP_VERIFY=TRUE
-tls-skip-verify
```

https://github.com/hashicorp/vault/issues/14316

### Install and start Vault
* https://registry.hub.docker.com/_/vault/
### Integration with db (postgres)
* https://learn.hashicorp.com/tutorials/vault/database-secrets?in=vault/db-credentials
* https://learn.hashicorp.com/tutorials/vault/application-integration