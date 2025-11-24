from django.db import models

class Person(models.Model):
    # Department choices for basic validation
    DEPARTMENT_CHOICES = [
        ('HR', 'Human Resources'),
        ('PC', 'Purchase'),
        ('FN', 'Finance'),
        ('MK', 'Marketing'),
        ('OP', 'Operations'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(
        max_length=2,
        choices=DEPARTMENT_CHOICES,
        default='PC',
    )
    date_joined = models.DateField() 
    person_id = models.AutoField(primary_key=True)

    def __str__(self):
        return self.name
class Address(models.Model):
    address_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    pin = models.CharField(max_length=10)
class Meta:
    verbose_name_plural = "Addresses" 

    def __str__(self):
        return f"{self.address}, {self.city} ({self.person.name})"



 
     

     
     
     