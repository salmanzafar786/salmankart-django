# Contex processor is a python function 
# Isko use krne k lye setting ko b btana parhta hy 
from .models import Category


def menu_links(request):
    links = Category.objects.all() # it will store the links
    return dict(links = links) # It will bring all the links