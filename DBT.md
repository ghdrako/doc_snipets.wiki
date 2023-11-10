### DBT
 dbt is just a transformation tool and does not handle data movement outside the data store it connects to. So when you consider
extract-transform-load (ETL) and extract-load-transform (ELT) designs, this tool is only the **transform component** of these patterns. 


* DBT Cloud
* DBT Core, open source CLI (Command Line Interface) tool that you can set up on your managed environments.

#### Structure of a DBT Project
```
root/
├─ analyses/
├─ dbt_packages/
├─ logs/
├─ macros/
├─ models/
│ ├─ example/
│ │ ├─ schema.yml
│ │ ├─ my_second_dbt_model.sql
│ │ ├─ my_first_dbt_model.sql
├─ seeds/
├─ snapshots/
├─ target/
├─ tests/
├─ .gitignore
├─ dbt_project.yml
├─ README.md

```

#### dbt_project.yml
This file must be in the root of the project, and it is the main configuration file for your project, containing pertinent information for DBT properly operate. Project default configurations will be stored here, and all objects will inherit from it unless overridden at the model level.
* name: [Mandatory] the name of the DBT project. We recommend changing this configuration to your project name. Also, remember to
change it in the model’s section and the dbt_project.yml file. 
* version: [Mandatory] core version of your project;
* config-version: [Mandatory] version 2 is the currently available version;
* profile: [Mandatory] profile DBT uses to connect to your data platform;
* [folder]-paths: [Optional] where [folder] is the list of folders in the DBT project. It can be a model, seed, test, analysis, macro, snapshot, log, etc. For example, the model-paths will state the directory of your models and sources. The macro-paths is where your macros code live, and so on;
* target-path: [Optional] path will store compiled SQL files;
* clean-targets: [Optional] list of directories containing artifacts to be removed by dbt clean command;
* models: [Optional] default configuration of the models.
```
models:
  dbt_analytics_engineer_book:
    staging:
      materialized: view
```

#### packages.yml
Packages are standalone DBT projects that tackle specific problems and can be reused and shared across organizations. They are projects with models and macros; by adding them to your project, those models and macros will become part of it.
To access those packages, initially, you need to define them in the ``packages.yml`` file. The detailed steps are as follows:
* First, you must ensure that the ``packages.yml`` file is in your DBT project. If not, please create it at the same level as your
``dbt_project.yml`` file;
* Inside the DBT ``packages.yml`` file, define the packages you want to have available for use inside your DBT project. You can install packages from sources like DBT hub, Git repositories, such as GitHub or GitLab, or even packages you have stored locally. 
* Finally, just run ``dbt deps`` to install the defined packages. Unless you configure differently, by default, those packages get installed in the dbt_packages directory.
Example 2-6. packages.yml - syntax used to install it from the DBT hub, Git, or locally.
```
packages:
- package: dbt-labs/dbt_utils
version: 0.9.2
 - git: "https://github.com/dbt-labs/dbt-utils.git"
revision: 0.9.2
- local: /opt/dbt/bigquery
```

#### DBT test
* https://docs.getdbt.com/reference/resource-properties/tests#out-of-the-box-tests
* https://www.datafold.com/blog/7-dbt-testing-best-practices
#### DBT Tools
* https://meltano.com/blog/top-5-of-dbt-packages-and-tools-in-2022/
#### Repozytorim pakietów dla dbt
* https://hub.getdbt.com/


