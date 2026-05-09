from django.db import models


# MAIN MODEL
class ChaiVarity(models.Model):
    CHAI_TYPE_CHOICES = [
        ('ML', 'Masala'),
        ('GR', 'Green'),
        ('BL', 'Black'),
        ('HR', 'Herbal'),
    ]

    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='chai/')
    date_added = models.DateTimeField(auto_now_add=True)
    type = models.CharField(max_length=2, choices=CHAI_TYPE_CHOICES)
    description = models.TextField(default='')

    def __str__(self):
        return self.name


# REVIEW MODEL  ➜ THIS WILL CREATE MIGRATION 0002
class ChaiReview(models.Model):
    chai = models.ForeignKey(ChaiVarity, on_delete=models.CASCADE, related_name='reviews')
    user_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comment = models.TextField()

    def __str__(self):
        return f"{self.user_name} review for {self.chai.name}"


# STORE MODEL
class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    chai_varities = models.ManyToManyField(ChaiVarity)

    def __str__(self):
        return self.name


# CERTIFICATE MODEL
class ChaiCertificate(models.Model):
    chai = models.OneToOneField(ChaiVarity, on_delete=models.CASCADE)
    certificate_number = models.CharField(max_length=50)

    def __str__(self):
        return self.certificate_number

        

                    

        

