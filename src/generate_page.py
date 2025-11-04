import textwrap
import re
import os
import shutil
import pathlib

from extract_markdown import extract_title
from split_node import (
 markdown_to_html_node   
)


def generate_page(from_path, template_path, dest_path, base_path):
    print(f'Generating page from {from_path} to {dest_path}')
    from_file = open(from_path)
    from_contents = from_file.read()
    from_file.close()
    template_contents = open(template_path).read()
    html_string = markdown_to_html_node(from_contents).to_html()
    title = extract_title(from_contents)
    template_contents = template_contents.replace(
        '{{ Title }}',title
    ).replace(
        '{{ Content }}',html_string
    ).replace(
        'href=\"/', f'src={base_path}'
    ).replace(
        'src=\"/', f'src={base_path}'
    )
    os.makedirs(
        os.path.dirname(dest_path),
        exist_ok = True
    )
    dest_file = open(dest_path, "w")
    dest_file.write(template_contents)
    dest_file.close()


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, base_path):
    for entry in os.listdir(path = dir_path_content):
        if os.path.isfile(
            os.path.join(dir_path_content,entry)
            ) and entry.endswith('.md'):
            # Step 1: Get relative path (remove dir_path_content from the full path)
            full_source_path = os.path.join(dir_path_content, entry)
            relative_path = os.path.relpath(full_source_path, dir_path_content).replace('.md', '.html')

            generate_page(
                pathlib.Path(os.path.join(dir_path_content,entry)),
                template_path, 
                pathlib.Path(os.path.join(dest_dir_path,relative_path)),
                base_path
            )
        elif not(os.path.isfile(
              os.path.join(dir_path_content,entry)
            )):
            full_source_path = os.path.join(dir_path_content, entry)
            relative_path = os.path.relpath(full_source_path, dir_path_content)
            generate_pages_recursive(
                pathlib.Path(os.path.join(dir_path_content,entry)),
                template_path,
                pathlib.Path(os.path.join(dest_dir_path, relative_path)),
                base_path
            )
               
            
    



