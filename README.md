# 🕵️‍♂️ Mercado Livre Web Scraper - Anti-Bot Bypass

Este é um projeto de engenharia de dados e automação focado na extração escalável de produtos do Mercado Livre. O grande diferencial deste projeto não é apenas a raspagem em si, mas a implementação de técnicas avançadas de **User-First Locators** e **Bypass de Sistemas de Segurança (Anti-Bot/CAPTCHA)**, simulando perfeitamente o comportamento humano para garantir a resiliência do script.

O projeto foi estruturado pensando no desacoplamento de código, preparado para receber inputs dinâmicos de uma futura interface gráfica (UI).

---

## 🚀 Principais Diferenciais Técnicos

Para evitar bloqueios e garantir que o script funcione a longo prazo, implementei as seguintes estratégias de engenharia de software:

* **Identidade Furtiva (User-Agent Spoofing):** Configuração de headers HTTP realistas e manipulação do User-Agent para mascarar a assinatura automatizada do navegador.
* **Contexto Persistente (Bypass de CAPTCHA):** Utilização de `launch_persistent_context` do Playwright. Os cookies de confiabilidade e sessões são salvos localmente (isolados via `.gitignore`), permitindo passar por barreiras de segurança (como Cloudflare) de forma vitalícia após a primeira validação humana.
* **Comportamento Humano (Human-like Delays):** Implementação de tempos de espera dinâmicos e aleatórios (`random.uniform`) e simulação de rolagens de página (`window.scrollBy`) para quebrar padrões identificáveis por algoritmos de detecção de bots.
* **User-First Locators:** Uso estratégico do método `get_by_role` recomendado pela equipe do Playwright, tornando os seletores imunes a mudanças frequentes nas classes CSS do layout do site.
* **Tratamento de Erros Resiliente:** Bloco `try/except` cirúrgico dentro do laço de iteração para garantir que anomalias em produtos isolados (anúncios patrocinados, layouts alternativos) não interrompam o fluxo principal de coleta.

---

## 🛠️ Tecnologias e Ferramentas

* **Python 3** (Linguagem base)
* **Playwright** (Sync API - Automação e extração de SPA/sites dinâmicos)
* **Urllib.parse** (Tratamento e sanitização de queries de URL)
* **Git / GitHub** (Controle de versão e boas práticas de segurança de credenciais)

---

## 📉 Arquitetura do Fluxo de Dados

O script funciona através de injeção de dependência via terminal/input, estruturado para fácil integração com frameworks de UI (como Streamlit ou CustomTkinter):

```text
[Input do Usuário] ➡️ [Sanitização de URL] ➡️ [Abertura de Contexto Persistente] ➡️ [Simulação de Scroll Humano] ➡️ [Mapeamento via Roles] ➡️ [Lista de Dicionários / JSON]

```

---

## 📂 Como Executar o Projeto

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git

```


2. Instale as dependências:
```bash
pip install playwright
playwright install chromium

```


3. Execute o script:
```bash
python nome_do_seu_arquivo.py

```


4. *Nota de Uso:* Na primeira execução, caso o Mercado Livre exiba um desafio visual (CAPTCHA), resolva-o manualmente na janela do navegador. O token de validação será salvo na pasta local `perfil_ml`, e as próximas execuções serão 100% automatizadas.