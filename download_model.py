"""
Script to download LCM (Latent Consistency Model) for ultra-fast image generation
This will download the model to your local cache so it can be used offline
"""

print("=" * 60)
print("Downloading LCM Model (SimianLuo/LCM_Dreamshaper_v7)")
print("This is a one-time download (~2-3 GB)")
print("=" * 60)

try:
    from diffusers import DiffusionPipeline
    import torch

    print("\n[1/3] Loading model from Hugging Face...")
    pipe = DiffusionPipeline.from_pretrained(
        "SimianLuo/LCM_Dreamshaper_v7",
        torch_dtype=torch.float32,
        safety_checker=None
    )

    print("[2/3] Moving model to CPU...")
    pipe = pipe.to("cpu")

    print("[3/3] Testing model with a sample image...")
    test_image = pipe(
        "a photo of a cat",
        num_inference_steps=4,
        guidance_scale=1.0,
        height=256,
        width=256
    ).images[0]

    test_image.save("test_lcm_output.jpg")

    print("\n" + "=" * 60)
    print("✅ SUCCESS! Model downloaded and tested successfully!")
    print("=" * 60)
    print(f"Test image saved as: test_lcm_output.jpg")
    print(f"Model cached at: ~/.cache/huggingface/hub/")
    print("\nYou can now use the web interface to generate datasets!")
    print("Open: http://127.0.0.1:8000/")

except Exception as e:
    print("\n" + "=" * 60)
    print("❌ ERROR during model download:")
    print("=" * 60)
    print(str(e))
    print("\nTroubleshooting:")
    print("1. Check your internet connection")
    print("2. Make sure you have enough disk space (~3 GB)")
    print("3. Try running: pip install diffusers torch transformers --upgrade")
