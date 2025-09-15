from django.contrib import admin
from .models import Symptom, Disease, Diagnosis

@admin.register(Symptom)
class SymptomAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')

admin.site.register(Disease)
admin.site.register(Diagnosis)
