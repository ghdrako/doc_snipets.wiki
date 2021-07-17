Jenkins supports a type of script called a declarative pipeline script that allows a concise definition of steps needed to build, test, and deploy software. This script is conventionally known as a Jenkinsfile.

Because these scripts are written using the Groovy language (see https://groovy-lang.org/), you can declare variables, write functions, and use many features of this very powerful language to help you build and deploy your software. Jenkins supports both a free-form scripting style and a more structured declarative style of script that uses a special Groovy DSL to provide more scaffolding for concise scripts.

https://www.jenkins.io/doc/book/pipeline/jenkinsfile/

You can either directly enter these scripts into a Jenkins job definition or store them in version control. If you put a file called Jenkinsfile in the root of a version control repository, Jenkins can discover those files if it gets configured to talk to a version control system such as GitHub.

0. Instal plugins: Docker plugin and Docker Pipeline
1. create a new job of type Pipeline
2. Call it Hello Docker
3. In the Pipeline section, enter this script
````
pipeline {
     agent { docker { image 'alpine:20191114' } }
     stages {
         stage('build') {
             steps {
                 sh 'echo "Hello, World (Docker for Developers Chapter 7)"'
             }
         }
     }
}
````
4. Save the job and click on the Build Now link
5. Follow the link for #1 that appears on the left and then click on the Console Output button.
