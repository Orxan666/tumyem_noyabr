from django.shortcuts import render
from .models import PageHeader, GetInTouch, GoogleMap , Cntxt
from .forms import ContactForm

def contact(request):
    form = ContactForm(request.POST or None)
    cntxt = Cntxt.objects.first()
    page_header = PageHeader.objects.first()
    get_in_touch = GetInTouch.objects.first()
    google_map = GoogleMap.objects.first()# İlk xəritə obyektini götür

    context = {
        "form": form,
        "page_header": page_header,
        "cntxt": cntxt,
        "get_in_touch": get_in_touch,
        "google_map": google_map, 
    }

    if request.method == "POST":
        if form.is_valid():
            form.save()
            context["success"] = "Mesajınız uğurla göndərildi!"
        else:
            context["error"] = "Xətalar var, zəhmət olmasa yenidən cəhd edin."

    return render(request, "contact.html", context)
