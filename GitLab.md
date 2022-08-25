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