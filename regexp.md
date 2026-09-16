---
tags:
  - regexp
---

# Regexp

Regexp | Description
-----  | -----------
`.`    | match any single character EXCEPT newline character
`*`    | match preceding character ZERO or more times
`?`    | match preceding character ZERO or ONE times
`+`    | match preceding character ONE or more times
`[]`   | define character classes ex. [ae] match a or e [^ae] match all character excepr a and e,  [A-Z] [a-z] [a-zA-Z]
`^`    | Anchor. Look for the lines that start with any pattern that follows anchor character. ^pattern
`$`    | Anchor. Look for the lines that end with any pattern that precedes anchor character. pattern$
`{}`   | Set limit {min,max} when looking for preceding characters
`\ `    | Escape character 
`|`    | Boolean OR
`()`   | Expresion Grouping 

Examples
```
sed -n '/l[eio]ft/p' file.txt
sed -n '/.ing/p' file.txt
sed -i 's/[nN][oO][wW]/Presently/' file.txt  # change file in-place
```

##### Lista klas znaków POSIX
Class | Description
-----  | -----------
`[[:alnum:]]` | Odpowiada: Wszystkim znakom alfanumerycznym (litery + cyfry). Równoważne: `[a-zA-Z0-9]`.
`[[:alpha:]]` | Odpowiada: Wszystkim literom (małym i dużym). Równoważne: `[a-zA-Z]`.
`[[:blank:]]` | Odpowiada: Spacji i tabulacjom. Równoważne: `[ \t]`.
`[[:cntrl:]]` | Odpowiada: Znakom sterującym (o kodach ASCII od 0 do 31 oraz 127).
`[[:digit:]]` | Odpowiada: Cyfrom. Równoważne: `[0-9]`.
`[[:graph:]]` | Odpowiada: Wszystkim znakom drukowalnym oprócz spacji. Równoważne: `[[:alnum:][:punct:]]`.
`[[:lower:]]` | Odpowiada: Małym literom. Równoważne: `[a-z]`.
`[[:print:]]` | Odpowiada: Wszystkim znakom drukowalnym, w tym spacji. Równoważne: `[[:alnum:][:punct:] ]`.
`[[:punct:]]` | Odpowiada: Znakom interpunkcyjnym. Równoważne: Znaki takie jak `!@#$%^&*()_+-=[]{}|;:'",.<>?/`.
`[[:space:]]` | Odpowiada: Wszystkim białym znakom (spacje, tabulacje, znaki nowej linii itp.).Równoważne: `[ \t\r\n\v\f]`.
`[[:upper:]]` | Odpowiada: Dużym literom. Równoważne: `[A-Z]`.
`[[:xdigit:]]` | Odpowiada: Znakom szesnastkowym (cyfrom i literom a-f, A-F). Równoważne: `[0-9a-fA-F]`.