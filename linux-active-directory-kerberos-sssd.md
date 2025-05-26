Uslugi
* realmd
* sssd - klent

#### SSSD (System Security Services Daemon) to usługa w systemach Linux, która umożliwia uwierzytelnianie i zarządzanie tożsamością użytkowników z zewnętrznych źródeł, takich jak:
* Active Directory (AD)
* LDAP
* Kerberos
* IPA (FreeIPA)





dolaczenie maszyny do domeny
```
realm join
```

wyświetlania informacji o aktualnie skonfigurowanych domenach (realm) używanych do logowania użytkowników za pomocą systemu zarządzania tożsamością
```
realm list
```


realm permit – zarządza polityką logowania użytkowników domenowych.
```
realm permit -g <group>
```
-g <group> – zezwala całej grupie <group> na logowanie.


weryfikacja
```
realm list
```
Zobaczysz coś w stylu:
```
login-policy: allow-permitted-logins
permitted-groups: <group>
```

#### Usuniecie reguly
```
realm deny -g <group>
```

#### Zezwolenie na logowanie konkretmnemu userowi
```
realm permit user@domain
```

```
sss_cache -E; systemctl stop sssd; rm -rf /var/lib/sss/db/* ; systemctl start sssd; systemctl status sssd
```