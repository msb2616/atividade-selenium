from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://pt.khanacademy.org/")

try:
    # Pegar título principal
    titulo = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h1"))
    )
    print("Título:", titulo.text)

    # Pegar todos os parágrafos visíveis
    paragrafos = WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.TAG_NAME, "p"))
    )
    print("Conteúdo:")
    for p in paragrafos:
        print("-", p.text)

except Exception as e:
    print("Erro ao extrair:", e)

finally:
    driver.quit()
