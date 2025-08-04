import streamlit as st
import pandas as pd

# transforma texto em vetores numéricos com base em frequência de palavras
from sklearn.feature_extraction.text import TfidfVectorizer

# importa a função para calcular similaridade entre vetores
from sklearn.metrics.pairwise import cosine_similarity

def dados_videos():
  return pd.DataFrame({
    'id': [1, 2, 3, 4, 5, 6],  
    'title': [  
      '- Rotina da Vida',
      '- Criando uma API em Python',
      '- Automação em Python',
      '- Vlog na Italia',
      '- Cursos de TI',
      '- Primeiros Passos em Python',
    ],
    'categoria': [  
      'rotina em geral',
      'programação python',
      'estudos programação',
      'vlog viagem',
      'cursosti',
      'programação python',
    ],
    'url': [  
      'https://www.youtube.com/watch?v=XKnuf_haCNo',
      'https://www.youtube.com/watch?v=FBLAV1SbJFk',
      'https://www.youtube.com/watch?v=44wFWFHy-iA',
      'https://www.youtube.com/watch?v=Olh0ifxiQNo',
      'https://www.youtube.com/watch?v=FZNIRkHxRFQ',
      'https://www.youtube.com/watch?v=4p7axLXXBGU',
    ],
  })

# Função que recomenda vídeos com base nas categorias que o usuário já assistiu
def recomendacoes_videos(videos, categorias_assistidas):
  vetorizador = TfidfVectorizer()  
  vetores_categorias = vetorizador.fit_transform(videos['categoria'])  
  vetores_assistidos = vetorizador.transform(categorias_assistidas) 

  # Calcula a similaridade entre cada categoria de vídeo e as categorias assistidas
  similaridade = cosine_similarity(vetores_categorias, vetores_assistidos)

  # Cria uma nova coluna no DataFrame com a pontuação de similaridade de cada vídeo
  videos['pontuacao'] = similaridade.sum(axis=1)

  # Filtra os vídeos que têm pontuação e que não pertencem às categorias já assistidas
  recomendados = videos[
    (videos['pontuacao'] > 0) & 
    (~videos['categoria'].isin(categorias_assistidas))
  ].sort_values(by='pontuacao', ascending=False) 

  return recomendados  

# Função que exibe um vídeo no Streamlit
def mostrar_video(video):
  st.markdown(f"#### {video['title']}")  
  video_id = video['url'].split('v=')[-1]  
  st.video(f"https://www.youtube.com/embed/{video_id}")  # Exibe o vídeo embutido no Streamlit

# Função principal 
def main():
  st.title("Vídeos Recomendados")  

  videos = dados_videos()  # Carrega os dados dos vídeos

  st.subheader("Vídeos disponíveis:")  
  for _, video in videos.iterrows():  # Percorre cada vídeo
    mostrar_video(video)  # Mostra o vídeo na tela
    st.write("---")  # Linha

  st.subheader("Selecione as categorias que você já assistiu:")  
  categorias = videos['categoria'].unique().tolist()  # Lista de categorias únicas
  categorias_selecionadas = st.multiselect("Categorias assistidas:", categorias)  # Multiselect pro usuário

  if st.button("Gerar Recomendação"):
    if not categorias_selecionadas:
      st.warning("Por favor, selecione ao menos uma categoria para gerar recomendações.")  
    else:
      recomendados = recomendacoes_videos(videos, categorias_selecionadas)  # Gera as recomendações
      if recomendados.empty:
        st.info("Nenhuma recomendação encontrada com base nas categorias selecionadas.")  # Se não tiver sugestões
      else:
        st.success("Recomendamos os seguintes vídeos:")  
        for _, video in recomendados.iterrows():  # Mostra cada vídeo recomendado
          mostrar_video(video)
          st.write("---")

# Garante que a função main só será executada se o script for rodado diretamente
if __name__ == "__main__":
  main()
