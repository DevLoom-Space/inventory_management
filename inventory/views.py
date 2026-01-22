 
"""Here we define our views, remember that the views.py file contains the logic for what data is displayed on each page."""


from django.http import HttpResponse  


def index(request):
    return HttpResponse("Welcome to the Inventory Management System")
