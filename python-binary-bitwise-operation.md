Bitwise operation are use to change or combine one or more binary numbers
```
z = x AND y  // &
z = x OR y  // |
z = x XOR y // ^
z = NOT x  // ~
z = x << n  // shiftx bits in x on left n position

5<<2
20
101 << 2 daje 10100 = 16+4 = 20


z = xx >> n // shiftx bits in x on right n position
```
Allow:
* manipulate flags
* access to portion of number
* manipulate raw binary data

Binary number - comon bases:
* decimal (42)
* binary  (0b0101010 = 42)
* octal   (0o52 = 42)
* hex     (0x2A = 42)

```
>>> x = 42
>>> f"{x:b}
'101010'
>>> f"{x:b08}
'00101010'
>>> oct(x)
0o52
>>> hex(x)
0x2A
>>> bin(x)
0b0101010

```

#### Integer
Python has two types of integers that it seamlessly switch between:
* Fixed precision , typicaly 8 bytes
* Arbitrary precision , limitless size , bignum implementation


Python integers isn't unsigned. Python does not have unsigned integer.
#### Floating point
Floating point number are aproximation
#### Fixed point
Python's decimal.Decimal object is fixed point. Good for represent money. Fixed point values store digits to specified precision. CPU is not optimalized for that.


