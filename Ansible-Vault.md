Szyfrowanie AES256
1. Utworzenie pliku do bezpiecznego przechowywania i wejscie w tryb edycji edytorem ze zmiennej EDITOR
```
ansible-vault create secret.yaml 
````
2. Zawartosc pliku secret.yaml
```
---
secretdata: "Tajne dane"
```
3. Zapisanie w edytorze i wyjscie

4. Odwołanie do zmiennej z pliku
```
-name: 
 hosts: frontend
 vars_files:
  - secret.yaml
 tasks:
  - name: Przekazywanie tajnych inf.
    debug:
      msg: " Sekret to {{ secretdata }}"
```
5. Uruchomienie playbooka z opcja --ask-vault-pass
```
ansible-playbook -i hosts vaultplaybook.yaml  --ask-vault-pass
```

6. Edycja pliku
```
ansible-vault edit secretyaml
```
***
```
ansible-vault encrypt_string  "tajne dane"  --name secretdata
```

WYnik tego mozna wkleic do playbooka niezaszyfrowanego zamias sie odwolywac do pliku 
```

vars:
 secretdata: !vault |
       $ANSIBLE_VAULT;1.1;ASE256
< wklejamy wynik poprzedniego polecenia>
```