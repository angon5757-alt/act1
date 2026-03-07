import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def main():
    service = Service(ChromeDriverManager().install())
    options = Options()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless") # Opcional: para que no se abra la ventana
    
    driver = webdriver.Chrome(service=service, options=options)
    product_data = [] # Inicializar fuera del try para que esté disponible en finally
    
    try:
        driver.get("https://www.mercadolibre.com.mx/c/herramientas#menu=categories")
        time.sleep(5) # Esperar a que cargue la página
        
        # Buscamos los contenedores de los productos
        products = driver.find_elements(By.CSS_SELECTOR, ".poly-card")
        
        if not products:
            print("No se encontraron productos con '.poly-card', intentando con selector alternativo...")
            products = driver.find_elements(By.CSS_SELECTOR, ".ui-search-layout__item")

        print(f"Se encontraron {len(products)} productos.")

        for product in products:
            try:
                # Intentar obtener el título
                try:
                    name_element = product.find_element(By.CSS_SELECTOR, ".poly-component__title")
                except:
                    name_element = product.find_element(By.CSS_SELECTOR, "h2")
                
                name = name_element.text.strip()

                # Intentar obtener el precio
                price = product.find_element(By.CSS_SELECTOR, ".andes-money-amount__fraction").text.strip()

                product_data.append([name, price])
                print(f"Nombre: {name} | Precio: ${price}")
            except Exception:
                continue
    finally:
        driver.quit()
        
        # Crear la tabla y guardar en Excel
        if product_data:
            df = pd.DataFrame(product_data, columns=["Nombre", "Precio"])
            
            # Configuración para mostrar la tabla completa en la terminal
            pd.set_option('display.max_rows', None)
            pd.set_option('display.max_columns', None)
            pd.set_option('display.width', None)
            pd.set_option('display.max_colwidth', None)
            
            print("\n--- TABLA DE PRODUCTOS ---")
            print(df)
            print("-" * 30)
            
            nombre_archivo = "productos_mercadolibre.xlsx"
            df.to_excel(nombre_archivo, index=False)
            print(f"\nDatos guardados exitosamente en '{nombre_archivo}'")
        else:
            print("\nNo se extrajeron datos, no se generó el archivo Excel.")

if __name__ == "__main__":
    main()