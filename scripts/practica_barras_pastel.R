# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"; ORO <- "#8a6d1f"
# Un color por región, el mismo en todos los gráficos (consistencia)
COLOR_REGION <- c(Sierra = AZUL, Costa = ORO)
dir.create("figuras", showWarnings = FALSE)


guardar <- function(p, nombre, width = 7, height = 4) {
  ggsave(file.path("figuras", paste0(nombre, ".png")),
         p, width = width, height = height, dpi = 150, bg = "white")
}


# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_diarias.csv en `ventas`
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_diarias.csv", stringsAsFactors = FALSE)
cat("Dimensiones (filas, columnas):", dim(ventas), "\n")   # 280 5

# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
# ---------------------------------------------------------------------------
frec_region <- ventas |>
  count(region) |>
  mutate(prop = round(n / sum(n), 3)) |>
  arrange(desc(n))

# Se cuenta también la región para poder colorear las sucursales
frec_sucursal <- ventas |>
  count(sucursal, region) |>
  mutate(prop = round(n / sum(n), 3)) |>
  arrange(desc(n))

cat("\nFrecuencias por región:\n")
print(frec_region)
cat("Suman:", sum(frec_region$n), "y", sum(frec_region$prop), "\n")
cat("\nFrecuencias por sucursal:\n")
print(frec_sucursal)
cat("Suman:", sum(frec_sucursal$n), "y", sum(frec_sucursal$prop), "\n")

# Verificación: si algo no cierra, el programa se detiene aquí
stopifnot(sum(frec_region$n) == 280, sum(frec_sucursal$n) == 280,
          round(sum(frec_region$prop), 3) == 1,
          round(sum(frec_sucursal$prop), 3) == 1)

# ---------------------------------------------------------------------------
# TODO 3: barras de días por región
# ---------------------------------------------------------------------------
p <- ggplot(frec_region, aes(x = reorder(region, -n), y = n, fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = n), vjust = -0.5) +                  # cifra sobre cada barra
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  scale_y_continuous(limits = c(0, 200)) +                   # escala desde cero
  labs(title = "Días de venta registrados por región",
       x = "Región", y = "Días registrados") +
  theme_minimal()
guardar(p, "barras_dias_region", width = 5, height = 3.2)

# ---------------------------------------------------------------------------
# TODO 4: barras de días por sucursal (horizontales y ordenadas)
# ---------------------------------------------------------------------------
p <- ggplot(frec_sucursal, aes(x = n, y = reorder(sucursal, n), fill = region)) +
  geom_col() +
  geom_text(aes(label = n), hjust = -0.2) +
  scale_fill_manual(values = COLOR_REGION, name = NULL,
                    labels = function(x) paste("Región", x)) +
  scale_x_continuous(limits = c(0, 60)) +                    # escala desde cero
  labs(title = "Días de venta registrados por sucursal",
       x = "Días registrados", y = NULL) +
  theme_minimal() +
  theme(legend.position = "bottom")
guardar(p, "barras_dias_sucursal", width = 5, height = 3.2)

# ---------------------------------------------------------------------------
# TODO 5: volumen por región y por sucursal, y venta media por día
# ---------------------------------------------------------------------------
vol_region <- ventas |>
  group_by(region) |>
  summarise(dias = n(), ventas = sum(ventas), .groups = "drop") |>
  mutate(pct_dias = round(dias / sum(dias) * 100, 1),
         pct_volumen = round(ventas / sum(ventas) * 100, 1),
         media_por_dia = round(ventas / dias, 1)) |>
  arrange(desc(ventas))

vol_sucursal <- ventas |>
  group_by(sucursal, region) |>
  summarise(dias = n(), ventas = sum(ventas), .groups = "drop") |>
  mutate(pct_volumen = round(ventas / sum(ventas) * 100, 1),
         media_por_dia = round(ventas / dias, 1)) |>
  arrange(desc(ventas))

cat("\nDías vs. volumen por región:\n")
print(vol_region)
cat("Total: días", sum(vol_region$dias), "- ventas", sum(vol_region$ventas),
    "- venta media por día", round(sum(vol_region$ventas) / sum(vol_region$dias), 1), "\n")
cat("\nVolumen y venta media por día por sucursal:\n")
print(vol_sucursal)

# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
# ---------------------------------------------------------------------------
# Por región: verticales, ordenadas de mayor a menor
p <- ggplot(vol_region, aes(x = reorder(region, -ventas), y = ventas, fill = region)) +
  geom_col(width = 0.6) +
  geom_text(aes(label = label_comma()(ventas)), vjust = -0.5) +
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  scale_y_continuous(limits = c(0, 300000), labels = label_comma()) +
  labs(title = "Ventas totales por región", x = "Región", y = "Ventas (USD)") +
  theme_minimal()
guardar(p, "barras_volumen_region", width = 5, height = 3.2)

# Por sucursal: horizontales, ordenadas por magnitud
p <- ggplot(vol_sucursal, aes(x = ventas, y = reorder(sucursal, ventas), fill = region)) +
  geom_col() +
  geom_text(aes(label = label_comma()(ventas)), hjust = -0.1) +
  scale_fill_manual(values = COLOR_REGION, name = NULL,
                    labels = function(x) paste("Región", x)) +
  scale_x_continuous(limits = c(0, 160000), breaks = seq(0, 150000, 50000),
                     labels = label_comma()) +
  labs(title = "Ventas totales por sucursal", x = "Ventas (USD)", y = NULL) +
  theme_minimal() +
  theme(legend.position = "bottom")
guardar(p, "barras_volumen_sucursal", width = 5, height = 3.2)

# ---------------------------------------------------------------------------
# TODO 7: pastel de región (2 categorías), proporción de días
# ---------------------------------------------------------------------------
p <- ggplot(frec_region, aes(x = "", y = n, fill = region)) +
  geom_col(width = 1, color = "white") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), color = "white") +
  coord_polar("y", start = 0) +
  scale_fill_manual(values = COLOR_REGION, name = "Región") +
  labs(title = "Proporción de días por región") +
  theme_void()
guardar(p, "pastel_dias_region", width = 5, height = 3.2)

# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (5 categorías), participación por volumen
# ---------------------------------------------------------------------------
pie_sucursal <- vol_sucursal |>
  mutate(prop = ventas / sum(ventas),
         sucursal = factor(sucursal, levels = sucursal))      # conserva el orden por ventas
p <- ggplot(pie_sucursal, aes(x = "", y = ventas, fill = region)) +
  geom_col(aes(group = sucursal), width = 1, color = "white") +
  geom_text(aes(label = paste0(sucursal, "\n", percent(prop, accuracy = 0.1)),
                group = sucursal),
            position = position_stack(vjust = 0.5), color = "white", size = 3) +
  coord_polar("y", start = 0) +
  scale_fill_manual(values = COLOR_REGION, guide = "none") +
  labs(title = "Participación de cada sucursal en las ventas (USD)") +
  theme_void() +
  theme(plot.title = element_text(hjust = 0.5, size = 11))
guardar(p, "pastel_volumen_sucursal", width = 5, height = 3.2)

# ---------------------------------------------------------------------------
# TODO 9: confirma que los 6 gráficos quedaron guardados
# ---------------------------------------------------------------------------
esperadas <- c("barras_dias_region", "barras_dias_sucursal",
               "barras_volumen_region", "barras_volumen_sucursal",
               "pastel_dias_region", "pastel_volumen_sucursal")
faltan <- esperadas[!file.exists(file.path("figuras", paste0(esperadas, ".png")))]
stopifnot(length(faltan) == 0)

cat("Listo: revisa los gráficos en figuras/\n")