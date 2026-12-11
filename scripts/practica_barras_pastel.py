# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter

AZUL, ORO = "#205080", "#8a6d1f"
# Un color por región, el mismo en todos los gráficos (consistencia)
COLOR_REGION = {"Sierra": AZUL, "Costa": ORO}
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)

# Separador de miles para los ejes de dólares: 266792 -> "266,792"
MILES = FuncFormatter(lambda x, _: f"{x:,.0f}")


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def leyenda_regiones(ax):
    """Leyenda de colores por región, debajo del gráfico."""
    ax.legend(
        handles=[Patch(color=c, label=f"Región {r}") for r, c in COLOR_REGION.items()],
        loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False,
    )


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_diarias.csv")
    print("Dimensiones (filas, columnas):", ventas.shape)  # (280, 5)

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    # ------------------------------------------------------------------
    dias_region = ventas["region"].value_counts()  # ya viene ordenada de mayor a menor
    dias_suc = ventas["sucursal"].value_counts()

    frec_region = pd.DataFrame({
        "absoluta": dias_region,
        "relativa": (dias_region / dias_region.sum()).round(3),
    })
    frec_suc = pd.DataFrame({
        "absoluta": dias_suc,
        "relativa": (dias_suc / dias_suc.sum()).round(3),
    })

    print("\nFrecuencias por región:")
    print(frec_region)
    print("Suman:", frec_region["absoluta"].sum(), "y", frec_region["relativa"].sum())
    print("\nFrecuencias por sucursal:")
    print(frec_suc)
    print("Suman:", frec_suc["absoluta"].sum(), "y", frec_suc["relativa"].sum())

    # Verificación: si algo no cierra, el programa se detiene aquí
    assert frec_region["absoluta"].sum() == 280 and frec_suc["absoluta"].sum() == 280
    assert round(frec_region["relativa"].sum(), 3) == 1.0
    assert round(frec_suc["relativa"].sum(), 3) == 1.0

    # Región a la que pertenece cada sucursal (para colorear las barras)
    region_de = ventas.drop_duplicates("sucursal").set_index("sucursal")["region"]

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 3.2))
    dias_region.plot(kind="bar", color=[COLOR_REGION[r] for r in dias_region.index], ax=ax)
    ax.set_title("Días de venta registrados por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Días registrados")
    ax.set_ylim(0, 200)  # escala desde cero
    ax.tick_params(axis="x", rotation=0)
    for i, valor in enumerate(dias_region):  # cifra sobre cada barra
        ax.text(i, valor + 4, str(valor), ha="center")
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal (horizontales y ordenadas)
    # ------------------------------------------------------------------
    orden = dias_suc.sort_values()  # ascendente: en barh la mayor queda arriba
    fig, ax = plt.subplots(figsize=(5, 3.2))
    orden.plot(kind="barh", color=[COLOR_REGION[region_de[s]] for s in orden.index], ax=ax)
    ax.set_title("Días de venta registrados por sucursal")
    ax.set_xlabel("Días registrados")
    ax.set_ylabel("")
    ax.set_xlim(0, 60)  # escala desde cero
    for i, valor in enumerate(orden):
        ax.text(valor + 0.8, i, str(valor), va="center")
    leyenda_regiones(ax)
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal, y venta media por día
    # ------------------------------------------------------------------
    vol_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    vol_suc = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)

    # Tabla comparativa días vs. volumen (tarea 4)
    comparacion = pd.DataFrame({
        "Días": dias_region,
        "% días": (dias_region / dias_region.sum() * 100).round(1),
        "Ventas (USD)": vol_region,
        "% volumen": (vol_region / vol_region.sum() * 100).round(1),
        "Venta media por día (USD)": (vol_region / dias_region).round(1),
    })
    total = pd.DataFrame({
        "Días": [dias_region.sum()],
        "% días": [100.0],
        "Ventas (USD)": [vol_region.sum()],
        "% volumen": [100.0],
        "Venta media por día (USD)": [round(vol_region.sum() / dias_region.sum(), 1)],
    }, index=["Total"])
    comparacion = pd.concat([comparacion, total])

    print("\nDías vs. volumen por región:")
    print(comparacion.to_string())

    # Volumen y venta media por día de cada sucursal (ordenadas de mayor a menor)
    tabla_suc = pd.DataFrame({"Ventas (USD)": vol_suc})
    tabla_suc["% volumen"] = (vol_suc / vol_suc.sum() * 100).round(1)
    tabla_suc["Venta media por día (USD)"] = (vol_suc / dias_suc).round(1)
    print("\nVolumen y venta media por día por sucursal:")
    print(tabla_suc.to_string())

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    # ------------------------------------------------------------------
    # Por región: verticales, ordenadas de mayor a menor
    fig, ax = plt.subplots(figsize=(5, 3.2))
    vol_region.plot(kind="bar", color=[COLOR_REGION[r] for r in vol_region.index], ax=ax)
    ax.set_title("Ventas totales por región")
    ax.set_xlabel("Región")
    ax.set_ylabel("Ventas (USD)")
    ax.set_ylim(0, 300000)  # escala desde cero
    ax.yaxis.set_major_formatter(MILES)
    ax.tick_params(axis="x", rotation=0)
    for i, valor in enumerate(vol_region):
        ax.text(i, valor + 6000, f"{valor:,.0f}", ha="center")
    guardar(fig, "barras_volumen_region")

    # Por sucursal: horizontales, ordenadas por magnitud
    orden = vol_suc.sort_values()
    fig, ax = plt.subplots(figsize=(5, 3.2))
    orden.plot(kind="barh", color=[COLOR_REGION[region_de[s]] for s in orden.index], ax=ax)
    ax.set_title("Ventas totales por sucursal")
    ax.set_xlabel("Ventas (USD)")
    ax.set_ylabel("")
    ax.set_xlim(0, 160000)  # escala desde cero
    ax.set_xticks([0, 50000, 100000, 150000])  # pocas marcas para que no se encimen
    ax.xaxis.set_major_formatter(MILES)
    for i, valor in enumerate(orden):
        ax.text(valor + 2500, i, f"{valor:,.0f}", va="center")
    leyenda_regiones(ax)
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías), proporción de días
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 3.2))
    _, _, textos = ax.pie(
        dias_region, labels=dias_region.index, autopct="%.1f%%", startangle=90,
        counterclock=False, colors=[COLOR_REGION[r] for r in dias_region.index],
        wedgeprops={"edgecolor": "white"},
    )
    for t in textos:
        t.set_color("white")
    ax.set_title("Proporción de días por región")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías), participación por volumen
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(5, 3.2))
    _, _, textos = ax.pie(
        vol_suc, labels=vol_suc.index, autopct="%.1f%%", startangle=90,
        counterclock=False, colors=[COLOR_REGION[region_de[s]] for s in vol_suc.index],
        wedgeprops={"edgecolor": "white"}, pctdistance=0.75,
    )
    for t in textos:
        t.set_color("white")
    ax.set_title("Participación de cada sucursal en las ventas (USD)")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: confirma que los 6 gráficos quedaron guardados
    # ------------------------------------------------------------------
    esperadas = ["barras_dias_region", "barras_dias_sucursal",
                 "barras_volumen_region", "barras_volumen_sucursal",
                 "pastel_dias_region", "pastel_volumen_sucursal"]
    faltan = [n for n in esperadas if not (SALIDA / f"{n}.png").exists()]
    assert not faltan, f"Faltan figuras: {faltan}"

    print(f"\nListo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
