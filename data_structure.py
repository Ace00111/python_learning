""" Types of List
 - Empty list: 
 x= []
 x= list()

 - Manual creation 
 x = ['a', 'b', 'c']

 -  Nested lists
  x = [['a', 'b', 'c'] ['d', 'e', 'f']]

- Create by convert
 "cat" -- list() ['c','a','t']

#Access a list

{0},{1:4}



#Unpacking 
cat = ['c','a','t']
first, *second
_ 
*_ 


# =========================
How to explore and analyze the data
# =========================

Analyze
max - Extreme High
min - Extreme Low
sum - Find Total
len - find the length

# =========================
Completness or Uniqueness
# =========================

all - did everything pass {return true if all is current in the list}
any - did Something Pass

# =========================
search and count
# =========================

.count - How often
.index - where it first shows

# =========================
memebership and identity
# =========================

in - check existence
is - check if they are same

# =========================
comparison
# =========================
==
>
<


#To
# 
#  Modify the list

.append() - To add item
.insert(1,'') - To add item in an specific position
 

# =========================
# To remove
# =========================

.clear - Clear everything
.remove - To remove an item
.pop - To remove by position

# =========================
How to Update
# =========================

x = ['a', 'b', 'c']
x[2]= c  ------------ Overwriting the value

# =========================
How to sort
# =========================

.sort - To sort from smallest to biggest (Ascending)
.sort(reverse = True) - To sort from smallest to biggest (Ascending) 
sorted() - A function To sort from smallest to biggest (Ascending)
.reverse () - To flip the list around

# =========================
How to copy
# =========================

copy_list = Original list - Using the = assignment to copy so to edit any thing we want to do(like refrencing)

.copy() - creates a seperate list in the memory (Shallow Copy)

From Copy Module

copy()
.deepcopy()

# =========================
How to combine
# =========================
- operators

+ -  to combine
* - to Multiply
, - to combine

- Method

.extend 
.zip  - list of tuples


# =========================
How to iterate 
# =========================

Iterator is an objcet that does the iteration(repeated executtion of a statment)
iterable are things we can loop over.

enumerate
letters = ['a', 'b','c']
print (list(enumerate(letters, start= 1)))
for index, value in enumerate(letters):
    print(index, value)

# =========================
Map
# =========================
print(list(map(str.upper, letters)))

# =========================
iterator filter
# =========================
filter
items = ['sql', '123', 'python', '421']
print(list(filter(str.isalpha, letters)))

# =========================
Lambda function
# =========================

add = lambda x, y: x + y
print(add(2,1))

# =========================
Lambda function + Map
# =========================

print(list(map(lambda p: float(p.replace('$', '')), prices)))



# =========================
List Conprehension
# =========================

Loop + transformation + Filtering

from pathlib import Path
import shutil

source = Path("downloads")
dest = Path("organized")

for file in source.iterdir():
    if file.is_file():
        folder = dest / file.suffix[1:]  # e.g. "jpg", "pdf"
        folder.mkdir(parents=True, exist_ok=True)
        shutil.move(str(file), str(folder / file.name))



import os
import shutil
import time
import threading
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# =========================
# CONFIG
# =========================
TARGET_FOLDER = "downloads"  # CHANGE THIS
LOG_FILE = "logs.txt"

FILE_TYPES = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Code": [".py", ".js", ".html", ".css"],
}

# =========================
# LOGGER
# =========================
def log(message):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(message)

# =========================
# ORGANIZER
# =========================
def organize_folder(folder_path):
    folder = Path(folder_path)

    for file in folder.iterdir():
        if file.is_file():
            moved = False

            for category, extensions in FILE_TYPES.items():
                if file.suffix.lower() in extensions:
                    target_dir = folder / category
                    target_dir.mkdir(exist_ok=True)

                    destination = target_dir / file.name

                    # Avoid overwrite
                    if destination.exists():
                        destination = target_dir / f"{file.stem}_copy{file.suffix}"

                    shutil.move(str(file), str(destination))
                    log(f"Moved {file.name} → {category}/")
                    moved = True
                    break

            if not moved:
                other = folder / "Others"
                other.mkdir(exist_ok=True)

                destination = other / file.name
                if destination.exists():
                    destination = other / f"{file.stem}_copy{file.suffix}"

                shutil.move(str(file), str(destination))
                log(f"Moved {file.name} → Others/")

# =========================
# CLEANER
# =========================
def remove_empty_folders(folder_path):
    folder = Path(folder_path)

    for sub in folder.rglob("*"):
        if sub.is_dir():
            try:
                sub.rmdir()
                log(f"Removed empty folder: {sub}")
            except:
                pass

# =========================
# DUPLICATE DETECTOR
# =========================
def remove_duplicates(folder_path):
    seen = {}
    folder = Path(folder_path)

    for file in folder.rglob("*"):
        if file.is_file():
            size = file.stat().st_size

            if size in seen:
                log(f"Duplicate found: {file} → deleting")
                file.unlink()
            else:
                seen[size] = file

# =========================
# WATCHER
# =========================
class WatchHandler(FileSystemEventHandler):
    def __init__(self, folder):
        self.folder = folder

    def on_created(self, event):
        if not event.is_directory:
            log(f"New file detected: {event.src_path}")
            time.sleep(1)  # wait for file to finish copying
            run_all(self.folder)

def start_watching(folder_path):
    event_handler = WatchHandler(folder_path)
    observer = Observer()

    observer.schedule(event_handler, folder_path, recursive=False)
    observer.start()

    log(f"Watching folder: {folder_path}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()

# =========================
# MAIN LOGIC
# =========================
def run_all(folder):
    organize_folder(folder)
    remove_duplicates(folder)
    remove_empty_folders(folder)

# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    Path(TARGET_FOLDER).mkdir(exist_ok=True)

    # Initial cleanup
    run_all(TARGET_FOLDER)

    # Start watcher in separate thread
    watcher_thread = threading.Thread(target=start_watching, args=(TARGET_FOLDER,))
    watcher_thread.start()
    watcher_thread.join() 
"""
