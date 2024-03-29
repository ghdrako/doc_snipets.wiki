```
diff -y file1 file2  # show difference side by side

diff -u print_in_js.js  print_in_js_Fixed.js > patched_print_js.diff  # -u uniform output using in patch command
patch print_in_js.js  < patched_print_js.diff

```

```
diff <(command1) <(command2)

diff <(ls -l | sort) <(ls -al | sort)
```