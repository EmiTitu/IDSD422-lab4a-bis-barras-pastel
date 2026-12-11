## Práctica 4a-bis: Barras y pastel — Reporte para gerencia

Asignatura IDSD422 — Estadística y Programación para Ciencia de Datos I

|                    |                                                                                                                          |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------ |
| Estudiante         | Tituaña Pulupa Emily Pauleth — usuario de GitHub: EmiTitu                                                                |
| Período académico  | 2026-B                                                                                                                   |
| Fecha de entrega   | 10/12/2026                                                                                                               |
| Repositorio (fork) | [https://github.com/EmiTitu/IDSD422-lab4a-bis-barras-pastel](https://github.com/EmiTitu/IDSD422-lab4a-bis-barras-pastel) |

## Resumen ejecutivo

Se comparó la región utilizando dos bases distintas: días registrados (280 registros, 5 sucursales × 56 días, del 28/09 al 22/11/2026) y dólares vendidos (514,576 USD en total). Sierra concentra más días (168, el 60 %) porque tiene tres sucursales frente a las dos de Costa, pero Costa vende más por día: 2,212.4 USD frente a 1,588.0 USD. Los días miden la cobertura de los datos, no el desempeño de las ventas. Para decidir dónde reforzar inventario o promociones conviene comparar la venta media por día.

## 1. Tablas de frecuencia

Por región

| Región    | Frecuencia absoluta | Frecuencia relativa |
| --------- | ------------------- | ------------------- |
| Sierra    | 168                 | 0.600               |
| Costa     | 112                 | 0.400               |
| **Total** | 280                 | 1.000               |

Por sucursal

| Sucursal         | Frecuencia absoluta | Frecuencia relativa |
| ---------------- | ------------------- | ------------------- |
| Quito Norte      | 56                  | 0.200               |
| Quito Sur        | 56                  | 0.200               |
| Cuenca           | 56                  | 0.200               |
| Guayaquil Centro | 56                  | 0.200               |
| Guayaquil Norte  | 56                  | 0.200               |
| **Total**        | 280                 | 1.000               |

Verificado: las absolutas suman 280 y las relativas 1.0. La frecuencia de días mide cuántos registros diarios hay de cada región o sucursal, es decir, la cobertura de los datos. No mide cuánto se vendió: un día cuenta igual si se vende poco o mucho.

## 2. Barras de días

<table>
<tr>
<td align="center"><img src="figuras/barras_dias_region.png" width="340"><br><sub>Figura 1. Días de venta registrados por región.</sub></td>
<td align="center"><img src="figuras/barras_dias_sucursal.png" width="340"><br><sub>Figura 2. Días de venta registrados por sucursal.</sub></td>
</tr>
</table>

Figura 1 (base: días). Sierra tiene 168 días y Costa 112, es decir, Sierra acumula 56 días más (1.5 veces). El gráfico lleva título que dice qué se muestra, el eje con su unidad (Días registrados) y la escala desde cero (0 a 200).

Figura 2 (base: días). Las cinco sucursales tienen exactamente 56 días, así que la cobertura es pareja y las barras horizontales, ordenadas por magnitud, quedan empatadas (escala 0 a 60). La diferencia entre regiones no viene de que una sucursal tenga más días, sino de que Sierra tiene tres sucursales (Quito Norte, Quito Sur y Cuenca) y Costa dos (Guayaquil Centro y Guayaquil Norte): 3 × 56 = 168 y 2 × 56 = 112.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día (USD) |
| ------ | ---- | ------ | ------------ | --------- | ------------------------- |
| Sierra | 168  | 60.0 % | 266,792      | 51.8 %    | 1,588.0                   |
| Costa  | 112  | 40.0 % | 247,784      | 48.2 %    | 2,212.4                   |
| Total  | 280  | 100 %  | 514,576      | 100 %     | 1,837.8                   |

La región con más días es Sierra (168 días, 60 %; base: días). La que vende más por día es Costa: 2,212.4 USD frente a 1,588.0 USD de Sierra (base: dólares por día), 624.4 USD más por día, un 39.3 % más. La respuesta no coincide porque contar días mide cuántos registros hay, y Sierra tiene tres sucursales contra dos de Costa; el volumen mide lo vendido, y Costa aporta solo el 40 % de los días pero el 48.2 % de las ventas.

## 4. Barras de volumen

<table>
<tr>
<td align="center"><img src="figuras/barras_volumen_region.png" width="340"><br><sub>Figura 3. Ventas totales por región.</sub></td>
<td align="center"><img src="figuras/barras_volumen_sucursal.png" width="340"><br><sub>Figura 4. Ventas totales por sucursal.</sub></td>
</tr>
</table>

Figura 3 (base: dólares). Sierra vende 266,792 USD (51.8 %) y Costa 247,784 USD (48.2 %): Sierra supera a Costa por solo 19,008 USD (7.7 %), aunque tiene un 50 % más de días. Las barras van ordenadas de mayor a menor, con el eje en dólares (Ventas (USD)), separador de miles y escala desde cero.

Figura 4 (base: dólares). Las dos sucursales que más venden son las de Costa: Guayaquil Centro (130,917 USD, 25.4 %) y Guayaquil Norte (116,867 USD, 22.7 %); la que menos vende es Cuenca (72,471 USD, 14.1 %), y Guayaquil Centro vende 1.8 veces lo que Cuenca. Las barras son horizontales porque los nombres son largos y están ordenadas porque el mensaje es quién vende más. Como todas tienen 56 días, este orden es también el de la venta media por día.

## 5. Pasteles

<table>
<tr>
<td align="center"><img src="figuras/pastel_dias_region.png" width="340"><br><sub>Figura 5. Proporción de días por región.</sub></td>
<td align="center"><img src="figuras/pastel_volumen_sucursal.png" width="340"><br><sub>Figura 6. Participación de cada sucursal en las ventas (USD).</sub></td>
</tr>
</table>

Pastel por región (Figura 5, base: días). Con solo dos categorías se lee bien: 60.0 % Sierra y 40.0 % Costa. Aun así no aporta nada nuevo frente a la Figura 1: es el mismo dato en otro formato, y las barras además muestran las cifras absolutas (168 y 112) sobre una base común.

Pastel por sucursal (Figura 6, base: dólares). Con cinco categorías no permite comparar bien: las porciones son parecidas (25.4 %, 22.7 %, 21.1 %, 16.7 % y 14.1 %) y el ojo compara mal ángulos y áreas, de modo que la porción mayor apenas se distingue de la segunda (2.7 puntos de diferencia). En su lugar usaría barras horizontales ordenadas, como la Figura 4, donde el largo sobre una base común permite comparar de inmediato.

## 6. Interpretación para gerencia

Por día de venta, la región que más vende es Costa: 2,212.4 USD por día frente a 1,588.0 USD de Sierra (base: dólares por día), un 39.3 % más. No coincide con la región que tiene más días (Sierra: 168 contra 112; base: días) porque Sierra tiene tres sucursales y Costa dos, y los días solo cuentan cuántos registros hay, no cuánto se vendió. Gerencia no debería leer los días como desempeño: para decidir dónde reforzar inventario o promociones debe comparar la venta media por día. Con 5 sucursales y 8 semanas, esto describe el período analizado y no proyecta.

## 7. Declaración de uso de IA:

Usé Claude como apoyo para armar los scripts y un borrador de este informe; ejecuté el código, revisé las cifras contra mis resultados y puedo explicar cada parte.
