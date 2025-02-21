```
ls -lt  # sorteby by time
ls -ltr # reversed
ls -ltr |  awk '{print $(NF-2), $(NF-1), $NF}' # wyswietlenie daty czasu i nazwy pliku
```