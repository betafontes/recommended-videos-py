# Sistema de Recomendação de Vídeos

Projeto simples de recomendação de vídeos feito em **Python** usando **Streamlit**, que recomenda vídeos com base nas **categorias que o usuário já assistiu**.

---

## Tecnologias utilizadas

- Python  
- Pandas  
- Scikit-learn  
- Streamlit  

---

## Instalação

Siga os passos abaixo para rodar o projeto localmente:

```bash
git clone https://github.com/betafontes/recommended-videos-py.git
cd recommended-videos-py

# Crie e ative o ambiente virtual

# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Rode o projeto
streamlit run main.py
