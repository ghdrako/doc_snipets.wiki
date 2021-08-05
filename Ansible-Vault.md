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
````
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