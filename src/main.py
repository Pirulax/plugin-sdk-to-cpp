from pathlib import Path
import os
import platform
import subprocess
from cls import Class

# The program is meant to be run from the root dir (eg.: Where LICENSE is)
# but the working directory should actually be where this file is
# so change it
# Also this must be before `args` import, because it has to read a file relative to the actual cwd
if Path.cwd().name != 'src':
    os.chdir('src/')

import args

def open_file(filepath):
  current_os = platform.system()

  if current_os == 'Windows':
    os.startfile(filepath)
  elif current_os == 'Darwin':  # macOS
    subprocess.run(['open', filepath], check=True)
  else:  # Linux and other Unix-like systems
    subprocess.run(['xdg-open', filepath], check=True)

if __name__ == '__main__':
    for cls_name in (args.CLASSES_TO_PROCESS or [args.args.class_name]):
        print(f"Processing {cls_name}...")
        files = Class.from_file(cls_name).render_to_file()
        if args.OPEN:
            for file in files:
                open_file(file)
