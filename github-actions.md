---
tags:
  - git
  - vcs
---

# Github actions

Creating a CI/CD pipeline with GitHub Actions involves defining workflows in YAML files that specify the steps to be executed in response to certain events.
The workflows are stored in the `.github/workflows/` directory of your repository.
* Deﬁne a workﬂow: You create a YAML ﬁle to deﬁne the workﬂow, including its name, trigger events (like push or pull_request), and jobs.
* Specify jobs and steps: Each job can run in parallel and consists of multiple steps, which can include actions, shell commands, or scripts.

