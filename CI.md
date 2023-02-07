CI checks for the application, like 
* code stability, 
* code quality, 
* code coverage, 
* unit testing, 
* security testing, and
* functional testing

#### Pipeline
*  Pre-Deployment checks
  * Code Stability
  *  Code Quality
  *  Unit Testing, Code Coverage, Security Testing
*  Intermediate Operations
  * Artifact Management in Continuous Integration.
  * DB versioning while making database-related changes
* Post Deployment checks
  * Smoke Testing
  * Regression Testing
  * API Testing
* Notifications
* Branching Strategy



### Branching strategy:
Common development branch from which developers can create their own feature branches. As soon as they are done with the features, they can raise a PR(Pull Request) for the main development branch. After the testing of features, we can raise the PR for the production branch from the development branch.

### Quality Assurance (QA) 
* Code stability - protects the codebase from rogue changes that might hurt more than they will help. It aims to keep the build job stable.
stability of code check means checking whether code is in a compliable state or if new changes are breaking already compliable code in any way. So, in code stability, we will compile the application code to check whether it is breaking the application.
* code quality check involves keeping the code standard high.
* Unit testing - test focuses on individual features to make sure they are stable
* code coverage - metric shows how many lines of code are covered by the test cases. Having this strengthens one’s confidence in code quality. It is a sort of double-checking that raises the standard of code.
* security testing will ensure that code is not susceptible to commonly known threats. This test involves checking things like ensuring that no key is committed in the codebase, code cannot be exploited with query manipulation, and that the exceptions are handled as per security policies.

In the **pull-based** mechanism, our CI server will continuously poll the git repository of the application to see if there are any
new changes. But in the **push-based** mechanism, we will configure a webhook in our git repository that will send an event to our CI server for every commit or action in the repository.