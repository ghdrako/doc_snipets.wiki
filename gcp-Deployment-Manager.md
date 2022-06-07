
https://github.com/GoogleCloudPlatform/deploymentmanager-samples
https://cloud.google.com/deployment-manager/docs

#### Feature
* Parallel Deployment
* Templates, schema files
* Updates
* Input and Output parameters
* Type Providers
* References - dependencies between models,templates,configurations
* Preview Mode - review what change
* Console UI

#### Fundamentals
* Configuration
* Resource 
  * Name
  * Type
  * Properties
* Types
* Templates
  * Jinja2 - easier
  * Python - more flexible and efficient 
* Manifest
* Deployment

#### Jinja templates
* Env variable 
```
{{ env["project"] }}
```
* Loop
```
{% for n in range(nodes) %}
...
{% endfor %}
```
* Conditions
```
{% if conditionTest %}
  ...True action
{% else %}
 ...False action
{% endif %}
```

#### CI/CD


####
```
gcloud deployment-manager deployments create DEPLOYMENT_NAME --config=CONFIG --preview
gcloud deployment-manager deployments update DEPLOYMENT_NAME --config=CONFIG --preview
gcloud deployment-manager deployments cancel-preview DEPLOYMENT_NAME
gcloud deployment-manager deployments describe DEPLOYMENT_NAME
gcloud deployment-manager deployments delete DEPLOYMENT_NAME
```



#### Configuration
resources: 
* name
* type
* properties

```
resources:
- name: the-first-vm
  type: compute.v1.instance
  properties:
    zone: us-central1-a
    machineType: https://www.googleapis.com/compute/v1/projects/myproject/zones/us-central1-a/machineTypes/f1-micro
    disks:
    - deviceName: boot
      type: PERSISTENT
      boot: true
      autoDelete: true
      initializeParams:
        sourceImage: https://www.googleapis.com/compute/v1/projects/debian-cloud/global/images/debian-7-wheezy-v20150423
    networkInterfaces:
    - network: https://www.googleapis.com/compute/v1/projects/myproject/global/networks/default
      accessConfigs:
      - name: External NAT
```

#### Templates
A template file is written in either Python or Jinja2. The Deployment Manager system will interpret each template recursively and inline the results within the configuration file. As such, the interpretation of each template eventually results in the same YAML syntax for resources as that defined above for the configuration file itself.

A template is a separate file that is imported and used as a type in a configuration. You can use as many templates as you want in a configuration.

Templates allow you to separate your configuration out into different pieces that you can use and reuse across different deployments. Templates can be as generalized or specific as you need. With templates, you can also take advantage of features like template properties, environment variables, modules, and other template functionality to create dynamic configuration and template files.

```
vm-template.jinja:
- name: vm-{{ env["deployment"] }}
  type: compute.v1.instance
  properties:
    zone: {{ properties["zone"] }}
    machineType: zones/{{ properties["zone"] }}/machineTypes/n1-standard-1
    disks:
    - deviceName: boot
      type: PERSISTENT
      boot: true
      autoDelete: true
      initializeParams:
        sourceImage: projects/debian-cloud/global/images/family/debian-9
    networkInterfaces:
    - network: global/networks/default
```
```
# importing tempalte
imports:
- path: vm_template.jinja

resources:
- name: my-vm
  type: vm_template.jinja
  properties:
    zone: us-central1-a

```

```
# Deploying templates directly with the command-line tool
gcloud deployment-manager deployments create a-single-vm --template vm-template.jinja
# set these properties on the command-line using the --properties flag
gcloud deployment-manager deployments create my-igm \
    --template vm-template.jinja \
    --properties zone:us-central1-a
# specify multiple properties
gcloud deployment-manager deployments create my-igm \
    --template vm-template.jinja \
    --properties zone:us-central1-a,machineType:n1-standard-1,image:debian-9
```

#### Resource
A resource represents a single API resource. This can be an API resource provided by a Google-managed base type or an API resource provided by a Type Provider. 
* Types [Supported resource types and properties](https://cloud.google.com/deployment-manager/docs/configuration/supported-resource-types)
A base type creates a single primitive resource. For example, Google-owned base types include compute.v1.instance, storage.v1.bucket, and sqladmin.v1beta4.database, all of which are served by the respective Compute Engine V1 API, Cloud Storage V1 API, and the Cloud SQL v1beta4 Admin API.

Base types are supported by a RESTful API that supports Create, Read, Update, and Delete (CRUD) operations. You can also create additional base types by adding a type provider if the Google-owned types alone do not meet your needs. Creating a type provider exposes all resources of an API as base types that you can use. To create a type provider, you must supply an API descriptor document, which can be an [OpenAPI specification](https://github.com/OAI/OpenAPI-Specification) or a [Google Discovery](https://developers.google.com/discovery/v1/reference/apis), adjust any necessary [input mappings](https://cloud.google.com/deployment-manager/docs/configuration/type-providers/advanced-configuration-options#specifying_input_mappings) for the API, and register the type with Deployment Manager. Once created, you and other users with access to your project can use the types provided by the provider.

When you add a type provider, all resources that are provided by the API and supported by a RESTful interface with [Create, Read, Update, and Delete (CRUD)](https://cloud.google.com/deployment-manager/docs/configuration/type-providers/api-requirements) operations will be exposed as types that you can use in your deployment.

