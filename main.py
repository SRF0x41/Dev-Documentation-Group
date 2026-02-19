from pathlib import Path
import json
from doc_parser.parser import Parser
from doc_parser.llm_client import LLMClient


def load_config(config_path="config.json"):
    """Load JSON configuration file."""
    with open(config_path, 'r') as f:
        return json.load(f)
    

def parse_file(file_path):
    

def main():
    # Load config file
    config = load_config()
    project_root_path = config.get("root_project_path")
    target_README_path = config.get("target_README_path")  # Currently unused
    
    if not project_root_path:
        print("Error: 'root_project_path' not set in config.")
        return

    root = Path(project_root_path)
    
    if not root.exists() or not root.is_dir():
        print(f"Error: Path {project_root_path} does not exist or is not a directory.")
        return

    # Iterate over all files, ignoring .git folder
    for path in root.rglob('*'):
        if path.is_file() and ".git" not in path.parts:
            print(path)
            
    
    
    # llm testing
    llm_client = LLMClient(config.get("llm_api_endpoint"))
    
    
    
            
    

if __name__ == "__main__":
    main()
