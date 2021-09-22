To create a virtual environment, write down the following command,
where “.venv” is the name of the environment folder:
```
# macOS and Linux
# You might need to run sudo apt-get install python3-venv first
python3 -m venv .venv
# Windows
# You can also use py -3 -m venv .venv
python -m venv .venv
```
```
python -m venv $VENV_PATH
source $VENV_PATH/bin/activate
pip install ...
pip freeze > requirements.txt
deactivate
```

- Windows:
```
"python.pythonPath": "c:/dev/ala/venv/Scripts/python.exe",
```
Python: Select
Interpreter command from the Command Palette (Ctrl+Shift+P)


Opting for an interpreter sets the python.pythonPath value in your
workspace settings to the path of the interpreter. To see that setting,
select File ➤ Preferences ➤ Settings (Code ➤ Preferences ➤ Settings for
macOS), then click on the Workspace Settings tab

```
py -3 -m venv .venv
.venv\scripts\activate
python -m pip install matplotlib
```

Python: Select
Interpreter command and run the Terminal: Create New Integrated
Terminal command (Ctrl+Shift+`)) to open a terminal with that
environment activated. In the same terminal, run 
```
pip freeze > requirements.txt 
```
to create the requirements.txt file in your project folder.

```
# windows
.\env\Scripts\activate
where python
...\env\Scripts\python.exe
# linux
source env/bin/activate
which python
deactivate
```
```
pip install -r requirements.txt
```
---
### pipenv
```
$ pip install --user pipenv
$ cd project_folder
$ pipenv shell # create a virtual environment if one doesn’t already exist. Pipenv creates all your virtual environments in a default location.
               # PIPENV_VENV_IN_PROJECT — If set, use .venv in your project directory instead of the global virtualenv manager pew.
$ pipenv install requests
$ pipenv run python main.py

```

