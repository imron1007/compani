from django.db import models
from django.contrib.auth.models import User



class Branch(models.Model):
    name = models.CharField(max_length=255, verbose_name='Филиалы')
    address = models.CharField(max_length=500, verbose_name='Адрес')

    def __str__(self):
        return self.name

    

class Process(models.Model):
    name = models.CharField(max_length=15, verbose_name='Процесс')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,related_name='processes')
    def __str__(self):
        return self.name

class Deal(models.Model):
    title = models.CharField(max_length=15, verbose_name='Сделка')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма сделки')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата сделки')
    process = models.ForeignKey(Process, on_delete=models.CASCADE, related_name='deals')
    client = models.ForeignKey(User, on_delete=models.CASCADE,related_name='client_deals')

    def __str__(self):
        return self.title

    
