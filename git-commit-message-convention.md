---
tags:
  - git
  - vcs
---

# Git commit message convention

https://www.conventionalcommits.org/en/v1.0.0/


```
<type>[optional !][optional scope]: <description>

[optional body]

[optional footer(s)]
```

Example
```
feat: allow user to keep logged in
fix: messages are now serialized correctly
feat(api)!: removed the old way users are handled
ci(deployment): the application will now be deployed on nonlive as well
```

#### Use [git hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) to enforce Conventional Commits
```

```
mkdir <repo path>/.githooks
touch <repo path>/.githooks/commit-msg
chmod +x .githooks/commit-msg
git config core.hooksPath .githooks
```