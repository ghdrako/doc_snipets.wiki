The shell allows arithmetic expressions to be evaluated, as one of the 
* shell expansions or 
* by using the (( compound command, 
* the let builtin, or 
* the -i option to the declare builtin. 


_Arithmetic expansion_ allows the evaluation of an arithmetic expression and the substitution of the result. The format for arithmetic expansion is:
```
$(( expression ))
```