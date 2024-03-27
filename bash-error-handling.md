Implement error handling within functions using conditional
statements or the set -e option to exit on errors.

 Example:
```
divide() {
  if [ $2 -eq 0 ]; then
    echo "Error: Division by zero."
    exit 1
  fi
  local result=$(( $1 / $2 ))
  echo $result
}
result=$(divide 10 2)
echo "Result: $result"
```