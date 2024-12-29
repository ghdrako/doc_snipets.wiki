Regexp | Description
-----  | -----------
`.`    | match any single character EXCEPT newline character
`*`    | match preceding character ZERO or more times
`?`    | match preceding character ZERO or ONE times
`+`    | match preceding character ONE or more times
`[]`   | define character classes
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