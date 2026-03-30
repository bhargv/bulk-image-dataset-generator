from django.db import models

class Dataset(models.Model):
    name = models.CharField(max_length=200)
    base_prompt = models.TextField()
    num_classes = models.IntegerField()
    images_per_class = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='pending')

    def __str__(self):
        return self.name

class ImageClass(models.Model):
    dataset = models.ForeignKey(Dataset, on_delete=models.CASCADE, related_name='classes')
    name = models.CharField(max_length=200)
    prompt = models.TextField()

    def __str__(self):
        return f"{self.dataset.name} - {self.name}"

class GeneratedImage(models.Model):
    image_class = models.ForeignKey(ImageClass, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='generated/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.image_class.name} - {self.id}"

