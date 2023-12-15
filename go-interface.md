Go provides a type called an interface that stores any value that declares a set of methods.
The implementing value must have declared this set of methods to implement the interface.
The value may also have other methods besides the set declared in the interface type.

#### Defining an interface type
```
type Stringer interface {
String() string
}
```

Note
Stringer is a real type defined in the standard library's fmt package. Types
that implement Stringer will have their String() method called when
passed to print functions in the fmt package. Don't let the similar names
confuse you; Stringer is the interface type's name, and it defines a method
called String() (which is uppercase to distinguish it from the string
type, which is lowercase). That method returns a string type that should
provide some human-readable representation of your data.

```
type StrList []string
func (s StrList) String() string {
return strings.Join(s, ",")
}

func main() {
  var nameList Stringer = StrList{"David", "Sarah"}
  PrintStringer(nameList) // Prints: David,Sarah
}


```
