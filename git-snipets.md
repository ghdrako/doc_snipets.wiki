Output the latest commit message
```
git log -1 --format=%s
git show -s --format=%s
```
Format:
* The ``%s`` in ``--format=<format>`` option refers to the "subject" line of the commit output.
* the ``%h`` [format modifier](https://git-scm.com/docs/git-show#_pretty_formats) to also output the short hash of the commit (or ``%H`` for the full hash)