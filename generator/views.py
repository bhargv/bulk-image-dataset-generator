from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.files.base import ContentFile
from .models import Dataset, ImageClass, GeneratedImage
from .image_generator import ImageGenerator
import io
import zipfile
from django.http import HttpResponse
import os

def index(request):
    if request.method == 'POST':
        api_key = request.POST.get('api_key')
        dataset_name = request.POST.get('dataset_name')
        images_per_class = int(request.POST.get('images_per_class'))

        # Extract class data from form
        classes_data = []
        for key in request.POST.keys():
            if key.startswith('class_name_'):
                class_id = key.split('_')[-1]
                class_name = request.POST.get(f'class_name_{class_id}')
                class_features = request.POST.get(f'class_features_{class_id}')
                if class_name and class_features:
                    classes_data.append({
                        'name': class_name,
                        'features': class_features
                    })

        num_classes = len(classes_data)

        dataset = Dataset.objects.create(
            name=dataset_name,
            base_prompt='Custom classes',
            num_classes=num_classes,
            images_per_class=images_per_class,
            status='generating'
        )

        generator = ImageGenerator()
        generator.api_key = api_key
        import google.generativeai as genai
        genai.configure(api_key=api_key)

        for class_data in classes_data:
            class_name = class_data['name']
            class_features = class_data['features']

            # Use Gemini to create detailed image prompt
            image_prompt = generator.generate_image_prompt_from_features(class_name, class_features)

            image_class = ImageClass.objects.create(
                dataset=dataset,
                name=class_name,
                prompt=image_prompt
            )

            for i in range(images_per_class):
                try:
                    img = generator.generate_image(image_prompt)

                    img_io = io.BytesIO()
                    img.save(img_io, format='JPEG', quality=60)
                    img_io.seek(0)

                    GeneratedImage.objects.create(
                        image_class=image_class,
                        image=ContentFile(img_io.read(), name=f'{class_name}_{i+1}.jpg')
                    )
                except Exception as e:
                    print(f"Error generating image: {e}")

        dataset.status = 'completed'
        dataset.save()

        messages.success(request, f'Dataset "{dataset_name}" generated successfully! {num_classes} classes with {images_per_class} images each.')
        return redirect('download_dataset', dataset_id=dataset.id)

    return render(request, 'generator/index.html')

def download_dataset(request, dataset_id):
    dataset = Dataset.objects.get(id=dataset_id)

    zip_buffer = io.BytesIO()

    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for image_class in dataset.classes.all():
            for img in image_class.images.all():
                img_path = img.image.path
                arcname = f"{dataset.name}/{image_class.name}/{os.path.basename(img_path)}"
                zip_file.write(img_path, arcname)

    zip_buffer.seek(0)

    response = HttpResponse(zip_buffer.read(), content_type='application/zip')
    response['Content-Disposition'] = f'attachment; filename="{dataset.name}.zip"'

    return response

