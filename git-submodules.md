https://git-scm.com/book/en/v2/Git-Tools-Submodules

Submodules allow you to keep a Git repository as a subdirectory of another Git repository. This lets you clone another repository into your project and keep your commits separate.

1. Add existing project as submodule * git submodule add*:
```
git submodule add <remote_url> <destination_folder>  # desctination folder is optional
```

```
$ git submodule add https://github.com/chaconinc/DbConnector
$ git status
```
By default, submodules will add the subproject into a directory named the same as the repository, in this case “DbConnector”. You can add a different path at the end of the command if you want it to go elsewhere.
```
.gitmodules file. 

[submodule "DbConnector"]
	path = DbConnector
	url = https://github.com/chaconinc/DbConnector
```

```
git config submodule.DbConnector.url PRIVATE_URL
```

2. 
```
$ git commit -am 'Add DbConnector module'
```

3.
```
git push origin master
```

***
### Cloning a Project with Submodules
```
$ git clone https://github.com/chaconinc/MainProject  # powstanie DbConnector ale pusty
$ git submodule init                                  # pobranie danych submodule
```
W jednym kroku
```
$ git clone --recurse-submodules https://github.com/chaconinc/MainProject
```