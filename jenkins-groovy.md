* https://www.eficode.com/blog/jenkins-groovy-tutorial
* https://jenkinsci.github.io/job-dsl-plugin/#plugin/groovy
* https://gist.github.com/mubbashir/484903fda934aeea9f30
* https://www.jenkins.io/doc/book/pipeline/syntax/#scripted-pipeline
* https://www.jenkins.io/doc/pipeline/steps/#pipeline-steps-reference
* https://stackoverflow.com/questions/37800195/how-do-you-load-a-groovy-file-and-execute-it
* https://www.tech-notes.net/groovy-cheatsheet/


### seed Job
* https://www.linkedin.com/pulse/jenkins-automation-using-groovy-priyanshi-kaila
A seed Job has to be created manually that too only once and all the Jobs are automatically configured by it. This is called the Jenkinsfile Approach. Jenkinsfile is a text file that contains the definition of all the Jobs. Job DSL Plugin is required for creating automatic jobs using a Jenkinsfile.
* CREATING THE SEED JOB

Seed Job has to be made only once manually. It will pull the GitHub repo and configure other specified Jobs whenever the Developer pushes the code. This can be done by creating a GitHub Hook Trigger.

In the Seed Job set the Build Options to "GitHub hook trigger for GITScm polling" so that whenever the Developer pushes the code the Job is automatically build.

For building the further Jobs by using the Seed Job you need to set the file name in which the DSL Script is present in the "DSL Scripts" option of the Seed Job.


### [Shared libraries](https://jenkins.io/doc/book/pipeline/shared-libraries)
Pipeline has support for creating [shared libraries ](https://jenkins.io/doc/book/pipeline/shared-libraries)which can be defined in external source control repositories and loaded into existing pipelines

A [shared library](https://jenkins.io/doc/book/pipeline/shared-libraries) is defined with a name, a source code retrieval method such as by SCM, and optionally a default version. The name should be a short identifier as it will be used in scripts.
```
(root)
+- src # Groovy source files
|
+- vars
|
+- test # unit test files
|
+- resources # resource files
| 
```
* ``src`` directory is added to the classpath when executing pipelines.
* ``vars`` directory hosts script files that are exposed as a variable in pipelines. The name of the file is the name of the variable in the pipeline. 
* ``resources`` directory all the non-Groovy files/helper scripts required for the pipeline can be managed in this folder, from the above structure the sample. JSON template is stored in the resources folder and can be called in the shared library using libraryResource function.
#### call the library
```
@Library('my-shared-library') _ 
```

#### Sample of writing functions in the Groovy shared library
```
// src/org/foo/Zot.groovy
#!/usr/bin/groovy
package org.foo

def myFunction(repo) {
  sh "echo this is my function in Shared Library"
}

return this 
```
####  Defining shared library [global variables](https://jenkins.io/doc/book/pipeline/shared-libraries//#defining-global-variables)
The vars directory hosted scripts that define global variables accessible from the pipeline.
```
+- vars
| +- myVariables.groovy
```
Internally, scripts in the vars directory are instantiated on-demand as singletons. This allows multiple methods to be defined in a single .Groovy file for convenience.