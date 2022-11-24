Rebase the feature branch onto the master branch using the following commands.
```
$ git checkout feature
$ git rebase master
```
This moves the entire feature branch on top of the master branch. It does this by re-writing the project history by creating brand new commits for each commit in the original (feature) branch.


* https://www.linuxfordevices.com/tutorials/linux/git-rebase

Git rebase - changes the base of the branch.

Base of a brancha - the latest commit which is in common with the branch and its parent branch.

```
git rebase <target branch>
```

This command rebases the current branch onto the target branch. This means the current branch is now based on the last commit on the target branch. Consequently, the git commit-graph will look like the branch never separated from the original branch, and the commits were based on the current base. 

```
$ git checkout feature
$ git rebase master  # git rebase <target branch>
```
git rebase actually does is:
* Relocates the branch head pointer to the target branch pointer. (feature now points to the master)
* Makes new duplicate commits on the branch. These commits are essentially the same have the same code changes as the original commits, but have different SHA1 values.
* The older commits are still present on the graph in a detached state.
