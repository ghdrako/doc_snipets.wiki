Go has a built-in error type called error. error is based on the interface type, with
the following definition:
```
  type error interface {
  Error() string
}
```
#### Creating an error
```
err := errors.New("this is an error")
err := fmt.Errorf("user %s had an error: %s", user, msg)
```



#### Using an error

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
divide our numbers and check the returned error type to see if it is not nil. If it is, we know we had an error and should ignore the return
value. If not, we know the operation completed successfully.