from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Define request model
class PromptRequest(BaseModel):
    prompt: str
    max_length: int = 512
    temperature: float = 0.7
    top_p: float = 0.9
    num_return_sequences: int = 1

print("Loading FastAPI application...")
app = FastAPI()

print("Loading model and tokenizer...")
model_name = "facebook/MobileLLM-R1-950M"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    device_map="auto",
    torch_dtype=torch.float16,
    load_in_4bit=True
)
print("Model loaded successfully!")

@app.post("/generate")
async def generate(request: PromptRequest):  # Changed to use Pydantic model
    # Add system prompt to improve response quality
    full_prompt = f"""Below is a request for information. Provide a clear, accurate, and detailed response.

Question: {request.prompt}

Answer:"""

    inputs = tokenizer(full_prompt, return_tensors="pt").to("cuda")
    
    outputs = model.generate(
        **inputs,
        max_length=request.max_length,
        temperature=request.temperature,
        top_p=request.top_p,
        num_return_sequences=request.num_return_sequences,
        do_sample=True,
        no_repeat_ngram_size=3,
        early_stopping=True
    )
    
    return {"response": tokenizer.decode(outputs[0], skip_special_tokens=True)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)