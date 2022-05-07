### Installing Jenkins with Docker
```
$ docker run -p <host_port>:8080 -v <host_volume>:/var/jenkins_home jenkins/jenkins
```
We need to specify the following parameters
* host_port  -  The port on which Jenkins is visible outside of the container
* host_volume - This specifies the directory where the Jenkins home is mapped. It needs to be specified as volume  because it contains the configuration, pipeline builds, and log

1. Prepare the volume directory ``` $ mkdir $HOME/jenkins_home ```
2. Run the Jenkins container:
```
$ docker run -d -p 8080:8080 \
 -v $HOME/jenkins_home:/var/jenkins_home \ 
 --name jenkins jenkins/jenkins

# powershell
docker run -d -p 8080:8080 `
 -v C:\Projects\docker\jenkins\jenkins_home:/var/jenkins_home `
 --name jenkins jenkins/jenkins


```
3. Check whether Jenkins is running ``` $ docker logs jenkins ```

After performing these steps, you can access your Jenkins instance at http://localhost:8080/

### Using job
1. Create a job
2. Fill in the Enter an item name textbox by providing the name of the project in ex. hit_counter.
3. Click Freestyle project and then click OK
4. In the General tab, select the Discard old builds option so that the old builds do not eat up your disk space. Jenkins will do the housekeeping.
5. In the Source Code Management tab, select Git. In Repository URL, enter https://github.com/<your GitHub username>/hit_counter ( need Git Plugin)
6. In the Build Triggers tab, select Poll SCM. This is where you specify how often you want Jenkins to perform the tests. 
    * ```` H/5 * * * * ```` this means that you want Jenkins to perform the test every minute
    * ```` H * * * * ````, this means the polling will be done every hour. If you do it as
    * ````H/15 * * * * ```` the polling will be done every 15 minutes. 
7. Click your mouse outside the textbox. If you entered the code correctly, Jenkins will show the message stating when it will execute the next job. Otherwise, it will display an error in red.
8. Click the Build tab. Click Add build step. Select Execute shell and write:
  > ````
  > docker login -u <login> -p <password>
  > docker build -t hit_counter .
  > docker tag hit_counter akdevops/hit_counter
  > docker push akdevops/hit_counter
  >````
9. Click on Build Now from the menu on the left.