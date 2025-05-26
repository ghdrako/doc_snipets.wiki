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

Komenda | Opis
-- | --
systemctl restart sssd | Restartuje usługę
sss_cache -E | Inwaliduje cache (odświeża dane)
id user@domain | Pokazuje dane użytkownika z domeny
getent passwd user@domain | Pobiera dane z NSS/SSSD
realm list | Pokazuje info o dołączonych domenach

```
getent group UXmiddle
```
służy do sprawdzenia informacji o grupie systemowej lub domenowej (np. z Active Directory, LDAP, itp.) przy użyciu mechanizmu NSS (Name Service Switch), który korzysta m.in. z SSSD.

Szuka grupy UXmiddle w:
* lokalnych plikach systemowych (np. /etc/group)
* zewnętrznych źródłach tożsamości (np. LDAP, AD), jeśli są skonfigurowane przez SSSD

