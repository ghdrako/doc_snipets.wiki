Uslugi
* realmd
* sssd - klent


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