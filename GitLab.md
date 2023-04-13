Verify connection after add keys to gitlab
```
ssh -T git@gitlab.example.com # shoud see “Welcome to GitLab, @username!” message
ssh -Tvvv git@gitlab.example.com  # to debug problems
```

#### Using Different Keys for Different Repositories
```
git config core.sshCommand "ssh -o IdentitiesOnly=Yes -i ~/.ssh/private-key-filename-for-this-repository -F/dev/null"
```

#### Using Different Accounts on a Single GitLab Instance
```

```

### Refreshing Fork
https://forum.gitlab.com/t/refreshing-a-fork/32469

GitLab Repository Mirror
Navigate into Settings > Repository > Mirroring repositories.
* Add the upstream URL
* Mirror direction: Pull
* Tick Only mirror protected branches (optional)
This feature is available in the Premium tier: [Pull from a remote repository | GitLab](https://docs.gitlab.com/ee/user/project/repository/mirror/pull.html)


### Remove protecting on branche
Go to project: "Settings" → "Repository" → scroll down to "Protected branches".

And add to ``Allwed to push``

### API for GitLab
* https://docs.gitlab.com/ee/api/projects.html#archive-a-project
In example archive project
