from django.urls import path
from . import views  # importa as views do mesmo app

# ──────────────────────────────────────────────────────────────────────
# urlpatterns é a lista que o Django lê para saber qual view
# chamar para cada URL requisitada.
# ──────────────────────────────────────────────────────────────────────
urlpatterns = [

    # Rota 1: /api/animais/
    # Chama a função listar_animais quando a URL for exatamente esta.
    path('animais/', views.listar_animais, name='listar-animais'),

    # Rota 2: /api/animais/porte/<porte>/
    # <str:porte> é um "capturador de parâmetro": o valor na URL
    # (ex: "P", "M", "G") é capturado e passado como argumento
    # para a função animais_por_porte(request, porte).
    path('animais/porte/<str:porte>/', views.animais_por_porte, name='animais-por-porte'),
]