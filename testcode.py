#Making web pages in Django consists of three stages:
#Defining URLs
#Writing Views
#Writing Templates
#Can be done in any order but a preferred method is to define URL, write a view, and then a template
#Each URL maps to a view (views.py)
#The view function retrieves and processes that data needed for that page
#The view function often renders the page using a template, which contains the overall structure of the page

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learning_log.settings")

import django
django.setup()

from MainApp.models import Topic, Entry

topics = Topic.objects.all()

for t in topics: #(select * from Topic)
    print(t.id, t.text, t.date_added)


t = Topic.objects.get(id=1)

print(t.text)
print(t.date_added)

entries = Entry.objects.filter(topic=t)

for entry in entries:
    print(entry)
