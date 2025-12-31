from django.shortcuts import render, get_object_or_404
from .models import Product
from category.models import Category

# Create your views here.
#  Slug 

def store(request, category_slug = None):
    print(category_slug)
    products = None
    product_count = 0

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category=category, is_available=True)
        product_count = products.count()
    else:
        products = Product.objects.all().filter(is_available = True).exclude(images='')
        product_count = products.count()



    context = {
        'products' : products,
        'product_count' : product_count
    }


    return render(request, 'store/store.html', context)
 
def product_detail(request, category_slug, product_slug): #category_slug is coming from url or from user
    try:
        single_product = Product.objects.get(category__slug = category_slug, slug = product_slug) #__slug is syntax of access slug of that model
    except Exception as e:
        raise e

    context = {
        'single_product':single_product,
    }
    return render(request, 'store/product_detail.html', context)



