from django.db import models


class Phone(models.Model):

    COLOR =(
        ('white', 'WHITE'),
        ('black', 'BLACK'),
        ('red', 'RED'),
        ('yellow', 'YELLOW')
    )

    name = models.CharField(max_length=120)
    desc = models.TextField()
    model = models.CharField(max_length=8)
    color = models.CharField(choices=COLOR)
    creat_ad = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-id']
        db_table = 'Phone'
        verbose_name_plural = 'Telefonlar'





# Create your models here.
