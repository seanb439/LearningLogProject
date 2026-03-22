from django.db import models
from django.contrib.auth.models import User

# Create your models here.

#Blueprint of table
class Topic(models.Model):
    text = models.CharField(max_length=200) #Fields already available to us
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE) #An owner is associated with a user in the user table (see on admin side)

    def __str__(self): #Method that return the data for each object
        return self.text
    
class Entry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE) #association to topic table (one to many relationship)
    text = models.TextField() #Paragraphs and paragraphs if they want
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'
    
    def __str__(self): 
        return f"{self.text[:50]}..." #Name of the entry a preview of what's written
    
