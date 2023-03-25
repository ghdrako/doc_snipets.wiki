```
$ date +%s 
1629582882
$ date -d @1629582882 '+%m/%d/%Y:%H:%M:%S'
08/21/2021:21:54:43
 ```

```
date --date="next week Fridey"
date --date="now"
date --date="tomorrow"
date --date="yesterday"
date --date="last week"
date --date="next week"
date --date="last month"
date --date="2015-09-12"
date --date="08/01/2015"
date -r start.sh  # -r  find the last modified time of the file
vi file-$(date "+%Y-%m-%d_%I:%M:%S").txt
```
``dd`` abbreviates to ``date --date="<given_date>"``.

```
date "<some_format>" # prints the date in the specified format
```
* ``%Y`` is the current year
* ``%m`` is the current month
* ``%d`` is today's date
* ``%I`` is hours
* ``%M`` is minutes
* ``%S`` is seconds