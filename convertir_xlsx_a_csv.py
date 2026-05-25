import pandas as pd
import os
import sys

# ===================== CONFIGURACIÓN =====================
CARPETA_ENTRADA = "entrada_xlsx"
CARPETA_SALIDA = "salida_csv"
SEPARADOR = ";"      # 👈 SEPARADOR CORRECTO
ENCODING = "utf-8"

# ===================== CREAR CARPETAS =====================
os.makedirs(CARPETA_ENTRADA, exist_ok=True)
os.makedirs(CARPETA_SALIDA, exist_ok=True)

def convertir_archivo_xlsx(ruta_xlsx, ruta_csv):
    """Convierte un archivo XLSX a CSV."""
    try:
        # Usamos sys.stdout.write para evitar problemas de encoding con emojis en algunos terminales
        print(f"Procesando: {os.path.basename(ruta_xlsx)}")

        df = pd.read_excel(
            ruta_xlsx,
            sheet_name=0,
            dtype=str
        )

        df.to_csv(
            ruta_csv,
            sep=SEPARADOR,
            index=False,
            encoding=ENCODING,
            lineterminator="\n"
        )

        print(f"Generado: {os.path.basename(ruta_csv)}\n")
        return True
    except Exception as e:
        print(f"Error al procesar {os.path.basename(ruta_xlsx)}: {e}")
        return False

def procesar_carpeta():
    """Busca archivos XLSX en la carpeta de entrada y los convierte."""
    print(f"Buscando archivos en: {os.path.abspath(CARPETA_ENTRADA)}...")
    
    # Listar archivos .xlsx en la carpeta de entrada
    archivos = [f for f in os.listdir(CARPETA_ENTRADA) if f.lower().endswith('.xlsx')]
    
    if not archivos:
        print(f"No se encontraron archivos .xlsx en la carpeta '{CARPETA_ENTRADA}'.")
        print("Por favor, coloque los archivos allí y vuelva a ejecutar el script.")
        return

    print(f"Se han encontrado {len(archivos)} archivos para procesar.\n")

    exitosos = 0
    for nombre_archivo in archivos:
        ruta_xlsx = os.path.join(CARPETA_ENTRADA, nombre_archivo)
        nombre_base = os.path.splitext(nombre_archivo)[0]
        ruta_csv = os.path.join(CARPETA_SALIDA, f"{nombre_base}.csv")

        if convertir_archivo_xlsx(ruta_xlsx, ruta_csv):
            exitosos += 1

    print(f"Finalizado: {exitosos} de {len(archivos)} archivos convertidos con éxito.")
    print(f"Los archivos se guardaron en la carpeta: {os.path.abspath(CARPETA_SALIDA)}")

# ===================== EJECUCIÓN =====================
if __name__ == "__main__":
    procesar_carpeta()
