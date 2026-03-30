# Quick Start Guide

## Setup (Windows)

1. Open Command Prompt in project folder
2. Run setup:
```bash
setup.bat
```

3. Create .env file:
```bash
copy .env.example .env
```

4. Edit .env and add your Gemini API key:
```
GEMINI_API_KEY=your_key_here
```

5. Activate virtual environment:
```bash
venv\Scripts\activate
```

6. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

7. Start server:
```bash
python manage.py runserver
```

8. Open: http://127.0.0.1:8000/

## How It Works

1. **Input**: You provide base prompt (e.g., "animals"), number of classes (e.g., 5), images per class (e.g., 10)

2. **Gemini 2.5 Flash**: Generates class names based on your prompt
   - Example: "animals" → ["cat", "dog", "elephant", "lion", "tiger"]

3. **Gemini 2.5 Flash**: Creates detailed prompts for each class
   - Example: "cat" → "a photo of a cat, furry animal, sitting pose"

4. **LCM/SD Model**: Generates low-quality images fast
   - 256x256 pixels
   - 4 inference steps (ultra fast)
   - JPEG quality 60%

5. **Download**: ZIP file with structure:
```
dataset_name/
  ├── class1/
  │   ├── class1_1.jpg
  │   ├── class1_2.jpg
  │   └── ...
  ├── class2/
  │   └── ...
```

## Get Gemini API Key

1. Go to: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy and paste into .env file

## Tips

- Start small: 3 classes, 5 images each
- Low quality = faster generation
- GPU recommended but CPU works
- Generation takes 1-3 minutes for small datasets
