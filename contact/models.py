from django.db import models

class PageHeader(models.Model):
    background_image = models.ImageField(upload_to='backgrounds/', null=True, blank=True)
    breadcrumb_home_text = models.CharField(max_length=100, default='Home')
    breadcrumb_current_page = models.CharField(max_length=100, default='Contact')
    header_title = models.CharField(max_length=100, default='Contact Us')

    def __str__(self):
        return self.header_title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)  # Ad
    email = models.EmailField()  # Email
    phone = models.CharField(max_length=15, blank=True)  # Telefon nömrəsi (məcburi deyil)
    subject = models.CharField(max_length=200)  # Mövzu
    message = models.TextField()  # Mesaj mətni
    created_at = models.DateTimeField(auto_now_add=True)  # Göndərilmə tarixi
  

    def __str__(self):
        return f"{self.name} - {self.subject}"



class Cntxt(models.Model):
    title = models.CharField(max_length=100)
    wp_link = models.CharField(max_length=150)
    ig_link = models.CharField(max_length=150)
    
    
class GetInTouch(models.Model):
    title = models.CharField(max_length=100)
    location_title = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    email_title = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    call_title = models.CharField(max_length=200)
    call = models.CharField(max_length=200)
    call_number = models.CharField(max_length=200)



class GoogleMap(models.Model):
    title = models.CharField(max_length=255, verbose_name="Xəritə Adı")
    iframe_url = models.TextField(verbose_name="Iframe URL")

    def __str__(self):
        return self.title
