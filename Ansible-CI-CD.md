1. First, you must install and configure the Ansible plugin for Jenkins to use Ansible inside the Jenkins pipeline job. Refer to the documentation at 
  * https://www.jenkins.io/doc/pipeline/steps/ansible/
  * https://plugins.jenkins.io/ansible/
2. Then, you must install and configure Ansible and its required packages on the Jenkins server (or the Jenkins agent machine) as the Ansible playbook will be executed from the Jenkins machine. 
3. To trigger the Jenkins pipeline job, the build trigger must be configured on the Jenkins job


Once the Ansible plugin has been installed and configured, an Ansible playbook can be executed from the Jenkins server (or the agent) by calling it inside the pipeline stages.
```
pip

```
