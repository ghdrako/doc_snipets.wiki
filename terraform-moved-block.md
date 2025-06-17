* https://developer.hashicorp.com/terraform/language/modules/develop/refactoring
* https://developer.hashicorp.com/terraform/tutorials/configuration-language/move-config

```
resource "aws_instance" "a" {
  count = 2  # (resource-type-specific configuration)
}

resource "aws_instance" "b" {
  count = 2  # (resource-type-specific configuration)
}

moved {
  from = aws_instance.a
  to   = aws_instance.b
} 
```