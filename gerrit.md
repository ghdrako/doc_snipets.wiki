### gerrit
* https://www.mediawiki.org/wiki/Gerrit/Tutorial
* http://gerrithub.io/

Basically: You submit your proposed software change (often called "patch", in Gerrit called "changeset") as a new branch. If the first version ("patchset 1") is not yet perfect, you can make more changes ("amend") in that branch ("patchset 2", etc.). Once a patchset receives a "+2" review, it will get accepted and merged into the main branch of the code repository (usually called "master"). Merging means that your change is included by default when anyone checks out or downloads that code repository. 


#### Config for gerrit
git config --global url."ssh://<gerrit_user>@<gerrit_url>:29418/".insteadOf "ssh://<gerrit_url>:29418/"


#### Clone repo
```
git clone ssh://<gerrit_user>@<gerrit_url>:29418/<repo_name> && scp -p -P 29418 <gerrit_user>@<gerrit_url>:hooks/commit-msg <repo_name>/.git/hooks/
```

#### Push changes to repo 
```
git push origin --no-thin HEAD:refs/for/master
```

#### Pobranie refow z repozytorium
```
git fetch origin "+refs/changes/*:refs/remotes/origin/changes/*"
```

#### Create branch
```
git checkout -b name_of_branch origin/master
```

#### Wyslanie localnego brancha do gerrita
```
git push origin HEAD
```


#### Drop local repo
```
git branch -d acphotfix  # drop local brantch merged
git branch -D acphotfix  # drop local brantch not merged
```
The ``-d`` option will delete the branch only if it has already been pushed and merged with the remote branch. Use ``-D`` instead if you want to force the branch to be deleted, even if it hasn't been pushed or merged yet.
#### Drop remote repo
```
git push origin --delete acphotfix # drop  remote branch
```
You can also use this shorter command to delete a branch remotely: ``git push <remote> :<branch>``

For example: 
```
git push origin :fix/authentication
git push origin :acphotfix
```

Try to synchronize your branch list using:
```
git fetch -p
```
The ``-p`` flag means "prune". After fetching, branches which no longer exist on the remote will be deleted.