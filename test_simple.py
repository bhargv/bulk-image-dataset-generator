"""
Simple test for Tiny SD image generation
"""
import os
import sys

sys.path.insert(0, r'C:\Users\Lenovo\Desktop\test\test ai\bulk_image_dataset_generator')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dataset_generator.settings')

import django
django.setup()

from generator.image_generator import ImageGenerator

print("=" * 60)
print("Testing Tiny SD Image Generation")
print("=" * 60)

generator = ImageGenerator()

print("\n[1/2] Loading Tiny SD model...")
generator.initialize_model()

if generator.pipe is not None:
    print("SUCCESS: Tiny SD model loaded!")

    print("\n[2/2] Generating test image...")
    test_prompt = "a photo of a cute orange cat sitting on a couch"
    image = generator.generate_image(test_prompt)

    if image.size == (256, 256):
        image.save("test_output.jpg")
        print("SUCCESS: Image generated!")
        print("Saved as: test_output.jpg")
        print("\n" + "=" * 60)
        print("ALL TESTS PASSED - Tiny SD is working!")
        print("=" * 60)
    else:
        print("ERROR: Image generation failed")
else:
    print("ERROR: Failed to load Tiny SD model")
