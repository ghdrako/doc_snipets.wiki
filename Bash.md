## Array
```
breeds=(husky setter "border collie" chiwawa)

breeds[0]
breeds[1]

${#breeds[@]} #total number of items
```

AWK
```
awk -F',' '{print $17,$15,$18,$16}' flightdelays.csv # select and change order of column
awk -F',' '{print $17"___"$15"---"$18","$16}' flightdelays.csv |head
cut -d',' -f15 flightdelays.csv |awk '{sss+=$1} END {print sss}' # sum
```
