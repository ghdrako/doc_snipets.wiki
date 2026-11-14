---
tags:
  - bash
  - scripting
  - shell
---
* https://emmer.dev/blog/concurrent-shell-command-queues/

# Bash parallel

### 
* '&&' - and
* '||' - or
```
command1 && command2 #  command2 is not executed when command1 has returned an error
command1 ; command2  # both command execute no matter exit code
command1 ; command2 & command3 # second comand execute in backgroud 
{ command1 ; command2 ; } & command3 

``` 

### using &
* https://urmaul.com/blog/running-bash-commands-in-parallel/
```
for stuff in things
do
( something
  with
  stuff ) &
done
wait # for all the something with stuff
```

```
(
        trap 'kill 0' SIGINT;
        for i in {1..$N}
        do
            whatever_command $i &
        done
        wait
    )
```


```
#!/bin/bash

echo "Started at `date +%Y-%m-%d\ %H:%M:%S`"
{
    echo "Starting job 1"
    sleep 5
    echo "Finished job 1"
} &
{
    echo "Starting job 2"
    sleep 5
    echo "Finished job 2"
} &
wait
echo "Finished at `date +%Y-%m-%d\ %H:%M:%S`"
```



## xargs 
``xargs -P <n>`` allows you to run ``<n>`` commands in parallel.

```
time xargs -P 3 -I {} sh -c 'eval "$1"' - {} <<'EOF'
sleep 1; echo 1
sleep 2; echo 2
sleep 3; echo 3
echo 4
EOF
```

```
# to process a large file by spliting it into smaller parts using xargs
cat bigfile.txt | xargs -n 10000 -P 10 process_lines.sh
```

```
LIST_OF_FILES=$(find . -name "*.txt")
echo "$LIST_OF_FILES" | xargs -P 8 -I{} gzip -9 {}
```

### parallel
* [Parallel Video Tutorial](https://www.youtube.com/playlist?list=PL284C9FF2488BC6D1)
* [Parallel Tutorial](https://www.gnu.org/software/parallel/parallel_tutorial.html)
* [GNU Parallel 2018 PDF](https://zenodo.org/record/1146014/files/GNU_Parallel_2018.pdf?download=1)
* https://www.gnu.org/software/parallel/parallel_design.html#pipepart-vs-pipe
* https://thenybble.de/posts/json-analysis/
* https://linux.die.net/man/1/pigz
#### Install
```
sudo apt-get install parallel
````
Syntax:
```
parallel ::: prog1 prog2
```

Example:

```
# to execute multiple commands in parallel using parallel
parallel ::: 'command1' 'command2' 'command3'
```
```
$ find . -type f -name '*.doc' | parallel gzip --best
```
```
$ cat list.txt | parallel -j 4 wget -q {}
# OR
$ parallel -j 4 wget -q {} < list.txt
```
```
$(echo prog1; echo prog2) | parallel
# Or
$parallel ::: prog1 prog2
```

 https://www.gnu.org/software/parallel/sem.html
```
  sem --id jobs -j 2 'sleep 1; echo FIRST'
  sem --id jobs -j 2 'echo SECOND'
  sem --id jobs -j 2 'echo THIRD'
  sem --id jobs --wait

  SECOND
  THIRD
  FIRST
```


#### Process big JSON file

* Parallel can split up files in an efficient manner using the ``--pipe-part`` option

keep our output in the original order, so we add the --keep-order argument. The default configuration, --group, would buffer input for each job until it is finished. Depending on your exact query, this will require buffering to disk if the query output can’t fit in main memory. This is probably not the case, so using --group would be fine. However, we can do slightly better with --line-buffer, which, in combination with --keep-order, starts output for the first job immediately, and buffers output for other jobs. This should require slightly less disk space or memory, at the cost of some CPU time. Both will be fine for “normal” queries, but do some benchmarking if your query generates large amounts of output.

```
parallel -a '<file>' --pipepart --keep-order --line-buffer --block 100M --recend '}\n' "jq '<query>'"
```

### sem - parallel with semaphores
* https://www.gnu.org/software/parallel/sem.html


### queue (managed by [mkfifo](https://man7.org/linux/man-pages/man1/mkfifo.1.html)

### make
```
make -j <concurrency>
```
Example
```
  BASE  := https://example.com/files
  FILES := a.txt b.txt c.txt d.txt e.txt

  .DELETE_ON_ERROR:

  all: $(FILES)

  $(FILES):
        curl -sS --fail --max-time 30 -o $@ $(BASE)/$@

Or, to emulate one of the examples in the blog post:

  SHELL := bash
  .SHELLFLAGS := -o pipefail -c

  N    := 1 2 3 4 5
  REQS := $(N:%=req-%)

  .PHONY: all $(REQS)
  all: $(REQS)

  $(REQS): req-%:
        @curl -sS --fail-with-body --max-time 10 -X POST -H 'Content-Type: application/json' \
        -d '{"request": $*}' https://postman-echo.com/post | jq -c .json
```
Run with:
```
  $ make -O -j 3
```
