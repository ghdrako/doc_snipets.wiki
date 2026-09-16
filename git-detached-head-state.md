---
tags:
  - git
  - vcs
---

# Git detached head state

If HEAD isn't a branch and is acommit instead - ist name detached HEAD state

Some way HEAD can become comit ID
```
git checkout <commit-id>
git checkout origin/main # remote tracking branch
git checkout v1.3 # tag
```
It's a great way to look on old version of code.

The only problem is when make commit because is orphaned and can be deleted by git gc. To fix this just create new branch:
```
git switch -c newbranch  -- lub git branch newbranch and git checkout newbranch
```