* https://www.jenkins.io/doc/book/pipeline/shared-libraries/
* https://www.jenkins.io/doc/pipeline/steps/workflow-cps-global-lib/
* https://plugins.jenkins.io/workflow-cps-global-lib/

 Shared libraries provide a way to encapsulate the repeated code and create helper functions.

A shared library is a collection of folders and files stored in a source code management system (SCM). These can be stored in any SCM, but we will use a Git repository in GitHub as we have been doing throughout the book.

A Git repository containing a shared library has three folders: vars, src, and resources:
* **vars directory** - containing the functions that the Jenkinsfiles can call. The common utility functions such as helper functions for Slack are stored in the vars directory.The files in the vars directory become available to Jenkinsfiles as variables.For example, if we have vars/slack.groovy that has a function named send(), we can call the function slack.send(), referencing the slack.groovy filename as a variable.
* **src directory** - the Groovy classes with the complex business logic are stored. The src directory uses the Java source structure. 
* **resources directory** contains the static files that can be referenced from the code in the shared library. For example, if there are several functions that need a reference to the list of hosts in our environment, the list can be saved in a file in this directory.