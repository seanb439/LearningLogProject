from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required
from django.http import Http404

#Decorator = instruction or directive that must be carried out before a function can be run, has to evaluate to TRUE

# Create your views here.
def index(request): #get request gets information from database, post request sends information to database
    return render(request, 'MainApp/index.html')

@login_required
def topics(request):
    topics = Topic.objects.filter(owner=request.user).order_by('date_added') #ascending is the default, topics associated with user
    context = {'all_topics':topics}   #pass the topics object to our template, key of the dictionary is the variable name that you use in the template , value is object you retrieve
    return render(request, 'MainApp/topics.html', context)

@login_required
def topic(request, topic_id):
    t = Topic.objects.get(id=topic_id)

    if t.owner != request.user:
        raise Http404

    entries = Entry.objects.filter(topic=t).order_by('-date_added') #descending
    context = {'topic':t, 'entries':entries}
    return render(request, 'MainApp/topic.html', context)

@login_required
def new_topic(request):
    if request.method != 'POST': #if GET request, creates form object, added to context dictionary, and webpage is rendered
        form = TopicForm()
    else:
        form = TopicForm(data=request.POST) #If POST request

        if form.is_valid(): #all fields are filled out
            new_topic = form.save(commit=False) #create the object but doesn't save it to database yet, need to save to user
            new_topic.owner = request.user
            new_topic.save()

            return redirect('MainApp:topics')
    
    context = {'form':form}

    return render(request, "MainApp/new_topic.html", context)

@login_required
def new_entry(request, topic_id):
    topic = Topic.objects.get(id=topic_id)

    if topic.owner != request.user: #is the person logged in the owner of that topic
        raise Http404

    if request.method != 'POST':
        form = EntryForm()
    else:
        form = EntryForm(data=request.POST)

        if form.is_valid():
            new_entry = form.save(commit=False)
            new_entry.topic = topic #We don't want the user to have to fill out of a field for which topic the entry is for, fulfills requirements of model
            new_entry.save()
            return redirect('MainApp:topic',topic_id=topic_id)
    
    context = {'form':form, 'topic':topic}
    return render(request, 'MainApp/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    entry = Entry.objects.get(id=entry_id) #retrieve specific entry from entry table in the database
    topic = entry.topic

    if topic.owner != request.user:
        raise Http404

    if request.method != "POST":
        form = EntryForm(instance=entry) #pull in an existing value for the text box, entry is one pulled from entry_id
    else:
        form = EntryForm(data=request.POST, instance=entry)
        if form.is_valid():
            form.save() #replace the entry with the new version
            return redirect('MainApp:topic', topic_id=topic.id)
    
    context = {'form':form, 'topic':topic, 'entry':entry}
    return render(request, 'MainApp/edit_entry.html', context)


        
