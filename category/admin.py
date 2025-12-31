from django.contrib import admin
from .models import Category

# Register your models here.


class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields  =  {'slug':('category_name',)} #category is a tuple
    list_display = ('category_name', 'slug')

admin.site.register(Category, CategoryAdmin)
 
