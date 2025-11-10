from django.shortcuts import render
from .models import *


    


def about(request):
    about_data = AboutPage.objects.first()  
    cta = CTA.objects.first()
    video = VideoIndex.objects.first()
    about_section = AboutThree.objects.first()
    
    
    context = {
        'about_section': about_section,
        'cta': cta,
        'about': about_data,
        'video': video,
        
    }
    return render(request, 'about.html',context)



def home(request):
    slider = Slider.objects.all()  
    features = Feature.objects.all()
    video = VideoIndex.objects.first()
    aboutindex=AboutIndex.objects.first()
    providing_quality = ProvidingQuality.objects.first()
    cta = CTA.objects.first()
    testimonials = Testimonial.objects.all()
    context = {
        'aboutindex':aboutindex,
        'testimonials': testimonials,
        'features': features,
        'video': video,
        'providing_quality': providing_quality,
        'cta': cta,
        'slider': slider,
    }
    return render(request, "index.html", context)