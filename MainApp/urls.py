from django.urls import path


from . import views

app_name = 'MainApp'

urlpatterns = [
    path('',views.index, name='index'), #function is named index, refer to in view field
    path('topics', views.topics, name='topics'), #access by adding /topics to end of url
    path('topics/<int:topic_id>/', views.topic, name='topic'), #How it knows what topic to access when you click one, based on database ID
    path('new_topic/', views.new_topic, name='new_topic'),
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry')
]