from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class ChaiVariety(models.Model):
    CHAI_TYPES_CHOICES = [
        ('BT', 'Black Tea'),
        ('GT', 'Green Tea'),
        ('HT', 'Herbal Tea'),
        ('PBT', 'Plant-Based Tea'),
        ('WT', 'White Tea'),
        ('MCT', 'Masala Chai'),]
    
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='chais/')
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=3, choices=CHAI_TYPES_CHOICES)
    description = models.TextField(default='A delicious chai variety.')
    price = models.DecimalField(max_digits=5, decimal_places=2,default=10)

    def __str__(self):
        return self.name

#one to many
class ChaiReview(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]  # Ratings from 1 to 5
    chai = models.ForeignKey(ChaiVariety, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(choices=RATING_CHOICES )
    comment = models.TextField()
    date_added = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.chai.name} - {self.rating} stars"
    
#many to many

class store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    chai_varieties = models.ManyToManyField(ChaiVariety,related_name='stores')

    def __str__(self):
        return self.name

#one to one

class chaicertificate(models.Model):
    chai = models.OneToOneField(ChaiVariety,on_delete=models.CASCADE,related_name='certificate')
    certificate_number = models.CharField(max_length=100)
    issued_date = models.DateTimeField(default=timezone.now)
    valid_until = models.DateTimeField

    def __str__(self):
        return f"certificate for {self.name.chai}" 