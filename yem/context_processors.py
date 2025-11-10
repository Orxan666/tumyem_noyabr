from contact.models import GetInTouch

def get_in_touch(request):
    contact_data = GetInTouch.objects.first()
    return {
        'contact_data': contact_data,
    }
