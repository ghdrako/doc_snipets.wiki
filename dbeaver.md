---
tags:
  - dbeaver
---

# Dbeaver

dbeaver

Click on Tables -> Views Tables -> Select All tables in right window Right click selection -> Generate SQL" -> DDL

Filter - add table to filter


Right Click on Connection -> Tools --> Session Manager/Lock Manager

Right Click on Connection -> Edit Connection --> Zakladka PostgrSQL --> checkbox Show all databases

#### Extract password
* https://stackoverflow.com/questions/39928401/recover-db-password-stored-in-my-dbeaver-connection
```
# windows
openssl aes-128-cbc -d -K babb4a9f774ab853c96c2d653dfe544a -iv 00000000000000000000000000000000 -in "%AppData%\DBeaverData\workspace6\General\.dbeaver\credentials-config.json"
# mac
openssl aes-128-cbc -d -K babb4a9f774ab853c96c2d653dfe544a -iv 00000000000000000000000000000000 -in ~/Library/DBeaverData/workspace6/General/.dbeaver/credentials-config.json
```
```
openssl aes-128-cbc -d \
  -K babb4a9f774ab853c96c2d653dfe544a \
  -iv 00000000000000000000000000000000 \
  -in credentials-config.json | \
  dd bs=1 skip=16 2>/dev/null
```

Skroty
* `Ctrl + Enter` - Wykonaj instrukcję SQL
* `Ctrl +\` - wyniki zapytania są wyświetlane na nowej karcie panelu wyników. Ten przycisk jest wygodny do porównywania wyników dwóch zapytań.
* `Alt+X` - Wykonywany jest skrypt znajdujący się w oknie edytora SQL w oknie wyników (konsoli) 
* `Shift + Ctrl + E` - Pokaż plan wykonania zapytania

SQL Terminal — to karta wyników edytora SQL, w której wyświetlane są wyniki wykonanych zapytań w formacie tekstowym.
                                
<img width="705" height="596" alt="obraz" src="https://github.com/user-attachments/assets/fb366d2c-c39a-4acf-8fc1-c217b38e3d31" />
<img width="1037" height="275" alt="obraz" src="https://github.com/user-attachments/assets/48d99ca5-9c5c-44b8-bbf0-fce589988807" />
