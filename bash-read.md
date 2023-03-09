```
read -p "What is your name? " name
echo “Your name is” $name
```
or
```
echo “Please type your name”
read name
echo “Your name is” $name
```

* ``-s`` flag can be used to hide the input of the user
```
read –s –p “Please type your password” $password
```
* ``-n`` flag can be used to add a constraint to the number of characters that the user may input. User can write n or less number of characters
```
read –n 8 –p “Please type your username not exceeding 8 characters” username
echo “Your username is” $username
```

* ``-N`` limits the user’s response to exaxtly number of character

* ``-a`` flag - user input can also be taken in an array
```
echo “Please type your name, age, and email”
read –a array name age email
echo “Your name, age, and email address are: ${array[@]} name age email”
echo “Your name and age are: ${array[@]:0:1} name age”
echo “Your email address is: ${array[2]} email”
```