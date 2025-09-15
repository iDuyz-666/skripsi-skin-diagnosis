from django.db import models

class Symptom(models.Model):
    code = models.CharField(max_length=50, unique=True)  # ex: gatal_malam
    name = models.CharField(max_length=200)              # label untuk UI

    def __str__(self):
        return self.name

class Disease(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Diagnosis(models.Model):
    user_name = models.CharField(max_length=100)
    symptoms = models.ManyToManyField(Symptom)
    result = models.ForeignKey(Disease, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.result.name} ({self.created_at:%Y-%m-%d %H:%M})"
