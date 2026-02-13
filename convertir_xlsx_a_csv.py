import pandas as pd
import os

# ===================== CONFIGURACIÓN =====================
CARPETA_ENTRADA = "entrada_xlsx"
CARPETA_SALIDA = "salida_csv"
SEPARADOR = ";"      # 👈 SEPARADOR CORRECTO
ENCODING = "utf-8"

# ===================== CREAR CARPETAS =====================
os.makedirs(CARPETA_ENTRADA, exist_ok=True)
os.makedirs(CARPETA_SALIDA, exist_ok=True)


def convertir_archivo_xlsx(ruta_xlsx, ruta_csv):
    print(f"📥 Procesando: {ruta_xlsx}")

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

    print(f"✅ Generado: {ruta_csv}\n")


def convertir_lote():
    archivos = [
        f for f in os.listdir(CARPETA_ENTRADA)
        if f.lower().endswith(".xlsx")
    ]

    if not archivos:
        print("⚠️ No hay archivos XLSX en la carpeta de entrada")
        return

    for archivo in archivos:
        nombre_base = os.path.splitext(archivo)[0]

        ruta_xlsx = os.path.join(CARPETA_ENTRADA, archivo)
        ruta_csv = os.path.join(CARPETA_SALIDA, f"{nombre_base}.csv")

        convertir_archivo_xlsx(ruta_xlsx, ruta_csv)

    print("🎉 Conversión por lote finalizada")


# ===================== EJECUCIÓN =====================
if __name__ == "__main__":
    convertir_lote()
