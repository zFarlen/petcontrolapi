from django.contrib import admin
from .models import Animal  # importa o model que criamos

# ──────────────────────────────────────────────────────────────────────
# @admin.register(Animal) é um "decorator" — um atalho que faz
# exatamente o mesmo que admin.site.register(Animal, AnimalAdmin).
# ──────────────────────────────────────────────────────────────────────
@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):

    # Colunas visíveis na listagem do Admin
    list_display = ('nome', 'especie', 'porte', 'tutor', 'idade', 'peso', 'data_cadastro')

    # Filtros na barra lateral direita
    list_filter = ('especie', 'porte')

    # Campo de busca no topo da listagem
    search_fields = ('nome', 'tutor', 'raca')

    # Ordena a listagem por nome por padrão
    ordering = ('nome',)