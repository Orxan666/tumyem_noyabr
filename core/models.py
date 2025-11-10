from django.db import models
from django.urls import reverse

class Slider(models.Model):
    image = models.ImageField(upload_to='hero_sections/')
    subtitle = models.CharField(max_length=200) 
    title = models.CharField(max_length=200) 
    button = models.CharField(max_length=200) 
    
    def __str__(self):
        return self.title 
    
class AboutIndex(models.Model):
    

    left_image = models.ImageField(upload_to='about/')
    completed_projects_count = models.PositiveIntegerField()
    project_text = models.CharField(max_length=255)
    intro_tagline = models.CharField(max_length=255)
    intro_title = models.CharField(max_length=255)
    content_title = models.CharField(max_length=255)
    content_text = models.TextField()
    features = models.JSONField(help_text="List of features")

    def __str__(self):
        return self.content_title

    

class Feature(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='features/')
    button_text = models.CharField(max_length=10, blank=True, null=True )

    def __str__(self):
        return self.title
    
    

class VideoIndex(models.Model):
    title = models.CharField(max_length=200)
    video_file = models.FileField(upload_to='videos/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    background_image = models.ImageField(upload_to='backgrounds/', blank=True, null=True)

    def __str__(self):
        return self.title
    
from django.db import models

class Testimonial(models.Model):
    customer_name = models.CharField(max_length=255)
    sec_tagline = models.CharField(max_length=255 ,blank=True ,null=True)
    sec_title = models.CharField(max_length=255 ,blank=True ,null=True)
    testimonial_text = models.TextField()
    testimonial_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
    
    
from django.db import models

class CTA(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    background_image = models.ImageField(upload_to='cta_backgrounds/')
    button_text = models.CharField(max_length=100, default='Discover More')

    def __str__(self):
        return self.title


from django.db import models

class ProvidingQuality(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200)
    background_image = models.ImageField(upload_to='providing-quality-bg/')
    main_image = models.ImageField(upload_to='providing-quality-main/')

    # List items for the "Providing Quality" section
    item_1_title = models.CharField(max_length=200)
    item_1_description = models.TextField()

    item_2_title = models.CharField(max_length=200)
    item_2_description = models.TextField()

    def __str__(self):
        return self.title


# ______________________________________________________________________________

class AboutPage(models.Model):
    title = models.CharField(max_length=100)  # Başlıq
    content = models.TextField()  # Məzmun
    background_image = models.ImageField(upload_to='about_backgrounds/')  

    def __str__(self):
        return self.title




class AboutThree(models.Model):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    product_name_1 = models.CharField(max_length=255)
    product_desc_1 = models.TextField()
    product_name_2 = models.CharField(max_length=255)
    product_desc_2 = models.TextField()
    main_image = models.ImageField(upload_to='about_images/')

    def __str__(self):
        return self.title

