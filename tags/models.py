from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType


# Create your models here.

class Tag(models.Model):
    label = models.CharField(max_length=255)

class TaggedItem(models.Model):
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    #para que no sea undefined hay que identificar un objeto
    #por eso se usa ContentType para referenciar cualquier modelo
    #para definir una relacipon generica entre modelos 
    # se necesitan si o si estos capos
    ContentType = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('ContentType', 'object_id')