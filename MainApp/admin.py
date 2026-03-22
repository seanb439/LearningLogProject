from django.contrib import admin

# Register your models here.
from .models import Topic
from .models import Entry

#register the tables
admin.site.register(Topic) 
admin.site.register(Entry)