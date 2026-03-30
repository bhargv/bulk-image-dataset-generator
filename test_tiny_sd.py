"""
Quick test to verify Tiny SD model loads correctly
"""
import os
import sys

# Add project to path
sys.path.insert(0, r'C:\Users\Lenovo\Desktop\test\test ai\bulk_image_dataset_generator')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dataset_generator.settings')

import django
django.setup()

from generator.image_generator import ImageGenerator

print("=" * 60)
print("Testing Tiny SD Model Loading")
print("=" * 60)

generator = ImageGenerator()

print("\n[1/2] Initializing Tiny SD model...")
generator.initialize_model()

if generator.pipe is not None:
    print("✓ Tiny SD model loaded successfully!")

    print("\n[2/2] Testing image generation...")
    test_prompt = "a photo of a cute cat"
    image = generator.generate_image(test_prompt)

    if image.size == (256, 256):
        image.save("test_tiny_sd_output.jpg")
        print("✓ Image generated successfully!")
        print(f"✓ Test image saved as: test_tiny_sd_output.jpg")
        print("\n" + "=" * 60)
        print("SUCCESS! Tiny SD is working correctly!")
        print("=" * 60)
    else:
        print("✗ Image generation failed - wrong size")
else:
    print("✗ Failed to load Tiny SD model")
    print("\nPlease check the error messages above.")
