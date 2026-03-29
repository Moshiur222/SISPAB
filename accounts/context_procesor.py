from .models import *
from django.conf import settings
from django.urls import reverse

def company_info(request):
    return {
        'all_company_info': CompanyInfo.objects.all(),
        'co_sponsers': Co_sponsers.objects.all(),
        'government_services': GovernmentServices.objects.all(),
        'emergency_contacts': EmergencyContacts.objects.all(),
        'RECAPTCHA_SITE_KEY': settings.RECAPTCHA_SITE_KEY,
    }


def global_seo(request):

    seo = Seo.objects.first()

    return {
        "seo": seo
    }