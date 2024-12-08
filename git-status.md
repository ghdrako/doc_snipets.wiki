```
$ git status
On branch master
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        new file:   COPYING
        renamed:    src/rand.c -> src/random.c
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working 
directory)
        modified:   Makefile
        deleted:    README
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        NEWS
```

There are up to three sections present in the output:
*  Changes to be committed: This section is about the staged changes that would be committed with `git commit` (without the `-a/--all` option). It lists files whose snapshot in the staging area is different from the version from the last commit (HEAD).
*  Changes not staged for commit: This section lists the files whose working directory contents are different from their snapshots in the staging area. Those changes would not be committed with `git commit`, but would be committed with `git commit -a` as changes in the tracked files.
*  Untracked files : This lists the files, unknown to Git, that are not ignored. These files would be added with the bulk add command, git add ., if run in the top directory of the project. You can skip this section with the `--untracked-files=no` (`-uno` for short) option.
