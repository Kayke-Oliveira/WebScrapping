from playwright.sync_api import sync_playwright
import time
import random
import urllib.parse  # Biblioteca padrão para tratar textos em URLs

print("Iniciando web scraping...")


def web_scraping_produtos(termo_pesquisado):

    # Como links da internet não podem ter espaços em branco, essa função transforma os espaços em caracteres especiais.
    termo_formatado = urllib.parse.quote(termo_pesquisado)

    url_busca = f'https://lista.mercadolivre.com.br/{termo_formatado}'

    produtos_coletados = []

    with sync_playwright() as pw:
        # Abrir navegador
        contexto = pw.chromium.launch_persistent_context(
            user_data_dir="./perfil_ml",  # Os dados de login/cookies ficam aqui
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36",
            headless=False,
            args=[
                "--window-size=1024,600",
                "--window-position= 0, 50"
                # Remove a bandeira de "controlado por automação"
                "--disable-blink-features=AutomationControlled",
            ],
            extra_http_headers={
                "Accept-Language": "pt-BR,pt;q=0.9",
                "Referer": "https://google.com"
            },
            viewport={'width': 1024, 'height': 600, }
        )

        pagina = contexto.new_page()

        print('Realizando a sua pesquisa...')
        pagina.goto(url_busca, wait_until='load')

        # Utilizamos os time.sleep para mascarar que é uma automação realizando a busca, tornando mais lenta a ação do robô
        time.sleep(random.uniform(2.5, 4.0))

        pagina.wait_for_timeout(2000)

        print('Coletando dados dos produtos...')

        # Raspagem inicia aqui, o pagina.locator vai direto no container que envolve/organiza visualmente a lista de itens encontradas
        pagina.locator(
            '.ui-search-result__wrapper').first.wait_for(state="visible")

        # Rola o equivalente a uma tela para baixo para renderizar mais coisas, simula o delay humano
        pagina.evaluate("window.scrollBy(0, 400);")
        time.sleep(1.5)

        containers = pagina.locator('.ui-search-result__wrapper')

        # Contagem de itens encontrados na pagina atual
        total_produtos = containers.count()
        print(f'Foram encontrados {total_produtos} produtos nesta página.')

        # Aqui começa o loop pra iterar sobre cada produto encontrado
        for i in range(total_produtos):
            produto_atual = containers.nth(i)

            try:
                # Extraindo o nome do produto
                nome = produto_atual.get_by_role("heading").inner_text()

                # Extraindo preço
                preco = produto_atual.locator(
                    '.poly-price__current').first.inner_text()

                # Extraindo a url do produto
                url = produto_atual.get_by_role(
                    'link').first.get_attribute('href')

                # Criando a lista de dicionários
                dicionario_produto = {
                    'nome do produto': nome.strip(),
                    'preço': f'R$ {preco.strip()}',
                    'url': url
                }

                produtos_coletados.append(dicionario_produto)

                time.sleep(random.uniform(0.2, 0.7))

            except Exception as e:
                # Se algum produto tiver uma estrutura diferente (tipo anúncio ou um layout diferente), evita que o código quebre
                print(f'Erro ao coletar o produto {i}:{e}')
                continue

        print("\n--- RESULTADO DA COLETA ---")
        pagina.wait_for_timeout(80000)
        contexto.close()

        for prod in produtos_coletados:
            print(prod)


termo_pesquisado = input('Digite o nome de um produto que deseja buscar:')
web_scraping_produtos(termo_pesquisado)