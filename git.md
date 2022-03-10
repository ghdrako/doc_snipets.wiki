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