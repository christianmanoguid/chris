from django.contrib import admin
from .models import  Guide, DisasterType, Checklist,EmergencyHotline,SafetyTip

admin.site.register(Guide)
admin.site.register(DisasterType)
admin.site.register(Checklist)
admin.site.register(EmergencyHotline)
admin.site.register(SafetyTip)

