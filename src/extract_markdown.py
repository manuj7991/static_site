import textwrap
import re
import os
import shutil


def extract_title(markdown):
    result = ''
    lines = markdown.split('\n')
    for line in lines:
        if line.startswith('# '):
            result = line.replace('# ','')
            return result
    raise Exception('Title not found')



