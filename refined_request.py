import requests
import json
import sys

def create_prompt(question: str) -> str:
    """Create a well-structured prompt to guide the model's response."""
    return f"""Task: Provide a clear and accurate explanation for the following question.
Please give a detailed response using simple language.

Question: {question}

Let's break this down step by step:"""

def query_model(prompt: str, max_length: int = 750, temperature: float = 0.6):
    url = "http://localhost:8000/generate"
    headers = {"Content-Type": "application/json"}
    payload = {
        "prompt": create_prompt(prompt),
        "max_length": max_length,
        "temperature": temperature,
        "top_p": 0.85,
        "num_return_sequences": 1,
        "repetition_penalty": 1.2
    }
    
    print(f"Sending request to {url}")
    print(f"Original prompt: {prompt}")
    print(f"Parameters: {json.dumps(payload, indent=2)}\n")
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=90)
        print(f"Status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\nResponse:")
            print("=" * 80)
            # Clean up the response by removing repeated lines
            cleaned_response = "\n".join(dict.fromkeys(
                result["response"].strip().split("\n")))
            print(cleaned_response)
            print("=" * 80)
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
    
    # Test with different prompts
    test_prompts = [
        "How does the sun produce energy?"
    ]
    
    for prompt in test_prompts:
        query_model(prompt)
        print("\nWaiting 5 seconds before next request...\n")
        import time
        time.sleep(5)