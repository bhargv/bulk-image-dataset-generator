import requests
from PIL import Image
import io

# Test Hugging Face API
API_URL = "https://api-inference.huggingface.co/models/runwayml/stable-diffusion-v1-5"

# You need to replace this with your actual Hugging Face API key
HF_API_KEY = "hf_YOUR_KEY_HERE"

headers = {"Authorization": f"Bearer {HF_API_KEY}"}

payload = {
    "inputs": "a photo of a cat",
    "parameters": {
        "num_inference_steps": 20,
        "guidance_scale": 7.5
    }
}

print("Testing Hugging Face API...")
response = requests.post(API_URL, headers=headers, json=payload, timeout=60)

if response.status_code == 200:
    image = Image.open(io.BytesIO(response.content))
    image.save("test_output.jpg")
    print("Success! Image saved as test_output.jpg")
    print(f"Image size: {image.size}")
else:
    print(f"Error: {response.status_code}")
    print(f"Response: {response.text}")
