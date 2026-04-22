from scraper import coletar_dados
from excel_handler import atualizar_planilha

def executar(config):
    print(" Coletando dados...")
    dados = coletar_dados(config)

    if not dados:
        print(" Nenhum dado novo encontrado.")
        return

    print(" Atualizando planilha...")
    atualizar_planilha(config["arquivo"], dados, config["codigo"])

    print(" Finalizado!")