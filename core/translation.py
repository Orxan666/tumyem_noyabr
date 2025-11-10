# core/translation.py
from modeltranslation.translator import translator ,register, TranslationOptions
from .models import *





@register(Slider)
class SliderTranslationOptions(TranslationOptions):
    fields = ('title', 'button', 'subtitle') 



@register(AboutIndex)
class AboutIndexTranslationOptions(TranslationOptions):
    fields = ('content_title', 'project_text', 'intro_tagline', 'intro_title', 'content_text', 'features')



@register(Feature)
class FeatureTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle', 'button_text') 
    
@register(VideoIndex)
class VideoIndexTranslationOptions(TranslationOptions):
    fields = ('title', 'description') 

@register(Testimonial)
class TestimonialTranslationOptions(TranslationOptions):
    fields = ('testimonial_text', 'sec_title','sec_tagline','customer_name') 
    
@register(CTA)
class CTATranslationOptions(TranslationOptions):
    fields = ('button_text', 'subtitle','title') 
    
@register(ProvidingQuality)
class ProvidingQualityTranslationOptions(TranslationOptions):
    fields = ('item_2_description', 'item_2_title','item_1_description','item_1_title','subtitle','title') 
    
@register(AboutPage)
class AboutPageTranslationOptions(TranslationOptions):
    fields = ('content', 'title') 
    
@register(AboutThree)
class ProvidingQualityTranslationOptions(TranslationOptions):
    fields = ('title', 'subtitle','description','product_name_1','product_desc_1','product_name_2','product_desc_2') 