from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re
from utils import parse_data

driver_global = None

def iniciar_driver(url):
    global driver_global
    driver_global = webdriver.Chrome()
    driver_global.get(url)

def extrair_data(texto):
    match = re.search(r"\d{2}/\d{2}/\d{4}", texto)
    return match.group() if match else None

def extrair_entrega(texto):
    match = re.search(r"(\d+)ª Entrega", texto)
    return int(match.group(1)) if match else 1

def extrair_produto(osp):
    if not osp:
        return ""
    letra = osp.split("-")[-1]
    return f"Produto {letra}"

def coletar_dados(config):
    global driver_global
    driver = driver_global

    if not driver:
        print(" Driver não iniciado.")
        return []

    data_inicio = parse_data(config["data_inicio"])

    time.sleep(5)

    dados = []

    linhas = driver.find_elements(By.CSS_SELECTOR, "div[role='row']")

    for linha in linhas:
        try:
            texto = linha.text

            if config["codigo"] not in texto:
                continue

            data_str = extrair_data(texto)
            data_obj = parse_data(data_str)

            if not data_obj:
                continue

            #  FILTRO POR DATA
            if data_inicio and data_obj <= data_inicio:
                continue

            linha.click()
            time.sleep(2)

            detalhes = driver.find_element(By.CSS_SELECTOR, "div[role='dialog']").text

            match_osp = re.search(r"OSP\.\d+-\w", detalhes)
            if not match_osp:
                continue

            osp = match_osp.group()
            produto = extrair_produto(osp)

            tipo = "HID" if "HID" in detalhes else "ORÇ" if "ORC" in detalhes or "ORÇ" in detalhes else "OUTRO"

            if "A Revisar" in detalhes:
                situacao = "A Revisar"
            elif "Aprovado" in detalhes:
                situacao = "Aprovado"
            elif "Liberado" in detalhes:
                situacao = "Liberado"
            else:
                situacao = "Outro"

            item = {
                "osp": osp,
                "produto": produto,
                "tipo": tipo,
                "entrega": extrair_entrega(detalhes),
                "data": data_str,
                "data_obj": data_obj,
                "entrega_data": extrair_data(detalhes),
                "situacao": situacao
            }

            print(" Coletado:", item)
            dados.append(item)

        except Exception as e:
            print(" Erro item:", e)
            continue

    driver.quit()

    #  ORDENAÇÃO CORRETA
    dados.sort(key=lambda x: x["data_obj"])

    print("\n Ordem final (antigo → novo):")
    for d in dados:
        print(d["osp"], d["data"])

    return dados