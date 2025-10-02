# Local LLM API with FastAPI

## Overview
A local implementation of a Language Model API using FastAPI and MobileLLM, featuring 4-bit quantization for efficient memory usage.

## Quick Setup
```bash
# Clone repository
git clone https://github.com/yourusername/Small_LLM_Locally.git
cd Small_LLM_Locally

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn app:app --host 0.0.0.0 --port 8000
```

## Features
- 🚀 Local LLM deployment with MobileLLM
- ⚡ High-performance FastAPI integration
- 💾 4-bit quantization for memory efficiency
- 🎯 CUDA GPU acceleration
- ✨ Interactive Swagger UI documentation

## Project Structure
```
Small_LLM_Locally/
├── app.py              # FastAPI server implementation
├── request.py          # Basic request client
├── refined_request.py  # Enhanced request handler
├── requirements.txt    # Project dependencies
└── README.md          # Documentation
```

## API Usage
```python
import requests

response = requests.post(
    "http://localhost:8000/generate",
    json={
        "prompt": "How does the sun produce energy?",
        "max_length": 512,
        "temperature": 0.7
    }
)
print(response.json()["response"])
```

## Requirements
- Python 3.8+
- CUDA-capable GPU (recommended)
- 8GB+ RAM

## Documentation
Access the API documentation at: http://localhost:8000/docs

## Dependencies
- fastapi>=0.68.0
- uvicorn>=0.15.0
- transformers>=4.30.0
- torch>=2.0.0
- pydantic>=1.8.0
- requests>=2.26.0
- accelerate>=0.20.0
- bitsandbytes>=0.41.0

## Contributing
1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Submit a pull request

## License
MIT License

## Author
Kanhaiya Kumar Singh
- LinkedIn: www.linkedin.com/in/kanhaiya-singh-426052217