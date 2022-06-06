Jenkins supports a type of script called a declarative pipeline script that allows a concise definition of steps needed to build, test, and deploy software. This script is conventionally known as a Jenkinsfile.

Because these scripts are written using the Groovy language (see https://groovy-lang.org/), you can declare variables, write functions, and use many features of this very powerful language to help you build and deploy your software. Jenkins supports both a free-form scripting style and a more structured declarative style of script that uses a special Groovy DSL to provide more scaffolding for concise scripts.

https://www.jenkins.io/doc/book/pipeline/jenkinsfile/

All avaliabble blocks: www.jenkins.io/doc/book/pipe line/syntax/#stages

Each pipeline must use these predefined block attributes or sections:
* agent
* environment
* post
* stages
* steps

#### agent
The agent section defines where the whole Pipeline, or a specific stage, runs. It is positioned right at the beginning of the pipeline {} block and is compulsory. Additionally, you can also use it inside the stage directive, but that’s optional.

The agent section allows specific parameters to suit various use-cases.
* ```Any``` - run on any agent available in Jenkins
* ```None``` - inside your pipeline {} block to stop any global agent from running your pipeline. In such a case, each stage directive inside your pipeline must have its agent section.
```
pipeline {
    agent none
    stages {
        stage('Parallel Testing') {
            parallel {
                stage('Test with Firefox') {
                    agent {
                        label 'Windows2008_Firefox'
                    }
                    steps {
                        echo "Testing with Firefox."
                    }
                }
                stage('Test with Chrome') {
                    agent {
                        label 'Windows2008_Chrome'
                    }
                    steps {
                        echo "Testing with Chrome."
                    }
                }
            }
        }
    }
}

```
* ```Label``` - Run your complete pipeline, or stage, on an agent available in Jenkins with a specific label
```
agent {
    label 'windows2008_Chrome'
}
```
* ```Node```
Run your complete pipeline, or stage, on an agent available in Jenkins with a specific label. The behavior is similar to the Label parameter. However, the Node parameter allows you to specify additional options such as custom Workspace. Workspace, or Jenkins Pipeline workspace, is a reserved directory on your Jenkins agent, where all your source code is downloaded and where your builds are performed.
```
pipeline {
    agent {
        node {
            label 'ubuntu_maven'
            customWorkspace '/some/path'
        }
    }
    stages {
        stage('Build') {
             steps {
                sh 'mvn -B clean verify'
             }
        }
    }
}

```
* ```docker```
Run your complete Pipeline, or stage, inside a docker container. The container will be dynamically spawned on a pre-configured docker host.
The docker option also takes an args parameter that allows you to pass arguments directly to the docker run command.
```
agent {
    docker {
        image 'ubuntu:trusty'
        label 'ubuntu_maven'
        args  '-v /tmp:/home/dev'
    }
}
```
* ```dockerfile```
Run your Pipeline, or stage, inside a container built from a dockerfile . To use this option, the Jenkinsfile and the dockerfile should be present inside the root of your source code.
```
agent {
    dockerfile true
}
```
```
agent {
    dockerfile {
        dir 'someSubDir'
    }
}
```
```
agent {
    dockerfile {
        filename 'Dockerfile.maven'
        dir 'someSubDir'
    }
```
```
agent {
    // Equivalent to "docker build -f Dockerfile.maven --build-arg version=0.0.7 ./someSubDir/
    dockerfile {
        filename 'Dockerfile.maven'
        dir 'someSubDir'
        additionalBuildArgs  '--build-arg version=0.0.7'
    }
}
```

***
The agent section defines the worker or machine where the
pipeline will be executed. This section must be defined at the
top level inside the pipeline block or overridden at the stage
level. The agent can be any of the following:
* Jenkins worker or node
* Docker container based on a Docker image or a custom Dockerfile 
* Pod deployed on a Kubernetes cluster

#### environment
The environment section contains a set of environment
variables needed to run the pipeline steps. The variables can
be defined as sequences of key-value pairs. These will be
available for all steps if the environment block is defined at
the pipeline top level; otherwise, the variables can be stage-
specific. You can also reference credential variables by using
a helper method ```credentials()```
```
pipeline{
    environment {
        REGISTRY_CREDENTIALS= credentials('DOCKER_REGISTRY')
        REGISTRY_URL = 'https://registry.domain.com'
    }
    stages {
        stage('Push'){
            steps{
                sh 'docker login $REGISTRY_URL --username
                $REGISTRY_CREDENTIALS_USR --password $REGISTRY_CREDENTIALS_PSW'
            }
        }
    }
}

```
The Docker registry username and password are accessible
automatically by referencing the REGISTRY_CREDENTIALS_USR and
REGISTRY_CREDENTIALS_PSW environment variables. Those
credentials are then passed to the docker login command to
authenticate with the Docker Registry before pushing a
Docker image.

#### post
The post section contains commands or scripts that will be
run upon the completion of a pipeline or stage run,
depending on the location of this section within the pipeline.

The pipeline build status
can be fetched by using either the currentBuild.result
variable or the post-condition blocks always, success, unstable,
failure, and so forth.

```
pipeline{
    post {
        always {
            echo 'Cleaning up workspace'
        }
        success {
            slackSend (color: 'GREEN', message: \
                   "${env.JOB_NAME} Successful build")
        }
        failure {
            slackSend (color: 'RED', message: "${env.JOB_NAME} Failed build")
        }
    }
}

<!--StartFragment-->

Condition | Description
-- | --
always | Run the steps in the post section in every case.
changed | Run the steps in the post section only if the completion status of your current Pipeline or stage run is different from its previous run.
fixed | Run the steps in the post section only if your current Pipeline or stage run is successful and the previous run failed or was unstable.
regression | Run the steps in the post section only if your current Pipeline or stage status is a failure, unstable, or aborted, and the previous run was successful.
aborted | Run the steps in the post section only if your current Pipeline or stage has an “aborted” status.
failure | Run the steps in the post section only if your current Pipeline or stage has failed.
success | Run the steps in the post section only if your current Pipeline or stage is successful.
unstable | Run the steps in the post section only if the current Pipeline or stage run is unstable, usually caused by test failures, code

<!--EndFragment-->

```
#### stages
The stages section is the core of the pipeline. This section
defines what is to be done at a high level. It contains a
sequence of more stage directives for each discrete part of
the CI/CD workflow.
Finally, the steps section contains a series of more steps to
be executed in a given stage directive.
```
pipeline{
    agent any
    stages {
        stage('Test'){
            steps {
                sh 'npm run test'
                sh 'npm run coverage'
            }
        }
    }
}

```
The listing defines a Test stage with instructions to run unit tests and generate code coverage reports.

You can either directly enter these scripts into a Jenkins job definition or store them in version control. If you put a file called Jenkinsfile in the root of a version control repository, Jenkins can discover those files if it gets configured to talk to a version control system such as GitHub.

### Test Jenkinsfile
* developing the code within the Jenkins server as a pipeline project first. Then, you can convert it to a Jenkinsfile afterward.
* use Blue Ocean mode as a playground
* declarative pipeline linter application that you can run against Jenkinsfiles, outside Jenkins, to detect problems early.
you can use the Jenkins RESTful API to validate the Jenkinsfile syntax by issuing an HTTP/HTTPS
POST reques
```
curl -X POST -L --user USERNAME:TOKEN JENKINS_URL/pipeline-model-converter/validate -F "jenkinsfile=<Jenkinsfile"
```
```
ssh -p $JENKINS_SSHD_PORT $JENKINS_HOSTNAME declarative-linter < Jenkinsfile
```
Replace ```JENKINS_HOSTNAME``` and ```JENKINS_SSHD_PORT``` variables based on the URL and port where you are running Jenkins.


* Jenkins Replay button - similar to the Rebuild button but allows you to edit the Jenkinsfile content just before running the job.The Replay button feature allows for quick modifications and execution of an existing pipeline without changing the pipeline configuration or creating a new commit. It’s ideal for rapid iteration and prototyping of a pipeline

***
### Simple pipline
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

***
### Connect to server using ssh
 centos@192.2.0.10 is <user>@<ip server to connect> 
1. Generate ssh key
````
ssh-keygen -t rsa -b 2048 -f jenkins.shipit

cat jenkins.shipit
````
2.go to your Jenkins home page, and in the left-hand menu, navigate to the Manage Jenkins link, then to the Manage Credentials link, then navigate to System | Global credentials (unrestricted) of the kind SSH Username with private key.
3.  Give it the ID of jenkins.shipit and enter the username of the non-root user from the server
4. Past connetent jenkins.ship to key textpox and save
5.Copy the SSH public key, jenkins.shipit.pub, from your local system to the production server and append it to the ~/.ssh/authorized_keys file.
````
prod=centos@192.2.0.10
ssh $prod mkdir -p .ssh
ssh $prod tee -a .ssh/authorized_keys < jenkins.shipit.pub
ssh $prod chmod 700 .ssh ssh $prod chmod 600 .ssh/authorized_keys
````
6. pipline 
````
pipeline {
   agent any
   stages {
      stage('SSH') {
         steps {
            withCredentials([sshUserPrivateKey(
                credentialsId: 'jenkins.shipit',
                keyFileVariable: 'keyfile')]) {
                    sh '''
prod=centos@192.2.0.10
cmd="docker ps"
ssh -i "$keyfile" -o StrictHostKeyChecking=no $prod $cmd

                       '''
                }
         }
      }
   }

''''

### Using Git and GitHub to store your Jenkinsfile
1. Sign in to GitHub, and go to https://github.com/settings/tokens and generate a token that has both the repo and admin:repo_hook scopes. Copy the generated token to the clipboard.
2. navigate through credentials to the Jenkins global credentials and create a Global credentials (unrestricted) credential of the type Username with password and put in your GitHub username, paste the security token from the clipboard, and give it an ID of github.repo.username and a description of GitHub repo credentials (username), but replace username with your actual GitHub username. 




```
pipeline {
    agent {
        node {
            label 'master'
        }
    }
    stages {
        stage('Build') {
            steps {
                sh 'mvn clean verify -DskipITs=true'
            }
        }
        stage('Static Code Analysis') {
            steps {
                sh 'mvn clean verify sonar:sonar'
            }
        }
        stage ('Publish to Artifactory') {
            steps {
                script {
                    def server = Artifactory.server 'Default Artifactory'
                    def uploadSpec = """{
                        "files": [
                            {
                                "pattern": "target/*.war",
                                "target": "helloworld/${BUILD_NUMBER}/",
                                "props": "Unit-Tested=Yes"
                            }
                        ]
                    }"""
                    server.upload(uploadSpec)
                }
            }
        }
    }
}

```
