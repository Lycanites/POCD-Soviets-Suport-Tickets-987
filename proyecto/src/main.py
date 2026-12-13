"""
Armas y homicidios en el mundo
Proyecto final · Programación para Ciencia de Datos · ESCOM-IPN

Pregunta: ¿los países con más armas tienen más homicidios?

Uso (desde la raíz del repositorio):
    python proyecto/src/main.py
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATOS = BASE / "datos"
RESULTADOS = BASE / "resultados"
FIGURAS = RESULTADOS / "figuras"
FIGURAS.mkdir(parents=True, exist_ok=True)

def main():
    print("Armas y homicidios en el mundo")
    print(f"Datos en: {DATOS}")


if __name__ == "__main__":
    main()