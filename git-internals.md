#### Commits
**Commit** is a bag of contents (files and directories) that the user wants to store into the local repository. For each commit Git generates and ssigns a unique Id using the contents of the commit, user message, etc. This Id is unique and immutable. So, when a content inside a commit or its message label is changed, Git automatically regenerates a new commit and throws away the old one. Generally, commits are immutable, which means that commits are not allowed to be modified after they are created. When a change happens to a commit, a new one is created from scratch.

Internally, commits are chained together such that each commit is succeeded by the commit that is submitted after it. This chain is called a **branch**. Each commit on a branch can have multiple parents and/or children.

#### Pointers
Git uses pointers to manage the organization of the branches and commits. We can use these pointers to access a specific point in the history
of commits. There are two types of pointers: 
* The first type are automatic pointers. These pointers are constructed automatically by Git and used for managing branches. The most useful pointers in this category are 
  * branch pointers and 
  * HEAD pointers.

**Branch pointers** always point to the last commit on a branch, so when a new commit is inserted into a branch, the branch pointer is automatically updated to point to the new commit. 

Git uses a **HEAD pointer** to mark the current active branch. In contrast to the branch pointers, which are fixed on the last commit, we can reposition HEAD to any commit on any branch. 

* The second type of pointers are **labels**. We can create labels for commits of interest such that instead of using their Ids, we
can use labels to access them. 

To access a commit, we can use:
* absolute addressing - we can switch on a commit using its Id.
* relative addressing - the commit position relative to an already known pointer is used.


Git supports three types of relative access: 
* the depth operator “~”, 
* the horizontal parent operator “^”, and
* the range operator “..”. We can access the same note with different addressing patterns: MASTER~2 is the same as MASTER ^1~2

Example

The tilde operator “~” indicates a commit relative to the specific point
on the same branch. The left side of the operator is the target pointer, and
the right side is the number of commits before the target point:
```
MASTER~1: One commit before MASTER
MASTER~3: Three commits before MASTER
6ca0867~2 means two commits before the commit with Id 6ca0867
```
And generally
```
Pointer~n: n commit before Pointer
```

Commits could have multiple parents. This happens when two or more
branches are merged. We can specify the parent we need by using the caret
operator “^”.
```
MASTER^1: First parent of the commit that MASTER points
MASTER^2: Second parent of the commit that MASTER points
```
And in general
```
Pointer^n: nth parent of Pointer
```

The double dot “..” is a range operator. It returns the commits in
between the selected range.
```
MASTER~4..MASTER~1: Selects commits in between four commits ahead of MASTER (not including the fourth one) and the one before MASTER
```


All commits, files and directories inside the commits, and all files inside
the stage area have their unique identifiers.
```
git log --oneline # show commits id
git ls-tree 4e9d822  #  ls-tree command shows the contents of a commit. Files with unique ids
git show 8d29b8d0    # open file using unique id from previous command
git ls-tree d7a6244  # if id is directory command show it content

git ls-file --stage  #  show ids files in staging area
```

#### Comparing
Git supports four comparing algorithms – Myers, Patience, Minimal, and
Histogram – to calculate differences between files. These algorithms
support comparing files, commits, and branches.

```
git diff File1.txt # differences between the stage area and workspace
git diff --staged -- File1.txt # compares the last commit in the local repository and the stage area copy
git diff MASTER -- File1.txt # compare local repository with the workspace
```

#### Branches
Git branches are pointers. When a new branch is created, nothing is
recreated or copied into a new location. All commits remain in their place,
and a new pointer is added on the commit chain.

Each time only one branch could be active. Git uses pointer named HEAD to mark the current active branch.
When we switch between branches, HEAD is automatically switched in the background.

Normally HEAD points to the last commit on the
current active branch; however, it is not mandated to be on the last commit
all the time. We can move the HEAD position to any commit on the current
active branch. This is useful when we need to return the contents of the
workspace back to a specific point in time.
