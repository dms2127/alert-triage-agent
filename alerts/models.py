from django.db import models

# Create your models here.

class Alert(models.Model):
    
    class Status(models.TextChoices):
        PENDING = 'pending' , 'Pending'
        PROCESSING = 'processing' , 'Processing'
        DONE = 'done' , 'Done'
        FAILED = 'failed' , 'Failed'


    class Severity(models.TextChoices):
        LOW = 'low' , 'Low'
        MEDIUM = 'medium' , 'Medium'
        HIGH = 'high' , 'High'
        CRITICAL = 'critical' , 'Critical'


    external_id = models.CharField(max_length=64,unique=True)
    source_ip = models.GenericIPAddressField()
    event_type = models.CharField(max_length=50)
    message = models.TextField()
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.PENDING)
    severity = models.CharField(max_length=10,choices=Severity.choices,null=True,blank=True)
    summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.external_id}  ({self.status})"
