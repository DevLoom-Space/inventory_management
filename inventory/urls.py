"""Handles the URL routing for the  index , and the templates used in the views."""

"""In	other	words,	if	the	user	requests	the	index	represented	by	the	empty
string,	",	Django	should	use	the	view	called	index	to	handle	that	request."""


from django.urls import path
from .views import index

urlpatterns = [
    path('',index),
]




