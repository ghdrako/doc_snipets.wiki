* https://pl.euro-linux.com/blog/ansible-w-eurolinuxie-czesc-piata-role/

Roles provide a framework for fully independent, or interdependent collections of variables, tasks, files, templates, and modules.

In Ansible, the role is the primary mechanism for breaking a playbook into multiple files. This simplifies writing complex playbooks, and it makes them easier to reuse. The breaking of playbook allows you to logically break the playbook into reusable components.

Roles are not playbooks. Roles are small functionality which can be independently used but have to be used within playbooks. There is no way to directly execute a role. Roles have no explicit setting for which host the role will apply to.

Top-level playbooks are the bridge holding the hosts from your inventory file to roles that should be applied to those hosts.

#### Role Structure
Roles have a structured layout on the file system.
Each role is a directory tree in itself. The role name is the directory name within the /roles directory.
```
$ ansible-galaxy -h 
ansible-galaxy [delete|import|info|init|install|list|login|remove|search|setup] [--help] [options] ... 
```
Rola to zbiór zadań (tasks), uchwytów (handlers), plików (files), metainformacji (meta), szablonów (templates) i zmiennych (vars).
```
mkdir ­p roles/web_server/{files,handlers,meta,templates,tasks,vars}
```

#### Create Role Directory
```
ansible-galaxy init --force --offline vivekrole 
```


##### Meta
Meta zawiera metainformację – np. zależność od innych ról, minimalną wersję ansible, nazwę autora dla ansible-galaxy itp.
```
meta/main.yml:
dependencies: []
```
##### Files
Do files wrzucamy statyczne pliki, które umieszczamy na serwerze. Mogą być to gotowe konfiguracje niewymagające od nas szablonowania.
Np configuracje nginxa , definicje serwisy systemd itd

#### Vars
W naszych zmiennych będziemy trzymać nazwę domenową projektu, jego położenie, środowisko virtualne i nazwę aplikacji i adres repozytorium gitowego.

­­­---
vars/main.yml:
domain: helloworld.local
virtenv_dir: /var/app/hello_virt_env
app_dir: /var/app/hello
uwsgi_ini_name: hello_uwsgi.ini
app_name: hello
git_repo: https://github.com/EuroLinux/hello_world_django2.git
```



#### Utilizing Roles in Playbook
```
--- 
- hosts: tomcat-node 
roles: 
   - {role: install-tomcat} 
   - {role: start-tomcat} 
```
