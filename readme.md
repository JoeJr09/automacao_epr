# Projeto de automação em Python

Este projeto automatiza a coleta de informações do site EP (Caesb) e atualiza/gera planilhas Excel com os dados coletados. As planilhas usadas pelo projeto não estão incluídas no repositório por conterem dados confidenciais.

## Funcionalidade
- Acessa o site do EP Caesb (via Selenium).
- Extrai dados relevantes sobre projetos (scraper).
- Atualiza ou cria planilhas Excel (openpyxl).
- Fornece uma interface simples (Tkinter) para executar a automação localmente.

## Requisitos
- Python 3.8+
- Dependências listadas em `requirements.txt` (ex.: selenium, openpyxl, tk)

Instale dependências com:

```powershell
pip install -r requirements.txt
```

Observação: é necessário ter o driver do navegador compatível com o Selenium instalado (por exemplo, chromedriver para Google Chrome) e disponível no PATH ou configurado no código.

## Como executar

1. Verifique se as dependências estão instaladas.
2. Configure (se necessário) o driver do Selenium.
3. Execute o arquivo principal:

```powershell
python main.py
```

O `main.py` é o ponto de entrada do programa e orquestra a execução das etapas (scraping → processamento → escrita em Excel). Dependendo do fluxo, a interface em `ui.py` pode ser exibida para interação local.

## Estrutura do projeto

- `main.py` — Ponto de entrada; coordena as chamadas entre módulos.
- `scraper.py` — Contém funções para acessar o site e extrair os dados dos projetos.
- `excel_handler.py` — Funções para leitura/escrita/atualização de planilhas Excel usando `openpyxl`.
- `ui.py` — Interface gráfica simples (Tkinter) para iniciar a automação sem usar o terminal.
- `utils.py` — Helpers utilitários (por exemplo: formatação de dados, salvamento de logs, tratamento de exceções).
- `readme.md` — Este arquivo (documentação do projeto).
- `requirements.txt` — Dependências do projeto.

## Como o código funciona (resumo técnico)

- O scraper usa Selenium para navegar e coletar os elementos/valores necessários do site.
- Os dados coletados são normalizados/formatados em `utils.py` quando aplicável.
- `excel_handler.py` abre a planilha (ou cria uma nova), localiza/insere linhas apropriadas e salva a planilha atualizada.
- `main.py` combina essas etapas e pode ser chamado diretamente ou por `ui.py`.

## Notas sobre dados confidenciais
As planilhas com dados reais não estão no repositório. Ao executar o projeto localmente, garanta que:

- Você tenha permissão para acessar e processar os dados.
- Arquivos sensíveis permaneçam em pastas seguras e não sejam comitados ao Git.

## Exemplos rápidos
- Rodar a automação principal (modo sem UI): `python main.py`
- Abrir a interface (se implementada): execute `python ui.py` (ou verifique se `main.py` abre a UI)

## Informações sobre o projeto
Vale ressaltar que este e um projeto inicial e ainda incompleto e com inconsistensias para a leitura de dados divergentes, e um projeto de uso pessoal para a melhor contribuição das demandas do meu setor, logo e um projeto pessoal sem fins lucrativos. 


---


