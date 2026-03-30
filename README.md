# Bulk Image Dataset Generator

A Django web application for generating image datasets using AI models (Gemini 2.5 Flash + LCM/Stable Diffusion).

## Features

- Generate custom image datasets with multiple classes
- Uses Gemini 2.5 Flash to generate class names and prompts
- Fast image generation using LCM (Latent Consistency Model) or Stable Diffusion 1.5
- Low-quality images for quick dataset creation
- Automatic ZIP download of generated datasets
- Organized folder structure (dataset/class/images)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file:
```bash
cp .env.example .env
```

3. Add your Gemini API key to `.env`:
```
GEMINI_API_KEY=your_actual_api_key_here
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create superuser (optional):
```bash
python manage.py createsuperuser
```

6. Run the server:
```bash
python manage.py runserver
```

7. Open browser: http://127.0.0.1:8000/

## Usage

1. Enter dataset name
2. Provide base prompt (e.g., "animals", "vehicles", "fruits")
3. Specify number of classes (e.g., 5)
4. Specify images per class (e.g., 10)
5. Click "Generate Dataset"
6. Download the ZIP file with all images

## Models Used

- **Gemini 2.5 Flash**: Generates class names and image prompts
- **LCM Dreamshaper v7**: Fast image generation (4 steps)
- **Stable Diffusion 1.5**: Fallback model

## Notes

- Images are 256x256 pixels, low quality for fast generation
- Generation time depends on number of classes and images
- Requires GPU for faster generation (CPU supported but slower)
