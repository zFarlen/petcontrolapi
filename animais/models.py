from django.db import models

# ──────────────────────────────────────────────────────────────────────
# A classe Animal representa uma tabela no banco de dados.
# Cada atributo da classe vira uma coluna na tabela.
# ──────────────────────────────────────────────────────────────────────
class Animal(models.Model):

    # ── Choices: listas fechadas de opções válidas ──────────────────
    # Formato: ('valor_salvo_no_banco', 'Texto exibido ao usuário')
    # O valor curto ('C', 'G'...) é o que fica no banco — economiza espaço.

    ESPECIE_CHOICES = [
        ('C', 'Cão'),
        ('G', 'Gato'),
        ('P', 'Pássaro'),
        ('X', 'Peixe'),
        ('R', 'Roedor'),
        ('T', 'Réptil'),
    ]

    PORTE_CHOICES = [
        ('P', 'Pequeno'),
        ('M', 'Médio'),
        ('G', 'Grande'),
    ]

    # ── Campos de texto ─────────────────────────────────────────────
    nome        = models.CharField(max_length=100)
    raca        = models.CharField(max_length=100)
    tutor       = models.CharField(max_length=150)
    cor_pelagem = models.CharField(max_length=80, blank=True)

    # ── Campos com choices ──────────────────────────────────────────
    # max_length=1 porque salvamos apenas a letra ('C', 'G', etc.)
    especie = models.CharField(max_length=1, choices=ESPECIE_CHOICES)
    porte   = models.CharField(max_length=1, choices=PORTE_CHOICES)

    # ── Campos numéricos ────────────────────────────────────────────
    idade = models.IntegerField()
    # DecimalField: max_digits = total de dígitos, decimal_places = casas decimais
    peso  = models.DecimalField(max_digits=5, decimal_places=2)

    # ── Campo de data ───────────────────────────────────────────────
    # auto_now_add=True: preenche automaticamente com a data de hoje ao criar
    data_cadastro = models.DateField(auto_now_add=True)

    # ── Campo de texto longo ─────────────────────────────────────────
    # blank=True → campo opcional (não obrigatório no formulário)
    observacoes = models.TextField(blank=True)

    # ── Método __str__ ───────────────────────────────────────────────
    # Define como o objeto aparece no Admin e no shell do Django.
    def __str__(self):
        return f'{self.nome} ({self.get_especie_display()})'
    #              ↑ nome do pet    ↑ get_CAMPO_display() retorna o texto
    #                                 legível do choice, ex: "Cão" em vez de "C"

    class Meta:
        verbose_name        = 'Animal'
        verbose_name_plural = 'Animais'
        ordering            = ['nome']  # lista sempre em ordem alfabética