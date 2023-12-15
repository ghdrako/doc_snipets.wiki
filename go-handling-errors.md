Go's multiple return ability to return two values: **the result and the error**.
```
func Divide(num int, div int) (int, error) {
  if div == 0 {
    // We return the zero value of int (0) and an error.
    return 0, errors.New("cannot divide by 0")
  }
  return num / div, nil
}
func main() {
  divideBy := []int{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
  for _, div := range divideBy {
    res, err := Divide(100, div)
    if err != nil {
      fmt.Printf("100 by %d error: %s\n", div, err)
      continue
    }
    fmt.Printf("100 divided by %d = %d\n", div, res)
  }
}
```