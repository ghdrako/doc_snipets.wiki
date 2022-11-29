```
git diff <ID1>..<ID2>
git diff <ID1> <ID2> -- <filename>  # show difference only in specyfic file
git diff <ID1> <ID2> --name-only    # # get only files names

Example:
git diff HEAD~1..HEAD~3

git diff oldCommit..newCommit
git diff oldCommit newCommit
git diff k73ud dj374 --name-only # get only files names
git diff k73ud dj374 > my.patch
git apply my.patch

git diff          # show difference  working copy and staging area
git diff --staged # Staging area and the latest commit
git diff 4ac0a6733 # working copy and commit 4ac0a6733
git diff 4ac0a6733 HEAD # Commit 4ac0a6733 and the latest commit
```

```
git log -p # show the changes introduced with each commit
git log -p --reverse old_hash..new_hash

```