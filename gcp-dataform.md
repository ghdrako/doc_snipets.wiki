---
tags:
  - cloud
  - gcp
---

# GCP dataform

* https://github.com/Dataform-co/Dataform
* https://cloud.google.com/dataform/docs
* https://cloud.google.com/dataform/docs/overview
* https://cloud.google.com/dataform/docs/javascript-in-dataform
* https://cloud.google.com/dataform/docs/assertions
* https://cloud.google.com/dataform/reference/rest/v1beta1/projects.locations.repositories/
* https://github.com/hashicorp/terraform-provider-google
* https://medium.com/cts-technologies/dataform-whats-the-story-ffa66d83d484

fully managed Google Cloud service
feature:
* A SQL-based language for defining data transformations.
* A serverless orchestration engine to schedule transformations and determine dependencies.
* A cloud development environment IDE with integrated version control. Code can be deployed to development, test, and production environments easily and securely.

The biggest difference is that dataform uses JavaScript as its scripting language whilst dbt opts for [Jinja,](https://jinja.palletsprojects.com/en/3.1.x/) a web templating engine for Python.

Dataform v dbt Cloud
dbt Cloud requires a monthly subscription plus any charges incurred on the data platform . . .
whereas Dataform is free to use with only the data platform charges incurred.