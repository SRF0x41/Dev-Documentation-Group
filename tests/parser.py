# doc_generator/parser.py
import ast
import os
from typing import List, Dict, Union

class CodeParser:
    """
    Parses a text only readable file 
    """

    def __init__(self, project_path: str):
        self.project_path = project_path

    def parse(self):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    