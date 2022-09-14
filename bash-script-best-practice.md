1. Shebang
```
#!/usr/bin/env bash
```
2. Fail fast
Normally Bash does not care if some command failed, returning a non-zero exit status code.
```
set -Eeuo pipefail
```
