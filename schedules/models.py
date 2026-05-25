from django.db import models


class Schedule(models.Model):

    TRANSPORT_CHOICES = [
        ('flight', 'Flight'),
        ('train', 'Train'),
    ]

    STATUS_CHOICES = [
        ('on_time', 'On Time'),
        ('delayed', 'Delayed'),
        ('boarding', 'Boarding'),
        ('departed', 'Departed'),
        ('cancelled', 'Cancelled'),
    ]

    transport_type = models.CharField(max_length=10, choices=TRANSPORT_CHOICES)
    number = models.CharField(max_length=20)
    destination = models.CharField(max_length=100)
    departure_time = models.TimeField()
    platform = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.number} - {self.destination}"