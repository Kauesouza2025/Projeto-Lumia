# meu_app/forms.py
from django import forms
from .models import UploadImagem

class ImagemForm(forms.ModelForm):
    
    class Meta:
        model = UploadImagem
        fields = ['titulo', 'imagem']
        labels = {
            'titulo': 'Título da Imagem',
            'imagem': 'Selecione a Imagem',
        }

    def clean_imagem(self):
        """
        Validador customizado para o campo 'imagem'.
        """
        imagem = self.cleaned_data.get('imagem')

        if not imagem:
            raise forms.ValidationError("Nenhuma imagem selecionada.")

        # --- VALIDAÇÃO DE TAMANHO ---
        # Define o tamanho máximo em bytes (ex: 2MB)
        tamanho_maximo = 2 * 1024 * 1024  # 2MB
        if imagem.size > tamanho_maximo:
            # Converte bytes para MB para a mensagem de erro
            tamanho_mb = tamanho_maximo / (1024 * 1024)
            raise forms.ValidationError(f"A imagem é muito grande. O tamanho máximo permitido é de {tamanho_mb}MB.")

        # --- VALIDAÇÃO DE TIPO (SEGURANÇA) ---
        # Verifica o 'content_type' para garantir que é uma imagem.
        tipos_permitidos = ['image/jpeg', 'image/png', 'image/gif']
        if imagem.content_type not in tipos_permitidos:
            raise forms.ValidationError("Tipo de arquivo inválido. Apenas arquivos JPEG, PNG e GIF são permitidos.")

        # O Django ImageField já faz uma boa verificação, mas esta é uma camada extra.
        
        return imagem