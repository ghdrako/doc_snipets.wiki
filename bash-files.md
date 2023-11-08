```
grep '^nobody' /etc/passwd | { \
read -d':' user shadow uid gid gecos home shell; \
echo "$user | $shadow | $uid | $gid | $gecos | $home | $shell" \
}
nobody | x | 65534 | 65534 | nobody | /nonexistent | /usr/sbin/nologin
```

#### mapfile
mapfile is also known as readarray, but they are the same command. Added in bash
v4, mapfile reads a file into an array (list) and has options to read only -n count
lines at a time, skip -s count lines, display a progress indicator (-c/-C), and more.
This is much easier to use than other methods.

```
mapfile -t nodes < /path/to/list/of/hosts # -t removes newlines
# Loop around the nodes
for node in ${nodes[@]}; do
ssh $node 'echo -e "$HOSTNAME:\t$(uptime)"'
done
```



```
for word in $(< file); do
echo "word: $word"
done
```

```
# Create test file (not spelling out "word" to keep output < 80 columns)
IFS_TEST_FILE='/tmp/ifs-test.txt'
cat <<'EoF' > $IFS_TEST_FILE
line1 wd1 wd2 wd3
line2 wd1 wd2 wd3
line3 wd1 wd2 wd3
EoF
#--------------------------------------------------------------------------
echo 'Normal $IFS and `read` operation; split into words:'
printf '$IFS before: %q\n' "$IFS"
while read line w1 w2 w3; do
printf 'IFS during: %q\tline = %q, w1 = %q, w2 = %q, w3 = %q\n' \
"$IFS" "$line" "$w1" "$w2" "$w3"
done < $IFS_TEST_FILE
printf 'IFS after: %q\n' "$IFS"
```