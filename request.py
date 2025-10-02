import requests
import json
import sys

def query_model(prompt: str, max_length: int = 512, temperature: float = 0.7):
    url = "http://localhost:8000/generate"
    headers = {"Content-Type": "application/json"}
    payload = {
        "prompt": prompt,
        "max_length": max_length,
        "temperature": temperature,
        "top_p": 0.9,
        "num_return_sequences": 1
    }
    
    print(f"Sending request to {url}")
    print(f"Prompt: {prompt}")
    print(f"Parameters: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=60)
        print(f"Status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\nResponse:")
            print("-" * 80)
            print(result["response"].strip())
            print("-" * 80)
        else:
            print(f"\nError: {response.status_code}")
            print("Response content:", response.text)
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server. Make sure the FastAPI server is running.")
        print("Run 'uvicorn app:app --host 0.0.0.0 --port 8000' in a separate terminal")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    print("Python version:", sys.version)
    print("Making API request...\n")
    query_model(
        prompt="How does the sun produce energy",
        max_length=512,
        temperature=0.7
    )