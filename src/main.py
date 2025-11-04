import os
import shutil
import sys

from copy_content import copy_content_files
from generate_page import generate_page,generate_pages_recursive

dir_path_static = "./static"
dir_path_public = "./docs"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    basepath = '/'
    if len(sys.argv[0]) > 1:
        basepath = sys.argv[0]
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_content_files(dir_path_static, dir_path_public)

    print("Generating page...")
    generate_pages_recursive(
        dir_path_content,   # "./content"
        template_path,      # "./template.html"
        dir_path_public,
        basepath
    )


main()
