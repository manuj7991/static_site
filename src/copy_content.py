import textwrap
import re
import os
import shutil
from enum import Enum


def copy_content_files(source_dir, dest_dir):
    #call to delete an existing directory tree
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir)

    #create destination root
    os.makedirs(dest_dir, exist_ok=True)

    #list entries, detect files vs directories
    for entry in os.listdir(source_dir):
        new_src_path = os.path.join(source_dir,entry)
        new_dest_path = os.path.join(dest_dir,entry)
        if os.path.isfile(new_src_path):
            shutil.copy(new_src_path, new_dest_path)
            print(f'{new_src_path}')
        else: 
            os.makedirs(new_dest_path, exist_ok=True)
            copy_content_files(new_src_path, new_dest_path)
        
