from django.contrib import admin
from .models import PageHeader, ContactMessage, Cntxt, GetInTouch, GoogleMap

@admin.register(PageHeader)
class PageHeaderAdmin(admin.ModelAdmin):
    list_display = ('header_title', 'breadcrumb_home_text', 'breadcrumb_current_page', 'background_image')
    search_fields = ('header_title', 'breadcrumb_home_text', 'breadcrumb_current_page')
    list_filter = ('header_title',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)

@admin.register(Cntxt)
class CntxtAdmin(admin.ModelAdmin):
    list_display = ('title', 'wp_link', 'ig_link')
    search_fields = ('title', 'wp_link', 'ig_link')

@admin.register(GetInTouch)
class GetInTouchAdmin(admin.ModelAdmin):
    list_display = ('title', 'location_title', 'location', 'email_title', 'email', 'call_title', 'call')
    search_fields = ('title', 'location', 'email', 'call')

@admin.register(GoogleMap)
class GoogleMapAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)
