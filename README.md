🕸️ Domain Classifier Scraper (Python + Gemini AI)

Script em Python que visita milhares de domínios, extrai informações básicas de cada página e envia os dados para análise usando a API do Gemini (Google AI).
Projetado para estudos, automação, SEO e projetos de portfólio.

🚀 Funcionalidades

Leitura de 5.000+ domínios a partir de um arquivo .txt

Download da página inicial e parsing HTML com BeautifulSoup

Extração automática de:

Título (<title>)

Meta description

Primeiro <h1>

Snippet do texto da página

Envio dos dados para classificação via Gemini API

Geração de arquivo final results.csv

Processamento mais rápido usando ThreadPoolExecutor

Totalmente compatível com Windows

🧩 Tecnologias Utilizadas

Python 3.10+

Requests

BeautifulSoup4

Google Generative AI (Gemini API)

ThreadPoolExecutor (concurrent.futures)

📁 Estrutura do Projeto
/
|-- domains.txt              # Lista de domínios para processar
|-- script.py                # Script principal
|-- results.csv              # Arquivo gerado com os resultados
|-- README.md

🔧 Como executar no Windows
1. Instale o Python 3.10 ou superior

Baixe em:
https://www.python.org/downloads/

✔️ Marque a opção Add Python to PATH

2. Instale as dependências

Execute no terminal:

pip install requests beautifulsoup4 google-generativeai

3. Configure a chave da API Gemini

No script (script.py), configure:

import google.generativeai as genai

genai.configure(api_key="SUA_GEMINI_API_KEY")


Depois é só substituir "SUA_GEMINI_API_KEY" pela sua chave.

4. Adicione sua lista de domínios

Crie ou edite o arquivo:

domains.txt


Com um domínio por linha:

exemplo.com
minhaloja.net
empresaabc.org

5. Execute o script

No terminal:

python script.py


Quando terminar, o arquivo:

results.csv


estará preenchido com:

Domínio

Título

Meta description

H1

Snippet

Classificação gerada pelo Gemini

📊 Exemplo de saída do CSV
domain	title	meta_description	h1	snippet	classification
exemplo.com	Exemplo Site	Página institucional	Bem-vindo	Trecho extraído…	Categoria: Institucional
loja123.net	Home	—	Produtos	Trecho da página…	Categoria: E-commerce
📌 Destaques do Projeto

Demonstra suas habilidades com:

Python

Web scraping

Integração com APIs de IA (Gemini)

Automação

Processamento em massa

Excelente peça de portfólio back-end

Estrutura profissional, limpa e escalável

Fácil de converter para outros modelos de IA

👨‍💻 Autor

Projeto desenvolvido por Hallan de Sousa Brito
Back-end Developer & Software Engineering Student