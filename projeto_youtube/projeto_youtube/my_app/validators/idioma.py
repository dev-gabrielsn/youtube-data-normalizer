from django.core.exceptions import ValidationError

IDIOMAS_ACEITOS = {"pt", "en", "es"}
PAISES_ACEITOS = {"BR", "US", "ES", "PT"}


def validate_idioma(value):
    if not value:
        return

    valor = str(value).strip()
    partes = valor.replace("_", "-").split("-")

    if len(partes) == 1:
        idioma = partes[0].lower()
        if idioma not in IDIOMAS_ACEITOS:
            raise ValidationError("Idioma inválido.")

    elif len(partes) == 2:
        idioma = partes[0].lower()
        pais = partes[1].upper()

        if idioma not in IDIOMAS_ACEITOS or pais not in PAISES_ACEITOS:
            raise ValidationError("Idioma ou país inválido.")

    else:
        raise ValidationError("Formato de idioma inválido.")