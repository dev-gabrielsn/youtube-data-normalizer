import os
import django

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "projeto_youtube.settings"
)

django.setup()

from datetime import datetime, date
from my_app.models import Video, Canal, Categoria, Playlist
import csv



def to_int(value):
    # Evitei usar regex aqui, pois não vimos em aula.
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return 0

def clean_str(value, *, lower=False, empty_to_none=False):
    if value is None:
        return None

    value = str(value).strip()

    if value.lower() == 'nan' or value == '':
        return None if empty_to_none else ''

    if lower:
        value = value.lower()

    return value


def parse_date(value):
    if not value:
        return None
    value = str(value).strip()

    if isinstance(value, (datetime, date)):
        return value.date() if isinstance(value, datetime) else value

    value = value.strip()
    if value.lower() == 'nan':
        return None

    value = value.replace('/', '-')
    formats = ["%Y-%m-%d", "%m-%d-%Y", "%d-%m-%Y", "%Y-%d-%m"]
    for f in formats:
        try:
            return datetime.strptime(value, f).date()
        except ValueError:
            pass
    print(value)
    # data inválida (ex: 31-02-2024)
    return None


with open('youtube.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    erros = 0
    header = next(reader)  # pula cabeçalho

    for line_number, row in enumerate(reader, start=2):
        try:
            (
                video_id,
                url,
                titulo,
                likes,
                dislikes,
                salvos,
                downloads,
                duracao,
                comentarios,
                qualidade_px,
                canal_id,
                canal_nome,
                canal_inscritos,
                categorias,
                palavras_chave,
                descricao,
                data_postagem,
                visibilidade,
                playlist_id,
                playlist_nome,
                idioma
            ) = row
            video_id = clean_str(video_id, empty_to_none=True)
            url = clean_str(url, empty_to_none=True)
            titulo = clean_str(titulo, empty_to_none=True)
            likes = to_int(likes)
            dislikes = to_int(dislikes)
            salvos = to_int(salvos)
            downloads = to_int(downloads)
            duracao = datetime.strptime(duracao, "%H:%M:%S").time()
            comentarios = to_int(comentarios)
            qualidade_px = to_int(qualidade_px.replace("p", "").replace("P", ""))
            if qualidade_px < 144:
                qualidade_px = 144
            canal_id = clean_str(canal_id, empty_to_none=True)
            canal_nome = clean_str(canal_nome, empty_to_none=True)
            canal_inscritos = to_int(canal_inscritos)
            categorias = clean_str(categorias, lower=True)
            palavras_chave = [p.strip().lower() for p in palavras_chave.split(';') if p.strip()]
            descricao = clean_str(descricao)
            data_postagem = parse_date(data_postagem)
            visibilidade = clean_str(visibilidade).upper().replace("Ú", "U")
            playlist_id = clean_str(playlist_id, empty_to_none=True)
            playlist_nome = clean_str(playlist_nome, empty_to_none=True)


            # Canal
            canal, _ = Canal.objects.get_or_create(
                canal_id=canal_id,
                defaults={
                    'canal_nome': canal_nome,
                    'canal_inscritos': canal_inscritos
                }
            )

            # Categorias
            categorias_lista = [
                c.strip().lower()
                for c in categorias.split(';')
                if c.strip()
            ]
            if not categorias_lista:
                raise ValueError("Vídeo sem categorias")

            categorias_objs = []
            for nome in categorias_lista:
                categoria, _ = Categoria.objects.get_or_create(nome=nome)
                categorias_objs.append(categoria)

            # Playlist
            playlist = None
            if playlist_id and playlist_nome:
                playlist, _ = Playlist.objects.get_or_create(
                    playlist_id=playlist_id,
                    defaults={'nome': playlist_nome}
                )

            # Video
            video = Video(
                video_id=video_id,
                url=url,
                titulo=titulo,
                likes=likes,
                dislikes=dislikes,
                salvos=salvos,
                downloads=downloads,
                duracao=duracao,
                comentarios=comentarios,
                qualidade_px=qualidade_px,
                palavras_chave=palavras_chave,
                descricao=descricao,
                data_postagem=data_postagem,
                visibilidade=visibilidade,
                idioma=idioma,
                canal=canal,
                playlist=playlist
            )
            video.full_clean()
            video.save()
            video.categorias.set(categorias_objs) # Coloca as categorias no vídeo:
            # print("Vídeo importado com sucesso.")

        except Exception as e:
            print(f"Linha {line_number} descartada: {e}")
            erros += 1



print(f"Importação finalizada! Erros: {erros}")
