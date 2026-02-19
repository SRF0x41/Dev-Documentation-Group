import request

"""
Example usage with restful apis

import requests

# Ollama API endpoint
url = "http://localhost:11434/api/generate"

# JSON payload — same as in your curl
payload = {
    "model": "llama3.2",
    "prompt": "Explain recursion like I'm 5",
    "stream": False
}

# Make the POST request
response = requests.post(url, json=payload)

# Parse the JSON response
data = response.json()

# Print the generated text
# Depending on the response structure, it may be under 'results' or 'text'
print(data)

"""


class LLMClient:
    def __init__(self, api_end_point, model):
        self.api = api_end_point
        self.model = model
        self.payload_instructions = """
            Only write markdown documentation for the code below.
            
        """

    def generate(self, message_block):
        payload = {
            "model": model,
            "prompt": self.payload_instructions + message_block,
            "stream": False,
        }

        # Make POST request
        response = requests.post(self.api+"/generate",json=payload)
        
        data = response.json()
        
        print(data)
        
    