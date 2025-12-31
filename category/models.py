from django.db import models
from django.urls import reverse

# Create your models here.
class Category(models.Model):

    category_name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=100, unique=True) #Slug mean group of categories, it should auto generated, like it i enter shirts it understand it need shirts it should give group of shirts
    description = models.CharField(max_length=25)
    cat_imag = models.ImageField(upload_to="photos/category", blank=True) #Storage  path , optional

    # to handle extra s
    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'


    def get_url(self): # we use self because we make fun inside model
        return reverse("product_by_category", args = [self.slug])

    def  __str__(self):
        return self.category_name

