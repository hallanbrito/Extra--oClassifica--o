import csv
import time
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

# Configuracoes
INPUT_FILE = "domains.txt"  # um dominio por linha
OUTPUT_FILE = "results.csv"
MAX_WORKERS = 10  # numero de threads
REQUEST_TIMEOUT = 10  # segundos para baixar HTML
GEMINI_API_KEY = "SUA_GEMINI_API_KEY"
GEMINI_MODEL = "models/gemini-1.5-flash"

# Instrucoes de classificacao (o cliente vai te passar isso)
CLASSIFICATION_INSTRUCTIONS = """
Voce e um classificador de sites. Com base nas informacoes fornecidas
(titulo, meta-description, H1 e trecho de texto), determine a categoria do site
segundo as regras abaixo:

[COLE AQUI AS REGRAS QUE O CLIENTE FORNECER]

Responda APENAS com o nome da categoria, sem explicacoes adicionais.
"""

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; DomainClassifierBot/1.0; +https://example.com/bot)"
}


def fetch_page(domain: str):
    """Baixa a pagina inicial do dominio e retorna o HTML ou None."""
    urls_to_try = [f"https://{domain}", f"http://{domain}"]
    for url in urls_to_try:
        try:
            resp = requests.get(url, headers=headers, timeout=REQUEST_TIMEOUT)
            if resp.status_code == 200 and "text/html" in resp.headers.get(
                "Content-Type", ""
            ):
                return resp.text
        except requests.RequestException:
            continue
    return None


def parse_page(html: str):
    """Extrai titulo, meta-description, h1 e snippet de texto do HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string.strip() if soup.title and soup.title.string else ""

    meta_desc_tag = soup.find("meta", attrs={"name": "description"})
    meta_description = meta_desc_tag.get("content", "").strip() if meta_desc_tag else ""

    h1_tag = soup.find("h1")
    h1_text = h1_tag.get_text(strip=True) if h1_tag else ""

    body_text = soup.get_text(separator=" ", strip=True)
    snippet = body_text[:500]  # pequeno trecho para a LLM

    return title, meta_description, h1_text, snippet


def classify_with_gemini(domain, title, meta_description, h1_text, snippet):
    """Envia os dados para a API do Gemini e retorna a classificacao."""
    prompt = f"""
Dados do site:
Dominio: {domain}
Titulo: {title}
Meta-description: {meta_description}
H1: {h1_text}
Trecho da pagina: {snippet}

{CLASSIFICATION_INSTRUCTIONS}
""".strip()

    url = f"https://generativelanguage.googleapis.com/v1beta/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "contents": [
            {
                "parts": [
                    {"text": "Voce e um classificador de sites."},
                    {"text": prompt},
                ]
            }
        ]
    }

    try:
        resp = requests.post(url, json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        classification = (
            data.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [{}])[0]
            .get("text", "")
            .strip()
        )
        return classification
    except Exception as e:
        print(f"Erro ao classificar dominio {domain}: {e}")
        return ""


def process_domain(domain: str):
    domain = domain.strip()
    if not domain:
        return None

    print(f"Processando: {domain}")

    html = fetch_page(domain)
    if not html:
        print(f"Falha ao baixar: {domain}")
        return [domain, "", "", "", "", ""]

    title, meta_description, h1_text, snippet = parse_page(html)
    classification = classify_with_gemini(
        domain, title, meta_description, h1_text, snippet
    )

    return [domain, title, meta_description, h1_text, snippet, classification]


def load_domains(filename: str):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main():
    domains = load_domains(INPUT_FILE)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(
            ["domain", "title", "meta_description", "h1", "snippet", "classification"]
        )

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            future_to_domain = {executor.submit(process_domain, d): d for d in domains}

            for future in as_completed(future_to_domain):
                result = future.result()
                if result:
                    writer.writerow(result)
                    # Pequena pausa opcional para nao sobrecarregar a API
                    time.sleep(0.1)

    print(f"Concluido! Resultados salvos em {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
