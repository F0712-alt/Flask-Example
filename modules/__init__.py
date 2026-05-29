# This file is part of https://github.com/jainamoswal/Flask-Example.
# Usage covered in <IDC lICENSE>
# Jainam Oswal. <jainam.me> 


# Import Libraries 
import os
import importlib

# Get all files.
views = [f for f in os.listdir(os.path.dirname(os.path.abspath(__file__))) if f.endswith(".py") and f != "__init__.py"]

# Import all files from modules folder safely on both Windows and Linux
for view in views:
    # Use os.path.basename to dynamically get the folder name correctly
    folder_name = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
    importlib.import_module(folder_name + "." + view[:-3])
    print('App imported ' + view + ' successfully.')