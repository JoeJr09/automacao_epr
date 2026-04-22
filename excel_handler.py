from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font
from datetime import datetime
from utils import adicionar_dias_uteis, normalizar

amarelo = PatternFill(start_color="FFFF00", fill_type="solid")
vermelho = Font(color="FF0000", bold=True)

def match_tipo(nome, tipo):
    nome = nome.lower()
    if tipo == "ORÇ":
        return "orçamento" in nome
    if tipo == "HID":
        return "hid" in nome
    return True

def ja_existe(ws, nome_produto, versao, osp):
    for row in ws.iter_rows(min_row=2):
        nome = str(row[1].value)
        versao_cell = str(row[0].value)

        if nome_produto in nome and osp.split("-")[0] in nome and str(versao) in versao_cell:
            return True
    return False

def atualizar_planilha(arquivo, dados, codigo):
    wb = load_workbook(arquivo)
    ws = wb.active

    dias = 5 if "9640" in codigo else 8
    alteracoes = 0

    for item in dados:

        print("\n Processando:", item)

        data_receb = item["data_obj"]
        osp_base = item["osp"].split("-")[0]
        produto = item["produto"]
        tipo = item["tipo"]

        candidatos = []

        for i, row in enumerate(ws.iter_rows(min_row=2), start=2):
            nome = str(row[1].value)

            if normalizar(osp_base) in normalizar(nome) and normalizar(produto) in normalizar(nome):
                candidatos.append((i, row, nome))

        if not candidatos:
            print(" Nenhum match")
            continue

        linha = None

        for i, row, nome in candidatos:
            if match_tipo(nome, tipo):
                linha = (i, row)
                break

        if not linha:
            linha = (candidatos[0][0], candidatos[0][1])

        i, row = linha

        # pintar
        for c in row:
            c.fill = amarelo

        ws[f"H{i}"] = data_receb.strftime("%d/%m/%Y")
        ws[f"H{i}"].font = vermelho

        if item["entrega_data"]:
            ws[f"G{i}"] = item["entrega_data"]

        situacao = item["situacao"]

        if situacao in ["Aprovado", "Liberado"]:
            alteracoes += 1
            continue

        nova_versao = item["entrega"] + 1

        if ja_existe(ws, produto, nova_versao, item["osp"]):
            print(" Já existe versão")
            continue

        nova = [ws.cell(row=i, column=col).value for col in range(1, 11)]

        nova[0] = f"{nova_versao}ª Entrega"
        nova[6] = None
        nova[7] = None

        nova_data = adicionar_dias_uteis(data_receb, dias)
        nova[9] = nova_data.strftime("%d/%m/%Y")

        ws.insert_rows(i + 1)

        for col, val in enumerate(nova, start=1):
            ws.cell(row=i + 1, column=col, value=val)

        for col in range(1, 11):
            cel = ws.cell(row=i + 1, column=col)
            cel.fill = amarelo
            cel.font = vermelho

        alteracoes += 1

    wb.save("planilha_atualizada.xlsx")

    print(f"\n Alterações feitas: {alteracoes}")