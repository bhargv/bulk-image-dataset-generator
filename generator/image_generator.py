import os
import google.generativeai as genai
from django.conf import settings
from PIL import Image
import io

class ImageGenerator:
    def __init__(self):
        self.api_key = os.getenv('GEMINI_API_KEY')
        if self.api_key:
            genai.configure(api_key=self.api_key)
        self.pipe = None

    def initialize_model(self):
        """Initialize Tiny SD model for ultra-fast generation"""
        if self.pipe is None:
            try:
                print("Loading Tiny SD model from local directory...")
                from diffusers import StableDiffusionPipeline
                import torch

                # Load the downloaded Tiny SD model
                model_path = os.path.join(settings.BASE_DIR, "tiny-sd")

                self.pipe = StableDiffusionPipeline.from_pretrained(
                    model_path,
                    torch_dtype=torch.float32,
                    safety_checker=None,
                    requires_safety_checker=False
                )

                # Use CPU with optimizations
                self.pipe = self.pipe.to("cpu")

                # Enable memory efficient attention
                self.pipe.enable_attention_slicing()

                print("Tiny SD model loaded successfully with optimizations!")

            except Exception as e:
                print(f"Error loading Tiny SD model: {e}")
                self.pipe = None

    def generate_image_prompt_from_features(self, class_name, class_features):
        """Use Gemini 2.5 Flash to generate detailed and varied image prompts"""
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = f"""Create a detailed and unique image generation prompt for '{class_name}' with these features: {class_features}.

Make the prompt:
- Highly descriptive and visual
- Include different angles, lighting, backgrounds, or poses to create variety
- Add artistic style details (realistic, photographic, etc.)
- Keep it under 100 words
- Return ONLY the prompt text, no explanations

Generate a varied prompt that will create diverse images."""

            response = model.generate_content(prompt)
            enhanced_prompt = response.text.strip()
            print(f"Enhanced prompt: {enhanced_prompt[:80]}...")
            return enhanced_prompt

        except Exception as e:
            print(f"Error generating prompt from features: {e}")
            return f"a photo of {class_name}, {class_features}"

    def generate_image(self, prompt):
        """Generate image using Tiny SD model - OPTIMIZED FOR SPEED"""
        if self.pipe is None:
            self.initialize_model()

        if self.pipe is None:
            print("No model available, creating placeholder")
            img = Image.new('RGB', (256, 256), color=(150, 150, 150))
            return img

        try:
            print(f"Generating image with Tiny SD for: {prompt[:50]}...")

            # SPEED OPTIMIZATIONS:
            # - Reduced steps from 10 to 4 (much faster)
            # - Lower guidance scale for faster generation
            # - Smaller resolution
            image = self.pipe(
                prompt,
                num_inference_steps=4,  # Reduced from 10 to 4 for speed
                guidance_scale=5.0,      # Reduced from 7.5 for speed
                height=256,
                width=256
            ).images[0]

            print("Image generated successfully with Tiny SD!")
            return image

        except Exception as e:
            print(f"Error generating image: {e}")
            img = Image.new('RGB', (256, 256), color=(150, 150, 150))
            return img
