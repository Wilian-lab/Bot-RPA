import logging
import os
import time
from datetime import datetime

import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

os.makedirs("logs", exist_ok=True)


logging.getLogger("urllib3").setLevel(logging.ERROR)
logging.basicConfig(    
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        
        logging.StreamHandler(),
        logging.FileHandler(datetime.now().strftime("logs/bot_%Y-%m-%d_%H-%M-%S.log"), encoding="utf-8"),
        
    ],
)

Arquivo = r"E:\Projetos\Bot-RPA\data\clientes_fake_2000_linhas.xlsx"

#  dtype garante que telefone vira string
df = pd.read_excel(Arquivo, dtype={"telefone": str})

df["gosta_automacao"] = df["gosta_automacao"].replace("Maybe", "No")
logging.info(f"Total de clientes: {len(df)}")


def criar_driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    return driver


def limpar_e_preencher(driver, element_id, valor):
    campo = driver.find_element(By.ID, element_id)
    campo.clear()
    campo.send_keys(valor)


def cadastrar_cliente(
    driver,
    nome,
    email,
    telefone,
    password,
    bebida_favorita,
    cor_favorita,
    gosta_automacao,
):

    try:
        alert = driver.switch_to.alert
        alert.accept()
        time.sleep(1)
    except Exception:
        pass
    driver.get("https://practice-automation.com/form-fields/")

    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.ID, "name-input")))

    limpar_e_preencher(driver, "name-input", nome)
    limpar_e_preencher(driver, "email", email)
    limpar_e_preencher(driver, "message", telefone)

    cempo_senha = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    cempo_senha.clear()
    cempo_senha.send_keys(password)

    # prencher os campos Checkbox
    bebidas_map = {
        "water": "drink1",
        "milk": "drink2",
        "coffee": "drink3",
        "wine": "drink4",
        "ctrl-alt-delight": "drink5",
    }
    drink_id = bebidas_map.get(bebida_favorita.lower())
    if drink_id:
        driver.find_element(By.ID, drink_id).click()

    #  Radio button - cor favorita
    cores_map = {
        "red": "color1",
        "blue": "color2",
        "yellow": "color3",
        "green": "color4",
        "#ffcocb": "color5",
    }
    color_id = cores_map.get(cor_favorita.lower())
    if color_id:
        driver.find_element(By.ID, color_id).click()

    #  Dropdown - gosta de automação
    select = Select(driver.find_element(By.ID, "automation"))
    select.select_by_visible_text(gosta_automacao)

    driver.find_element(By.ID, "submit-btn").click()
    logging.info(f" Cadastrado: {nome}")

    time.sleep(1)  # Pequena pausa entre cadastros


def main():
    driver = criar_driver()
    total = len(df)
    sucesso = 0
    erro = 0
    start_time = time.time()

    try:
        for index, linha in df.iterrows():
            nome = linha["nome"]
            email = linha["email"]
            telefone = linha["telefone"]
            password = linha["password"]
            bebida_favorita = linha["bebida_favorita"]
            cor_favorita = linha["cor_favorita"]
            gosta_automacao = linha["gosta_automacao"]

            logging.info(f"[{index + 1}/{total}] Processando: {nome}")

            try:
                cadastrar_cliente(
                    driver,
                    nome,
                    email,
                    telefone,
                    password,
                    bebida_favorita,
                    cor_favorita,
                    gosta_automacao,
                )
                sucesso += 1

            except Exception as e:
                logging.error(f" Erro no cliente {nome}: {e}")
                erro += 1
                continue  # Pula para o próximo se der erro

        logging.info(f"\n Concluído! Sucesso: {sucesso} | Erros: {erro}")

    finally:
        end_time = time.time()

        elapsed_time = end_time - start_time
        processados = sucesso + erro
        logging.info(
            f"Tempo total para cadastrar {processados} clientes: {elapsed_time:.2f} segundos"
        )
        try:
            input("Pressione Enter para fechar...")
        except (EOFError, KeyboardInterrupt):
            pass

        finally:
            logging.info("Fechando o navegador...")
            driver.quit()


if __name__ == "__main__":
    main()
