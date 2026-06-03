from django.db import models

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    telefone = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nome


class Plano(models.Model):
    nome_plano = models.CharField(max_length=100)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    duracao_meses = models.IntegerField()

    def __str__(self):
        return self.nome_plano
