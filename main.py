import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_g1_politica_news():
    url = "https://g1.globo.com/politica/"
    # Cabeçalhos completos para simular um navegador Chrome real
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate, br',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status() # Lança um erro para status codes HTTP ruins
        soup = BeautifulSoup(response.content, 'html.parser')
        
        noticias_encontradas = []
        
        # Inspecionar o HTML do G1 Política para encontrar os seletores corretos.
        # O G1 usa 'div' com a classe 'feed-post-body' para cada notícia.
        for article in soup.find_all('div', class_='feed-post-body', limit=10):
            title_element = article.find('a', class_='feed-post-link')
            if title_element:
                titulo = title_element.get_text().strip()
                link = title_element['href']
                
                # Garante que o link é completo (HTTPS)
                if not link.startswith("https://g1.globo.com"): # Ajustar base_url se necessário
                    link = "https://g1.globo.com" + link
                
                noticias_encontradas.append((titulo, link))
        
        return noticias_encontradas
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição: {e}")
        return []
    except Exception as e:
        print(f"Erro: {e}")
        return []

if __name__ == "__main__":
    print(f"Buscando notícias de Política (G1) ({datetime.now().strftime('%d/%m %H:%M')})...")
    noticias = get_g1_politica_news()
    
    if noticias:
        with open("noticias_politica.txt", "w", encoding="utf-8") as f:
            f.write(f"RESUMO DE NOTÍCIAS DE POLÍTICA - G1 - {datetime.now()}\n\n")
            for i, (titulo, link) in enumerate(noticias, 1):
                msg = f"{i}. {titulo}\n   Link: {link}\n"
                print(msg)
                f.write(msg + "\n")
        print("Sucesso! As notícias foram salvas em 'noticias_politica.txt'")
    else:
        print("Nenhuma notícia específica encontrada no momento no G1 Política.")