create dir
```
from pathlib import Path
data_folder = Path("data")
data_folder.mkdir() 
assert data_folder.exists()
```
create files
```
subject_ids = [123, 124, 125]
extensions = ["config", "dat", "txt"]
for subject_id in subject_ids:
  for extension in extensions:
    filename = f"subject_{subject_id}.{extension}"
    filepath = data_folder / filename # Creates a file path
    with open(filepath, "w") as file:
      file.write(f"It's the file {filename}.")
```
When
you create a filepath using ``directory_path / filename`` , this operation is operating
system agnostic, meaning that the same code can run on either of these platforms.

This cross-platform compatibility is another advantage of using
pathlib instead of the os module (in which you may have to use the raw strings as
paths), which is platform dependent.

 Retrieving the list of files of a specific kind
```
data_folder = Path("data")
data_files = data_folder.glob("*.dat")  # Creates a generator object
print("Data files:", data_files)
for data_file in data_files:
  print(f"Processing file: {data_file}")
# applicable data processing steps here
```
```
data_files = data_folder.glob("*.dat")
for data_file in sorted(data_files):   # sort generator
  print(f"Processing file: {data_file}")
  # applicable data processing steps here
```

 Moving files to a different folder
```
subject_ids = [123, 124, 125]
data_folder = Path("data")
for subject_id in subject_ids:
  subject_folder = Path(f"subjects/subject_{subject_id}")
  subject_folder.mkdir(parents=True, exist_ok=True)       # Creates the subject folder
  for subject_file in data_folder.glob(f"*{subject_id}*"):
    filename = subject_file.name
    target_path = subject_folder / filename               # Constructs the target path
    _ = subject_file.rename(target_path)
    print(f"Moving {filename} to {target_path}")
```

Copying files to a different folder
```
import shutil
shutil.rmtree("subjects")  # Removes a folder and its contents
subject_ids = [123, 124, 125]
data_folder = Path("data")
for subject_id in subject_ids:
  subject_folder = Path(f"subjects/subject_{subject_id}")
  subject_folder.mkdir(parents=True, exist_ok=True)
  for subject_file in data_folder.glob(f"*{subject_id}*"):
    filename = subject_file.name
    target_path = subject_folder / filename
    _ = shutil.copy(subject_file, target_path)
    print(f"Copying {filename} to {target_path}")
```
we use the ``rmtree`` function to remove a folder and its contents, as ``rmtree`` doesn’t care about the directory’s emptiness. By contrast, we could run into a problem if we use ``Path.rmdir`` to remove a directory that is not empty.
```
Path("subjects").rmdir()
# ERROR: OSError: [Errno 66] Directory not empty: 'subjects'
```




Delete files
```
data_folder = Path("data")
for file in data_folder.glob("*.txt"):
  before = file.exists()
  file.unlink()
  after = file.exists()
  print(f"Deleting {file}, existing? {before} -> {after}")
```