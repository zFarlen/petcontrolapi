from django.http import JsonResponse  # ← resposta JSON nativa do Django
from .models import Animal            # ← nosso model

# ──────────────────────────────────────────────────────────────────────
# ROTA 1 — GET /api/animais/
# Retorna TODOS os animais cadastrados no banco.
# ──────────────────────────────────────────────────────────────────────
def listar_animais(request):

    # ORM: .all() busca todos os registros da tabela Animal
    # É equivalente ao SQL: SELECT * FROM animais_animal;
    animais = Animal.objects.all()

    # Transformamos o QuerySet em uma lista de dicionários (serializável para JSON)
    dados = []
    for animal in animais:
        dados.append({
            'id':           animal.id,
            'nome':         animal.nome,
            'raca':         animal.raca,
            'tutor':        animal.tutor,
            # get_CAMPO_display() → retorna "Cão" em vez de "C"
            'especie':      animal.get_especie_display(),
            'porte':        animal.get_porte_display(),
            'idade':        animal.idade,
            'peso':         str(animal.peso),  # Decimal precisa virar string
            'cor_pelagem':  animal.cor_pelagem,
            'data_cadastro': str(animal.data_cadastro),
            'observacoes':  animal.observacoes,
        })

    # JsonResponse converte a lista em JSON e seta o Content-Type automaticamente.
    # safe=False é necessário quando passamos uma lista (não um dict) como raiz.
    return JsonResponse(dados, safe=False)


# ──────────────────────────────────────────────────────────────────────
# ROTA 2 — GET /api/animais/porte/<porte>/
# Retorna apenas os animais com o porte especificado na URL.
# Exemplo: /api/animais/porte/P/  → só animais de porte Pequeno
# ──────────────────────────────────────────────────────────────────────
def animais_por_porte(request, porte):

    # ORM: .filter() aplica um WHERE no SQL
    # É equivalente a: SELECT * FROM animais_animal WHERE porte = '<porte>';
    # O parâmetro "porte" vem diretamente da URL (capturado pelo urls.py)
    animais = Animal.objects.filter(porte=porte)

    dados = []
    for animal in animais:
        dados.append({
            'id':           animal.id,
            'nome':         animal.nome,
            'raca':         animal.raca,
            'tutor':        animal.tutor,
            'especie':      animal.get_especie_display(),
            'porte':        animal.get_porte_display(),
            'idade':        animal.idade,
            'peso':         str(animal.peso),
            'cor_pelagem':  animal.cor_pelagem,
            'data_cadastro': str(animal.data_cadastro),
            'observacoes':  animal.observacoes,
        })

    return JsonResponse(dados, safe=False)