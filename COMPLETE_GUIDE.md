# Bulk Image Dataset Generator - Complete Guide

## Overview
Generate custom image datasets using AI:
- **Gemini 2.5 Flash**: Generates detailed prompts from your class descriptions
- **Stable Diffusion via Hugging Face API**: Generates images (no local model download needed)

## Quick Start

### 1. Get API Keys

**Gemini API Key** (Free):
1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key

**Hugging Face API Key** (Free):
1. Go to: https://huggingface.co/settings/tokens
2. Create account if needed
3. Click "New token"
4. Give it a name (e.g., "dataset-generator")
5. Select "Read" access
6. Copy the token (starts with `hf_`)

### 2. Run the Server

The server should already be running at: **http://127.0.0.1:8000/**

If not, run:
```bash
cd "C:\Users\Lenovo\Desktop\test\test ai\bulk_image_dataset_generator"
python manage.py runserver
```

### 3. Generate Dataset

1. Open browser: http://127.0.0.1:8000/
2. Enter your **Gemini API key**
3. Enter your **Hugging Face API key**
4. Enter **Dataset Name** (e.g., "Animal Dataset")
5. Click **"+ Add Class"** to add classes
6. For each class:
   - **Class Name**: e.g., "Cat", "Dog", "Car"
   - **Class Features**: e.g., "a furry orange cat with green eyes, sitting on a couch, indoor lighting"
7. Enter **Images per Class** (e.g., 10)
8. Click **"Generate Dataset"**
9. Wait for generation (may take a few minutes)
10. Download ZIP file with organized images

## Example Usage

### Example 1: Animal Dataset
- **Class 1**:
  - Name: Cat
  - Features: a fluffy orange cat with green eyes, sitting pose, outdoor garden background
- **Class 2**:
  - Name: Dog
  - Features: a golden retriever dog, running in a park, sunny day, happy expression
- **Images per class**: 10

### Example 2: Vehicle Dataset
- **Class 1**:
  - Name: Sports Car
  - Features: red sports car, sleek design, city street, modern style
- **Class 2**:
  - Name: Truck
  - Features: blue pickup truck, rugged design, mountain road, daytime
- **Images per class**: 15

## Output Structure

Downloaded ZIP file contains:
```
DatasetName/
├── Cat/
│   ├── Cat_1.jpg
│   ├── Cat_2.jpg
│   └── ...
├── Dog/
│   ├── Dog_1.jpg
│   ├── Dog_2.jpg
│   └── ...
```

## Features

✅ No local model download (uses Hugging Face API)
✅ Custom class names and features
✅ Gemini generates detailed prompts automatically
✅ Fast generation with Stable Diffusion
✅ Organized ZIP download
✅ 256x256 images (low quality for speed)

## Troubleshooting

### Blank Images
- Make sure your Hugging Face API key is valid
- Check that you have internet connection
- The first request may take longer (model loading on HF servers)

### Slow Generation
- Hugging Face free tier may have rate limits
- Try reducing images per class
- Wait a few minutes between generations

### API Errors
- Verify both API keys are correct
- Check API key permissions
- Ensure you haven't exceeded free tier limits

## Notes

- Generation time: ~2-5 seconds per image
- Image size: 256x256 pixels
- Format: JPEG (quality 60%)
- Free tier limits apply for both APIs
- Internet connection required

## Support

For issues, check:
1. API keys are valid
2. Internet connection is stable
3. Server is running (http://127.0.0.1:8000/)
4. Browser console for errors (F12)
