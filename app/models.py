from django.db import models
from django.urls import reverse

class DisasterType(models.Model):
    disaster_name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.disaster_name

    def get_absolute_url(self):
        return reverse('disaster_detail', kwargs={'pk': self.pk})


class Guide(models.Model):
    disaster_type = models.ForeignKey('DisasterType', on_delete=models.CASCADE, related_name='guides')
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('disaster_detail', kwargs={'pk': self.disaster_type.pk})


class Checklist(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='checklists')
    item = models.CharField(max_length=255)
    is_required = models.BooleanField(default=True)

    def __str__(self):
        return self.item

class DisasterType(models.Model):
    disaster_name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.disaster_name

    def get_absolute_url(self):
        return reverse('disaster_detail', kwargs={'pk': self.pk})


class Guide(models.Model):
    disaster_type = models.ForeignKey('DisasterType', on_delete=models.CASCADE, related_name='guides')
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('disaster_detail', kwargs={'pk': self.disaster_type.pk})


class Checklist(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='checklists')
    item = models.CharField(max_length=255)
    is_required = models.BooleanField(default=True)

    def __str__(self):
        return self.item


class EmergencyHotline(models.Model):
    disaster_type = models.ForeignKey(DisasterType, on_delete=models.CASCADE, related_name='emergency_hotlines')
    contact_number = models.CharField(max_length=15)
    service_name = models.CharField(max_length=255)
    service_description = models.TextField()

    def __str__(self):
        return f'{self.service_name} - {self.contact_number}'


class SafetyTip(models.Model):
    disaster_type = models.ForeignKey(DisasterType, on_delete=models.CASCADE, related_name='safety_tips')
    tip_title = models.CharField(max_length=255)
    tip_content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tip_title


class EmergencyHotline(models.Model):
    disaster_type = models.ForeignKey(DisasterType, on_delete=models.CASCADE, related_name='emergency_hotlines')
    contact_number = models.CharField(max_length=15)
    service_name = models.CharField(max_length=255)
    service_description = models.TextField()

    def __str__(self):
        return f'{self.service_name} - {self.contact_number}'


class SafetyTip(models.Model):
    disaster_type = models.ForeignKey(DisasterType, on_delete=models.CASCADE, related_name='safety_tips')
    tip_title = models.CharField(max_length=255)
    tip_content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tip_title
