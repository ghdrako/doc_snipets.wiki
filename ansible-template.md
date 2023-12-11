In Ansible, templates use the [Jinja2 templating engine](https://github.com/ghdrako/doc_snipets/wiki/python-jinja)

Example managing a fleet of web servers with different domains, ports,
and document roots. Rather than creating a separate configuration file
for each server, you can create a template containing variables for these
settings.
```
server {
listen {{ web_server_port }};
server_name {{ domain }};
root {{ document_root }};
}
```
Then, using Ansible's capabilities, you can deploy this template to each
server, substituting the appropriate values for each variable. This single
template can serve an entire fleet of web servers, each with its unique
configuration. By encapsulating configuration logic into templates and
utilizing variables for customization, Ansible provides a scalable,
maintainable, and consistent way to manage configurations.