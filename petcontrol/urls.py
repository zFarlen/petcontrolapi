from django.contrib import admin
from django.urls import path, include  # ← include conecta os urls.py dos apps

urlpatterns = [
    # Rota do painel Admin (já vem por padrão)
    path('admin/', admin.site.urls),

    # ──────────────────────────────────────────────────────────────
    # include() cria a "linha de transferência":
    # Qualquer URL que começar com "api/" é repassada para
    # o urls.py do app "animais" resolver o resto.
    #
    # Exemplo:
    #   Requisição chega: /api/animais/porte/P/
    #   Django vê "api/" → repassa "animais/porte/P/" para animais/urls.py
    #   animais/urls.py encontra o path correspondente → chama a view
    # ──────────────────────────────────────────────────────────────
    path('api/', include('animais.urls')),
]