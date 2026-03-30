# ✅ PERFECT SETUP: Gemini 2.5 Flash + Tiny SD

## 🎉 Hybrid Generation System Ready!

**Server Running:** http://127.0.0.1:8000/

**Prompt Enhancement:** Gemini 2.5 Flash (creates varied, detailed prompts)
**Image Generation:** Tiny SD (local, ultra-fast generation)

---

## 🚀 How It Works

### Step 1: Gemini 2.5 Flash Enhances Prompts
- Takes your class name and features
- Creates detailed, varied prompts for each image
- Adds different angles, lighting, backgrounds, poses
- Ensures diversity in your dataset

### Step 2: Tiny SD Generates Images
- Uses the enhanced prompts
- Generates images locally (no API calls)
- Ultra-fast generation (~5-10 seconds per image)
- 256x256 resolution

---

## 📋 Quick Start

### 1. Open Browser
Go to: **http://127.0.0.1:8000/**

### 2. Get Gemini API Key
- Visit: https://aistudio.google.com/app/apikey
- Click "Create API Key"
- Copy the key

### 3. Create Dataset

**Fill in the form:**
- **Gemini API Key**: Your API key (for prompt enhancement only)
- **Dataset Name**: e.g., "Animal Dataset"
- Click **"+ Add Class"**

**For each class:**
- **Class Name**: e.g., "Cat"
- **Class Features**: e.g., "a fluffy orange cat with green eyes, sitting pose, indoor lighting"

**Images per class**: e.g., 10

Click **"Generate Dataset"**

---

## 🎯 Example: How Prompts Get Enhanced

**Your Input:**
- Class: Cat
- Features: "orange cat, sitting, indoor"

**Gemini 2.5 Flash Creates Varied Prompts:**
1. "A fluffy orange tabby cat sitting on a cozy couch, warm indoor lighting, front view, photorealistic"
2. "An orange cat sitting by a window, natural daylight, side profile, detailed fur texture"
3. "A ginger cat sitting on wooden floor, soft ambient light, three-quarter view, realistic style"
4. ... (each image gets a unique enhanced prompt)

**Tiny SD Generates:**
- 10 unique cat images with different poses, angles, and lighting
- All based on your original description
- Maximum variety in your dataset

---

## ✅ Benefits of This Approach

✅ **Variety**: Gemini creates different prompts for each image
✅ **Speed**: Tiny SD generates locally (no API delays)
✅ **Quality**: Enhanced prompts = better images
✅ **Cost-Effective**: Only Gemini API calls (image generation is free/local)
✅ **Offline Generation**: Once prompts are created, images generate offline

---

## 📦 Output Structure

```
DatasetName.zip
├── Cat/
│   ├── Cat_1.jpg  (front view, couch)
│   ├── Cat_2.jpg  (side view, window)
│   ├── Cat_3.jpg  (three-quarter view, floor)
│   └── ...
├── Dog/
│   ├── Dog_1.jpg
│   └── ...
```

Each image is unique with different variations!

---

## ⚡ Performance

**Prompt Enhancement (Gemini):**
- ~1-2 seconds per prompt
- Creates varied, detailed descriptions

**Image Generation (Tiny SD):**
- ~5-10 seconds per image (CPU)
- ~2-3 seconds per image (GPU if available)
- Runs 100% locally

**Total Time Example:**
- 5 classes × 10 images = 50 images
- ~10-15 minutes total

---

## 💡 Example Usage

### Animal Dataset
- **Class 1**: Cat
  - Features: "fluffy orange cat, green eyes, indoor setting"
  - Gemini creates 10 varied prompts (different poses, angles, lighting)
  - Tiny SD generates 10 unique cat images

- **Class 2**: Dog
  - Features: "golden retriever, happy expression, outdoor"
  - Gemini creates 10 varied prompts
  - Tiny SD generates 10 unique dog images

### Vehicle Dataset
- **Class 1**: Sports Car
  - Features: "red sports car, sleek design, city street"
  - 15 varied images with different angles and lighting

- **Class 2**: Truck
  - Features: "blue pickup truck, rugged, mountain road"
  - 15 varied images with different perspectives

---

## 🛠️ Technical Details

**Models:**
- Gemini 2.5 Flash (gemini-2.0-flash-exp) - Prompt enhancement
- Tiny SD (segmind/tiny-sd) - Image generation

**Image Specs:**
- Resolution: 256x256 pixels
- Format: JPEG (quality 60%)
- Inference steps: 10
- Guidance scale: 7.5

---

## 🎯 Why This Combination is Best

1. **Gemini 2.5 Flash** is excellent at:
   - Understanding context
   - Creating varied descriptions
   - Adding artistic details
   - Ensuring diversity

2. **Tiny SD** is excellent at:
   - Fast local generation
   - No API costs for images
   - Consistent quality
   - Offline capability

---

## 📝 Notes

- Only Gemini API key needed
- Tiny SD model already downloaded (1GB)
- Internet needed only for Gemini prompt enhancement
- Image generation works offline
- First image may take longer (model loading)

---

## 🎉 Ready to Generate Diverse Datasets!

Open **http://127.0.0.1:8000/** and start creating varied, high-quality datasets!

**The perfect combination: Smart prompts + Fast generation = Amazing datasets!** 🚀
