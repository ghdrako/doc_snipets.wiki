* https://github.com/fabric/fabric
* https://www.pythonforbeginners.com/systems-programming/how-to-use-fabric-in-python
* https://www.fabfile.org/


```
from fabric import Connection,task
@task
  c.run('git pull origin master')
  c.run('docker-compose down')
  c.run('docker-compose up -d')
  c.run('systemctl restart nginx')

hosts = [server1.example.com','server2.example.com']
deploy_to_server(host,'admin','path/to/ssh_key')
```



```
from fabric import Connection,task

@task
  c.run('git pull origin master', warn=True)
  c.run('source venv/bin/activate && pip install -r requirements.txt', warn=True)
  c.run(systemctl restart my_web_app', warn=True)
  print("Deploy succesfully")
deploy()
```


```
import docker

client = docker.from_env()
# Pulling image
image = client.images.pull('python:3.8-slim')
# Running containers
container = client.containers.run(image,detach=True,name='my_python_app')
# Listening container
print(container.name)
container = client.containers.get('my_python_app')
container.stop()
```
