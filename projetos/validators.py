from django.core.exceptions import ValidationError

def validate_tamanho_matricula(value):
    if len(value) != 14:
        raise ValidationError(
            'A matricula deve ter exatamnte 14 digitos! recebido: %(value)s',
            params={'value':len(value)}
        )

def validar_tamanho_arquivo(value):
    if value.size > 10 * 1024 * 1024:
        raise ValidationError(
            'O maior tamanho permitido e 10MB! recebido: %(value)s',
            params={'value':value.size/1024*1024}
        )
        