1. **Shebang**
```
#!/usr/bin/env bash
```
2. **Fail fast**
https://vaneyckt.io/posts/safer_bash_scripts_with_set_euxo_pipefail/

Normally Bash does not care if some command failed, returning a non-zero exit status code.
```
set -Eeuo pipefail
```
* ``-e`` option will cause a bash script to exit immediately when a command fails. you can append a command with ``|| true`` for those rare cases where you don’t want a failing command to trigger an immediate exit.

```
#!/bin/bash
set -e

foo || true
$(ls foobar) || true
echo "bar"

# output
# ------
# line 4: foo: command not found
# ls: foobar: No such file or directory
# bar
```
Failing commands in a conditional statement will not cause an immediate exit
```
#!/bin/bash
set -e

# we make 'ls' exit with exit code 1 by giving it a nonsensical param
if ls foobar; then
  echo "foo"
else
  echo "bar"
fi

# output
# ------
# ls: foobar: No such file or directory
# bar
```




* ``-o pipefail`` - The bash shell normally only looks at the exit code of the last command of a pipeline. It causes the ``-e`` option to only be able to act on the exit code of a pipeline’s last command. This particular option sets the exit code of a pipeline to that of the rightmost command to exit with a non-zero status, or to zero if all commands of the pipeline exit successfully.

* ``-u`` This option causes the bash shell to treat unset variables as an error and exit immediately. 

* ``-x`` causes bash to print each command before executing it. This can be a great help when trying to debug a bash script failure.

* ``-E``  -e without -E will cause an ERR trap to not fire in certain scenarios


3. **Try to clean up**
```
trap cleanup SIGINT SIGTERM ERR EXIT

cleanup() {
  trap - SIGINT SIGTERM ERR EXIT
  # script cleanup here
}
```

4. **Parse any parameters**
```
parse_params() {
  # default values of variables set from params
  flag=0
  param=''

  while :; do
    case "${1-}" in
    -h | --help) usage ;;
    -v | --verbose) set -x ;;
    --no-color) NO_COLOR=1 ;;
    -f | --flag) flag=1 ;; # example flag
    -p | --param) # example named parameter
      param="${2-}"
      shift
      ;;
    -?*) die "Unknown option: $1" ;;
    *) break ;;
    esac
    shift
  done

  args=("$@")

  # check required params and arguments
  [[ -z "${param-}" ]] && die "Missing required parameter: param"
  [[ ${#args[@]} -eq 0 ]] && die "Missing script arguments"

  return 0
}
```
4. Check that arguments are of the correct type
Easy way to check if an argument is numeric
```
if ! [ "$1" -eq "$1" 2> /dev/null ]
then
  echo "ERROR: $1 is not a number!"
  exit 1
fi
```
5. **Display helpful help**
```
usage() {
  cat << EOF # remove the space between << and EOF, this is due to web plugin issue
Usage: $(basename "${BASH_SOURCE[0]}") [-h] [-v] [-f] -p param_value arg1 [arg2...]

Script description here.

...
EOF
  exit
}
```
6. [ShellCheck](https://github.com/koalaman/shellcheck) linter
7. **Use template**
* https://gist.github.com/m-radzikowski/53e0b39e9a59a1518990e76c2bff8038
* https://github.com/pforret/bashew
* https://gitlab.com/methuselah-0/bash-coding-utils.sh
* https://github.com/GhostWriters/DockSTARTer/blob/master/main.sh
* https://github.com/xshoji/bash-script-starter

8. Check if needed files actually exist
```
if [ ! -f $1 ]; then
    echo "$1 -- no such file"
fi

9. Variable Annotations
Bash allows for a limited form of variable annotations. The most important ones are:
  * local (for local variables inside a function)
  * readonly (for read-only variables)

```