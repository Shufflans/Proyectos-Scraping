# Importamos las librerías que vamos a utilizar.

from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as Wait
import time

# Obtenemos el navegador y lo guardamos en la variable drive, que será el manejador.
option = webdriver.ChromeOptions()
option.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
option.add_argument("--headless=new")
option.add_argument("--window-size=1920,1080")
option.add_argument("--disable-gpu")
option.add_argument("--disable-blink-features=AutomationControlled")
driver = Chrome(options=option)
driver.get("https://www.warframe.com/es/prime-resurgence")
print("Accediendo al sitio web...")
time.sleep(2)

driver.find_element(By.CLASS_NAME, "SubNavigationItem-link").click()

warframes = []
warframes_names = driver.find_elements(By.CLASS_NAME, "CurrentGridCell-title")

for w in warframes_names:
    nombre_warframe = w.text
    if nombre_warframe != "" or nombre_warframe != '':
        nombre_limpio = nombre_warframe.replace("\n", " ").capitalize()
        warframes.append(nombre_limpio)
    
print(warframes)


driver.quit()

