import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_bbc_world_news():
    url = "https://www.bbc.com/portuguese/topics/c7zp57yyz25t"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        noticias_encontradas = []
        
        # Procurar por elementos que contêm as notícias
        # A estrutura da BBC costuma usar 'div' com classes específicas para artigos.
        # A inspeção manual da página seria ideal para identificar os seletores exatos.
        for article_tag in soup.find_all(['article', 'div'], class_=lambda x: x and (
            'bbc-gs-grid-item' in x or 'qa-story-block' in x or 'promo-unit' in x or 'gel-layout__item' in x
        )):
            link_element = article_tag.find('a', href=True)
            if link_element:
                titulo = link_element.get_text().strip()
                link = link_element['href']
                
                # Filtra links irrelevantes e garante que é um link de notícia válido
                if titulo and len(titulo) > 20 and "http" in link and not any(exclusion in link for exclusion in ["privacy", "cookies", "terms", "help", "topics", "programmes", "_offices"]):
                    # Garante que o link é completo (HTTPS)
                    if not link.startswith("https://www.bbc.com"): # Ajustar base_url se necessário
                        link = "https://www.bbc.com" + link
                    
                    noticias_encontradas.append((titulo, link))
                    if len(noticias_encontradas) >= 10:
                        break
        
        return noticias_encontradas
    except Exception as e:
        print(f"Erro: {e}")
        return []

if __name__ == "__main__":
    print(f"Buscando notícias do Mundo (BBC Brasil) ({datetime.now().strftime('%d/%m %H:%M')})...")
    noticias = get_bbc_world_news()
    
    if noticias:
        with open("noticias_mundo.txt", "w", encoding="utf-8") as f:
            f.write(f"RESUMO DE NOTÍCIAS DO MUNDO - BBC Brasil - {datetime.now()}\n\n")
            for i, (titulo, link) in enumerate(noticias, 1):
                msg = f"{i}. {titulo}\n   Link: {link}\n"
                print(msg)
                f.write(msg + "\n")
        print("Sucesso! As notícias foram salvas em 'noticias_mundo.txt'")
    else:
        print("Nenhuma notícia específica encontrada no momento na BBC Brasil.")