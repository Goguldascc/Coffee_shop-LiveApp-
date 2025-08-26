from django.db import models

# Create your models here.
class feedback(models.Model):
    
    name=models.CharField(max_length=25)
    email=models.EmailField()
    discription=models.TextField()
    picture = models.ImageField(upload_to='feedback_pics/', blank=True, null=True)
   
   