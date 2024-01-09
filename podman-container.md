```
podman system reset
```
If that did not work, then use the really big hammer:
```
 $ podman system reset
 $ podman system reset     ; yes, twice.
 $ podman system renumber  ; gets rid of ...id already in use by...
```