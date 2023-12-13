With flag, you can set up default values for your flags, provide descriptions for flags, and
allow users to override defaults at the command line.

Flags with the flag package are simply proceeded by `--`, similar to `--endpoint`.
Values can simply be a contiguous string following the endpoint or a quoted string. While
you can use a single `-` instead of `--`, there are some corner cases when dealing with
Boolean flags. I would recommend using `--` in all cases.

You can find the flag package documentation here: https://pkg.go.dev/flag.

```
var endpoint = flag.String(
  "endpoint",                         // flag name
  "myserver.aws.com",                 // flag default value
  "The server this app will contact", // flag description
)
func main() {
  flag.Parse()
  fmt.Println("server endpoint is: ", *endpoint)
}

```