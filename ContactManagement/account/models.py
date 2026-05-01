from django.db import models


class Contact(models.Model):
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    address = models.TextField()
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.first_name

    class Meta:
        db_table = 'contact'