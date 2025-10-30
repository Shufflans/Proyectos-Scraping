# Importamos las librerías que vamos a utilizar.

from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as Wait
import time


def ordenar_Armas(armasC):
    palabras = armasC.split()
    tipo_arma = " ".join(palabras[3:]).lower()
    if "primaria" == tipo_arma:
        return 1
    elif "secundaria" in tipo_arma:
        return 2
    elif "cuerpo" in tipo_arma:
        return 3
    else:
        return 4

def ordenar_acc(accC):
    palabras = accC.split()
    tipo_arma = " ".join(palabras[3:]).lower()
    if "armadura" in tipo_arma:
        return 1
    elif "efímero" in tipo_arma:
        return 2
    elif "decoracion" in tipo_arma:
        return 3
    else:
        return 4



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
    
nombre_warframes = []
nombre_armas = []
nombre_syandana = []
nombre_estatuas = []


for nw in warframes:
    nws = nw.split()
    if  nws[2]== "warframe":
        nombre_warframes.append(nw)
        
for na in warframes:
    nas = na.split()
    if  nas[2] == "arma":
        nombre_armas.append(na)

for ns in warframes:
    nss = ns.split()
    if nss[2] == "prime":
        nombre_syandana.append(ns)

for ne in warframes:
    nes = ne.split()
    if nes[2] == "estatua":
        nombre_estatuas.append(ne)        


contador = 1
print(" ------- Warframe Resurgimiento Prime ------- ") 
print("==============================================")
print("WARFRAMES")
for warf in nombre_warframes:
    warfCortado = warf.strip().replace("warframe", "")
    print(f"{contador}.- {warfCortado} || Warframe.")
    contador += 1
contador = 1
nombre_armas.sort(key=ordenar_Armas)
print("==============================================")
print("ARMAS")
for armas in nombre_armas:
    armaCortada = armas.split()
    armaCompleta = armaCortada[:2]
    armaComplementada = armaCortada [3:]
    armaCompletaF = " ".join(armaCompleta)
    nombreArmaC = " ".join(armaComplementada)
    print(f"{contador}.- {armaCompletaF} || Arma {nombreArmaC.capitalize()}.")
    contador += 1
contador = 1
nombre_syandana.sort(key=ordenar_acc)
print("==============================================")
print("ACCESORIOS")
for acc in nombre_syandana:
    accCortado = acc.split()
    accFinal = accCortado[:3]
    accComplentado = accCortado[3:]
    accComplentadoF = " ".join(accComplentado)
    accJunto = " ".join(accFinal)
    print(f"{contador}.- {accJunto} || {accComplentadoF.capitalize()}")
    contador += 1
print("==============================================")
print("ESTATUAS")
for est in nombre_estatuas:
    estCortada = est.split()
    estMostrar = estCortada[:3]
    estMostrarJ = " ".join(estMostrar)
    nombreEst = estCortada[2]
    print(f"{contador}.- {estMostrarJ} || {nombreEst.capitalize()}")
    contador += 1
print("==============================================")
    




driver.quit()