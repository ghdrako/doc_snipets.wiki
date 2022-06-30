* **upstream** repository - (ie the ‘primary’/reference one ) - repository (or repositories) from which source code is taken - ex github/gitlab repo
* **downstream** repository - secondary -  repository (or repositories) that take changes to the code from the ‘upstream’. ex local repo
> As with a stream of water, if you are ‘downstream’ you receive whatever floats along the water, and you have to ‘push’ changes ‘upstream’. 

### Configuration
* System
```
git config –system
```
* User
```
git config –global
git config user.name “Artur Kepka”
git config user.email “akepka@o2.pl”
git config core.editor “notepad.exe”
git config –global color.ui true
```
* Project
```
git config
git config –list
cd ~
cat .gitconfig
```
### Git initialize project
* create directory to project first_git_project
```
cd first_git_project
git init
```
* Add changes
```
git add .   – dodaj wszyskie zmiany w biezacym katalogu do projektu
git commit –m „Initial commit”
```
List changes
```
git log
```
* Bug terminal is not fully functional
```
cd ~
touch .bashrc
add line: export TERM=cygwin
```
```
gitk   - GUI
git status
```
-------------------------
### Clone all remote branches in Git
```
$ git clone git://example.com/myproject
$ cd myproject
$ git branch
* master
$ git branch -a
* master
  remotes/origin/HEAD
  remotes/origin/master
  remotes/origin/v1.0-stable
  remotes/origin/experimental
$ git checkout origin/experimental
$ git checkout experimental
$ git branch
* experimental
  master
#You can actually track more than one remote repository using git remote.

$ git remote add win32 git://example.com/users/joe/myproject-win32-port
$ git branch -a
```

#### Using Git Switch
If daves_branch exists on the remote repository, but not on your local branch, you can simply type:
```
git switch daves_branch
```
Since you do not have the branch locally, this will automatically make switch look on the remote repo. It will then also automatically set up remote branch tracking.

Note that if daves_branch doesn't exist locally you'll need to git fetch first before using switch


### git cherry-pick
skopiować commita (bądź kilka commitów) z jednego brancha na drugi.
git cherry-pick [commit_id]..[commit_id]

Przyklad
Chcemy skopiowac z brancha feature 3  commity 4ce909f do 508775f 
```
git checkout feature
git log
4ce909f ...
3b8775b ...
508775f ...
208775b ...
# przelaczamy sie na branch do ktorego chemy przeniesc
git checkout master
git cherry-pick 4ce909f..208775b
```

```
git cherry-pick b2864db
# gdy conflikt
git cherry-pick --continue  # po rozwiazaniu
git cherry-pick --abort
```
```
git cherry-pick -x 119a04c  # dodana informacja z jakiego commita został stworzony ten commit
```


```
git push --set-upstream origin 
```



