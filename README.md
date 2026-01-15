# 📺 Projeto YouTube – Modelagem, Normalização e Análise de Dados com Django

Este projeto tem como objetivo a **modelagem, normalização, importação e análise de dados do YouTube**, utilizando o **Django ORM**, seguindo requisitos acadêmicos definidos em aula.

A aplicação trabalha com dados **não normalizados** (CSV) e realiza:
- Limpeza e tratamento dos dados
- Normalização em múltiplos modelos relacionados
- Validações de domínio
- Consultas avançadas utilizando Managers e QuerySets customizados

---

## 🧠 Objetivos do Projeto

- Aplicar conceitos de **modelagem relacional**
- Praticar **validações de dados no Django**
- Implementar **Managers customizados** com consultas complexas
- Trabalhar com **importação de dados reais (CSV)**
- Consolidar o uso do **Django ORM** para análise de dados

---

## 🗂️ Modelos Principais

### 🎥 Video
Representa um vídeo do YouTube, contendo informações como:
- ID do vídeo
- Canal
- Categorias (ManyToMany)
- Playlist (opcional)
- Métricas (likes, dislikes, comentários, downloads, etc.)
- Idioma
- Data de postagem
- Visibilidade
- Resolução do vídeo

Possui:
- Validação de data (não permite datas futuras)
- Normalização automática do idioma
- Validações executadas via `clean()` e `full_clean()` no `save()`

---

### 📡 Canal
Representa um canal do YouTube:
- ID do canal
- Nome
- Quantidade de inscritos

---

### 🗂️ Categoria
Representa categorias de vídeos:
- Nome único
- Relacionamento ManyToMany com vídeos

---

### 📑 Playlist
Representa playlists do YouTube:
- ID da playlist
- Nome
- Relacionamento opcional com vídeos

---

## 🛠️ Importação de Dados

O projeto inclui um **script de importação** responsável por:

- Ler um arquivo CSV não normalizado
- Criar ou reutilizar:
  - Canais
  - Categorias
  - Playlists
  - Vídeos
- Limpar e tratar dados inconsistentes
- Garantir integridade relacional
- Reportar erros por linha do CSV

Exemplos de tratamentos realizados:
- Conversão segura de inteiros
- Tratamento de datas inválidas
- Normalização de idiomas (`pt`, `pt-BR`, `en-US`, etc.)
- Garantia de resolução mínima (144p)
- Prevenção de vídeos sem categorias

---

## 📊 VideoManager (Consultas Avançadas)

Foram implementados **Managers customizados**, com métodos como:

- `publicos()` / `privados()`
- `videos_do_canal(canal_id)`
- `videos_da_categoria(nome)`
- `sem_playlist()`
- `top_por_likes()`
- `top_por_engajamento()`
- `ranking_canais_por_qtd_videos()`
- `ranking_canais_por_soma_likes()`
- `stats_por_qualidade()`
- `stats_por_idioma()`
- `ExpressionWrapper`
- `F expressions`
- `distinct`
- Relacionamentos complexos (ForeignKey e ManyToMany)

---
- Data de postagem não pode estar no futuro
- Resolução mínima do vídeo (144p)
- Idiomas aceitos com validação de formato:
  - `pt`, `en`, `es`
  - `pt-BR`, `en-US`, etc.
- Prevenção de dados inconsistentes no momento do salvamento

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Django
- Django ORM
- SQLite (ou outro banco compatível)
- CSV
- Git & GitHub

---

## 📌 Observações Acadêmicas

- As **assinaturas dos métodos** dos Managers foram definidas pelo professor
- A **implementação interna** foi desenvolvida de forma autoral
- O projeto prioriza clareza, organização e boas práticas de Django

---

## 👤 Autor

**Gabriel da Silva Nunes**  
Estudante de Sistemas para Internet  
Professor de Inglês | Desenvolvedor em transição para tecnologia  

---

## 📄 Licença

Este projeto é de uso acadêmico e educacional.

## 🧪 Validações Implementadas


Essas consultas utilizam:
- `aggregate`
- `ExpressionWrapper`
- `F expressions`
- `distinct`
- Relacionamentos complexos (ForeignKey e ManyToMany)

---

## 🧪 Validações Implementadas

- Data de postagem não pode estar no futuro
- Resolução mínima do vídeo (144p)
- Idiomas aceitos com validação de formato:
  - `pt`, `en`, `es`
  - `pt-BR`, `en-US`, etc.
- Prevenção de dados inconsistentes no momento do salvamento

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Django
- Django ORM
- SQLite (ou outro banco compatível)
- CSV
- Git & GitHub

---

## 📌 Observações Acadêmicas

- As **assinaturas dos métodos** dos Managers foram definidas pelo professor
- A **implementação interna** foi desenvolvida de forma autoral
- O projeto prioriza clareza, organização e boas práticas de Django

---

## 👤 Autor

**Gabriel da Silva Nunes**  
Estudante de Sistemas para Internet  
Professor de Inglês | Desenvolvedor em transição para tecnologia  

---

## 📄 Licença

Este projeto é de uso acadêmico e educacional.

