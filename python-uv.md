* https://docs.astral.sh/uv/
* https://emily.space/posts/251023-uv
* https://news.ycombinator.com/item?id=45751400
* https://github.com/astral-sh/uv

#### Install
```
# On macOS and Linux.
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows.
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Initializing a new project
```
$ uv init explore-uv
$ cd explore-uv
$ tree -a
.
├── .gitignore
├── .python-version
├── README.md
├── hello.py
└── pyproject.toml
```
Git is automatically initialized and main git-related files like `.gitignore` and an empty `README.md` are generated. `.python-version` file contains the Python version used for the project, while `pyproject.toml` serves as the main configuration file for project metadata and dependencies.

#### Adding initial dependencies to the project
```
$ uv add scikit-learn xgboost
```
The first time you run the add command, UV creates a new virtual environment in the current working directory and installs the specified dependencies. On subsequent runs, UV will reuse the existing virtual environment and only install or update the newly requested packages, ensuring efficient dependency management.

UV uses a modern dependency resolver that analyzes the entire dependency graph to find a compatible set of package versions that satisfy all requirements.
The resolver considers factors like version constraints, Python version compatibility, and platform-specific requirements to determine the optimal set of packages to install.

UV also updates the pyproject.toml and uv.lock files after each add command.
```
$ cat pyproject.toml
[project]
name = "explore-uv"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.9"
dependencies = [
    "scikit-learn>=1.5.2",
    "xgboost>=2.0.3",
]
```

#### remove a dependency 
```
$ uv remove scikit-learn
```
remove a dependency from the environment and the `pyproject.toml` file

#### Running Python scripts with UV
```
$ uv run hello.py
```
The run command ensures that the script is executed inside the virtual environment UV created for the project. 

### Managing Python Versions in UV
#### Listing existing Python versions
```
$ uv python list --only-installed
```
UV can discover existing installations by default. 
#### Changing Python versions for the current project 
```
$vi .python-version
...
requires-python = ">=3.9"


$ uv sync
```
The command first checks against existing Python installations. If the requested version isn't found, UV downloads and installs it inside the /Users/username/.local/share/uv/python path. UV also creates a new virtual environment inside the project directory, replacing the old one. 

This new environment doesn't have the dependencies listed in your pyproject.toml file, so you have to install them with the following command:
```
$ uv pip install -e .
```

### UV tools
Some Python packages are exposed as command-line tools.  UV provides two special interfaces to manage these packages:
1. Using uv tool run:
```
$ uv tool run black hello.py
```
2. Using the shorter and more convenient uvx command:
```
$ uvx black hello.py
```