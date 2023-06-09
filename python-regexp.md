```
import re
regex = re.compile(r"[,_]")
separated_words2 = regex.split(messy_data)
```
### OOP style regex
```
import re
regex = re.compile("do")
regex.pattern
regex.search("do homework")
regex.findall("don't do that")

```
#### Function style
```
import re
re.search("pattern", "the string to be searched")
re.findall("pattern", "the string to be searched")
```
Behind the scenes, when we call re.search , Python creates the Pattern object for us
and calls the search method on the pattern.

In OOP style when you use the compile function to create a Pattern object, the
compiled pattern is cached in such a way that it’s more efficient to use the pattern
multiple times because there is no need to compile the pattern the second time.

By contrast, the functional approach creates the pattern on the fly, so it doesn’t have
the benefit of improved efficiency of the cached pattern.

