# meu_app/views.py
from django.shortcuts import render, redirect
from .forms import ImagemForm

def upload_imagem_view(request):
    if request.method == 'POST':
        # MUITO IMPORTANTE: Passar request.FILES para o formulário
        form = ImagemForm(request.POST, request.FILES)
        
        if form.is_valid():
            form.save()
            # Redireciona para uma página de sucesso (ou para a mesma página)
            return redirect('pagina_de_sucesso') # Crie esta URL
    else:
        # Se for um GET, apenas exibe o formulário vazio
        form = ImagemForm()

    return render(request, 'meu_app/upload_template.html', {'form': form})

# Você também precisará de uma view simples para a página de sucesso
def pagina_de_sucesso_view(request):
    return render(request, 'meu_app/sucesso.html')