# utils.py

from datetime import datetime, timedelta
import re


def adicionar_dias_uteis(data, dias, feriados=None):
    if feriados is None:
        feriados = []

    count = 0
    while count < dias:
        data += timedelta(days=1)
        if data.weekday() < 5 and data.date() not in feriados:
            count += 1

    return data


def normalizar(texto):
    if not texto:
        return ""

    texto = texto.lower()
    texto = re.sub(r'[^a-z0-9\s]', '', texto)

    return texto.strip()


def parse_data(data_str):
    try:
        return datetime.strptime(data_str, "%d/%m/%Y")
    except:
        return None


def formatar_data(data):
    if not data:
        return ""
    return data.strftime("%d/%m/%Y")


def extrair_numero(texto):
    if not texto:
        return None

    match = re.search(r"\d+", texto)
    return int(match.group()) if match else None


def limpar_texto(texto):
    if not texto:
        return ""

    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()