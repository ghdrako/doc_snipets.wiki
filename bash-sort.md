---
tags:
  - bash
  - scripting
  - shell
---

# Bash sort

* https://www.baeldung.com/linux/sort-command

Option | Description
---- | ----
`-n`  | Numeric sort (ex: 10 sorts after 2), ignore blanks and tabs 
`-r` | Reverse the order of sort 
`-f` | Sort upper- and lowercase together 
`+x` | Ignore fi rst x fi elds when sorting
The sort `–r` command sorts the list of files in reverse chronological order. 
The sort `–n` command sorts on numeric data and sort `–k` command sorts on a field.

Example - displays the long listing of the files in a directory that are sorted increasing order based on their file size (5th column) 
```
ls –l | sort –k 5
-rw-r--r-- 1 oswaldcampesato staff 12 Aug 15 13:55 test.txt 
-rw-r--r-- 1 oswaldcampesato staff 29 Aug 15 13:55 data2.txt 
-rw-r--r-- 1 oswaldcampesato staff 35 Aug 15 13:55 names.txt 
```
#### Sort by Number
```
$ sort -n cities2.txt
1.38 Amsterdam
1.82 Hamburg
2.15 Paris
3.90 Los Angeles
8.18 New York City
21.45 Beijing
```


sort -n can help us to sort lines by decimal numbers. However, it cannot sort signed binary or hexadecimal numbers correctly.
####  Sort in Reverse Order
```
$ sort -nr cities2.txt 
21.45 Beijing
8.18 New York City
3.90 Los Angeles
2.15 Paris
1.82 Hamburg
1.38 Amsterdam
```
#### Sort by Month
```
$ sort -M months.txt
January
August
October
November
December
```
#### Sort by ASCII Character Code
```
$ sort ascii.txt
a
A
b
B
c
C
```
instead sort lines by ASCII code, we must set the environment variable LC_ALL=C, so that we force sorting to be byte-wise.
```
$ LC_ALL=C sort ascii.txt
A
B
C
a
b
c
```
LC_ALL=C temporarily only for the sort command execution. It won’t change the LC_ALL value in the current shell.

#### Write the Sorted Output to a File
```
$ sort -o ascii_result.txt ascii.txt
$ sort ascii.txt > ascii_result.txt
$ echo "$(sort cities.txt)" > cities.txt
```

#### Sort and Remove Duplicates
```
$ sort -u dup.txt 
```

#### Sort by Keys


#### Version sort
``-V, --version-sort`` natural sort of (version) numbers within text

```
last_version==$(echo -e "$versions" | grep -v "p" |sort -V | tail -n1)
```