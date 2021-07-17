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