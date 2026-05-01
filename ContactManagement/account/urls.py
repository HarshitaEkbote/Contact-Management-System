from django.urls import path
from . import views

urlpatterns = [
    path('', views.display_contact_view, name='displaycontact'),
    path('addcontact/', views.add_contact_view, name='addcontact'),
    path('updatecontact/<int:id>/', views.update_contact_view, name='updatecontact'),
    path('deletecontact/<int:id>/', views.delete_contact_view, name='deletecontact'),
]
