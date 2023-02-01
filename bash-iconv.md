### iconv

converts a [UTF 8](https://renenyffenegger.ch/notes/development/Unicode/UTF-8) encoded file foo.txt into a latin 1 encoded file named foo.latin1.txt.
```
iconv -f UTF8 -t LATIN1 foo.txt > foo.latin1.txt
```
```
 echo toto | iconv -f UTF-8 -t IBM-852
```