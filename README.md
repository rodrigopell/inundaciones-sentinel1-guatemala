# Inundaciones de Eta e Iota en el valle bajo del Motagua con Sentinel-1 y U-Net

Mapeo a 10 m de las áreas inundadas por las tormentas **Eta** e **Iota** (noviembre de 2020) en el valle bajo del río
Motagua, Izabal, Guatemala, con radar **Sentinel-1** y una red **U-Net** entrenada con el conjunto público
**Sen1Floods11**. Todo corre en Google Colab con GPU T4 y datos abiertos, sin Google Earth Engine.

**Autor:** Rodrigo Pellecer, Ingeniero Ambiental (Universidad Anáhuac Cancún).

![Áreas inundadas por Eta, Iota y en el retiro del agua según la U-Net y Otsu, sobre Sentinel-1 VH](outputs/figuras/05_mapa_inundacion.png)

*Cian: inundado según la U-Net; naranja: según Otsu; azul: agua permanente (JRC). Fechas en UTC (hora local: 6, 18 y
30 de noviembre de 2020). En esta corrida no se cargó referencia, así que no hay contorno rojo.*

## Objetivos

1. Entrenar y evaluar una U-Net con Sen1Floods11 y compararla con el umbral de Otsu en VH, el método clásico para agua
   en radar.
2. Mapear el agua nueva en el valle del Motagua después de Eta (6 nov 2020) y de Iota (18 nov 2020), y su retiro
   (30 nov 2020), frente a una escena previa (25 oct 2020).
3. Estimar las hectáreas inundadas por evento y por cobertura del suelo (cultivos, pastos, zona urbana, humedales).
4. Comparar el mapa de Iota con el de UNOSAT hecho con la misma pasada del satélite.

## Por qué este caso

Eta e Iota afectaron Guatemala entre el 3 y el 17 de noviembre de 2020. El desborde del Motagua inundó unos 150 km²
en Los Amates, Morales, Puerto Barrios y El Estor (IFRC, con datos de UNITAR). Puerto Barrios registró 337 mm durante
Iota (NHC). El radar ve a través de las nubes que cubrieron la región durante ambos eventos. Detalle y fuentes en
[`docs/antecedentes.md`](docs/antecedentes.md).

## Qué aporta

UNOSAT y Copernicus EMS ya mapearon el agua de Iota en Izabal, y existen herramientas abiertas basadas en umbrales
(HYDRAFloods, Copernicus GFM). Este proyecto no descubre una inundación nueva; agrega:

- un flujo abierto en Colab que va de la escena GRD sin procesar al mapa, sin Earth Engine ni cuentas de pago;
- una U-Net evaluada contra Otsu con las mismas métricas;
- una serie de la misma órbita (antes, Eta, Iota y retiro del agua) con hectáreas por cobertura del suelo;
- la comparación con UNOSAT en la misma pasada del satélite.

## Área de estudio

Rectángulo de unos 3,300 km² (longitud −89.05 a −88.40, latitud 15.35 a 15.78) que cubre Morales, Puerto Barrios, el
valle bajo del Motagua y el extremo este del lago de Izabal. Archivo: `data/aoi_valle_motagua.geojson`. Proyección de
trabajo: UTM 15 N (EPSG:32615), estándar del portafolio; para Izabal la zona 16 sería más exacta (diferencia de área
menor a 0.5 %).

## Datos

| Dato | Producto | Acceso |
|---|---|---|
| Entrenamiento | Sen1Floods11 v1.1, 446 chips etiquetados a mano (512 × 512, 10 m, VV y VH en dB) | Bucket público de Google Cloud `sen1floods11` |
| Radar del evento | Sentinel-1 GRD (IW, VV + VH) | STAC de Microsoft Planetary Computer, `sentinel-1-grd`, sin cuenta |
| Cobertura del suelo | ESA WorldCover 2020 v100, tesela N15W090 | Planetary Computer, `esa-worldcover` |
| Agua permanente | JRC Global Surface Water 1984-2020, ocurrencia | Planetary Computer, `jrc-gsw` |
| Pendiente | Copernicus DEM GLO-30 | Planetary Computer, `cop-dem-glo-30` |
| Referencia (opcional) | UNOSAT TC20201119GTM (Sentinel-1, 18 nov 2020) | Descarga manual; ver abajo |

### Escenas Sentinel-1 (verificadas en el catálogo el 24 de diciembre de 2026)

Sentinel-1A, órbita relativa 63, paso ascendente; dos marcos por fecha que el cuaderno une. La fecha UTC es la del
catálogo; la hora local es 18:06 del día anterior.

| Uso | Hora local | Fecha UTC | Marcos (ID STAC) |
|---|---|---|---|
| Previa | 25 oct 2020 | 2020-10-26 | `S1A_IW_GRDH_1SDV_20201026T000615_20201026T000640_034960_0413C6`, `..._20201026T000640_20201026T000705_034960_0413C6` |
| Eta | 6 nov 2020 | 2020-11-07 | `S1A_IW_GRDH_1SDV_20201107T000614_20201107T000639_035135_0419C8`, `..._20201107T000639_20201107T000704_035135_0419C8` |
| Iota | 18 nov 2020 | 2020-11-19 | `S1A_IW_GRDH_1SDV_20201119T000614_20201119T000639_035310_041FE9`, `..._20201119T000639_20201119T000704_035310_041FE9` |
| Retiro | 30 nov 2020 | 2020-12-01 | `S1A_IW_GRDH_1SDV_20201201T000614_20201201T000639_035485_0425F4`, `..._20201201T000639_20201201T000704_035485_0425F4` |

La pasada de Iota es la misma que usó UNOSAT para su producto TC20201119GTM. Lista completa en
`data/escenas_sentinel1_izabal_2020.csv`; `scripts/verificar_escenas.py` comprueba que siguen en el catálogo.

## Método

1. **Sen1Floods11:** divisiones oficiales (entrenamiento 252, validación 89, prueba 90 chips) y Bolivia (15 chips),
   un evento que el modelo no ve. Entradas: VV, VH y VV − VH en dB, normalizadas.
2. **Sentinel-1 GRD:** recorte del área en geometría de radar, calibración a sigma0 con la tabla de ESA, resta del ruido
   térmico, georreferencia con los puntos de control de la escena (sin modelo de elevación) y paso a dB, para parecerse
   al procesamiento de Google Earth Engine con el que se hizo Sen1Floods11.
3. **Referencia:** umbral de Otsu en VH por imagen.
4. **U-Net** con codificador ResNet-34 preentrenado en ImageNet, entropía cruzada + Dice, precisión mixta, recortes de
   256 × 256 con giros, 60 épocas; checkpoints en Drive y reanudación.
5. **Inundado** = agua en la fecha del evento que no era agua en la escena previa, fuera del agua permanente (JRC ≥ 80 %)
   y de pendientes mayores de 5°, en manchas de 0.2 ha o más.
6. **Aplicación:** hectáreas por evento y por clase de WorldCover 2020; GeoTIFF y GeoJSON para QGIS.

## Resultados (corrida del 24 de diciembre de 2026 en Google Colab)

U-Net con ResNet-34, 60 épocas; mejor checkpoint en la época 43 (IoU de agua en validación 0.663). Umbral de probabilidad
0.5. Escenas Sentinel-1 GRD de Planetary Computer, las ocho listadas arriba.

### Sen1Floods11: U-Net contra Otsu

| Conjunto | Modelo | Exactitud global | Kappa | mIoU | IoU agua | F1 agua | IoU no agua | Píxeles de agua |
|---|---|---|---|---|---|---|---|---|
| Prueba (90 chips) | **U-Net** | **0.955** | **0.791** | **0.820** | **0.690** | **0.816** | 0.950 | 2,515,008 |
| Prueba (90 chips) | Otsu VH | 0.702 | 0.236 | 0.452 | 0.231 | 0.376 | 0.673 | 2,515,008 |
| Bolivia (15 chips) | **U-Net** | **0.946** | **0.798** | **0.824** | **0.710** | **0.831** | 0.937 | 451,901 |
| Bolivia (15 chips) | Otsu VH | 0.779 | 0.433 | 0.564 | 0.385 | 0.556 | 0.744 | 451,901 |

En Bolivia, el evento que el modelo no vio, la U-Net detecta el 83 % de los píxeles de agua (377,123 de 451,901) y marca
como agua el 3 % de los píxeles secos (79,034 de 2,372,533). Matrices completas en `outputs/tablas/matriz_confusion_*.csv`
y figura `outputs/figuras/03_matriz_confusion_iou.png`.

### Valle del Motagua: hectáreas inundadas

Área válida analizada: 347,704 ha (el rectángulo en UTM 15 N que contiene el área de interés).

| Evento | Escena (hora local) | U-Net (ha) | Otsu (ha) | Agua total U-Net (ha) | Umbral Otsu VH |
|---|---|---|---|---|---|
| Eta | 6 nov 2020 | **23,259.4** | 12,795.9 | 66,671.6 | −22.38 dB |
| Iota | 18 nov 2020 | **19,272.9** | 12,298.3 | 59,766.4 | −20.90 dB |
| Retiro | 30 nov 2020 | **7,793.7** | 3,175.5 | 51,396.6 | −22.87 dB |

"Inundado" excluye el agua de la escena previa, el agua permanente (JRC ≥ 80 %) y las pendientes de más de 5°; "agua
total" es todo lo que la U-Net marca como agua en esa fecha.

### Por cobertura del suelo (U-Net, ESA WorldCover 2020)

| Clase | Eta (ha) | Iota (ha) | Retiro (ha) | % de la clase inundado en Iota |
|---|---|---|---|---|
| Pastizal | 16,506.8 | 13,569.2 | 5,425.4 | 12.60 |
| Árboles | 3,558.3 | 2,902.1 | 809.9 | 1.44 |
| Cultivos | 2,438.6 | 2,127.9 | 1,217.2 | 39.82 |
| Agua permanente (WorldCover) | 416.7 | 373.1 | 139.2 | 1.45 |
| Humedal herbáceo | 202.5 | 165.1 | 150.8 | 13.71 |
| Suelo desnudo | 54.6 | 53.7 | 26.7 | 5.38 |
| Urbano | 45.9 | 44.4 | 14.2 | 2.00 |
| Arbustos | 36.0 | 37.6 | 10.2 | 1.88 |

Tabla completa con Otsu en `outputs/tablas/area_inundada_por_cobertura.csv`.

### Interpretación

- La U-Net supera a Otsu en todas las métricas, también en Bolivia (IoU de agua 0.710 contra 0.385), así que la mejora
  no depende de haber visto el evento. Otsu por chip falla sobre todo en chips con poca agua, donde el histograma no es
  bimodal.
- En el Motagua, el agua nueva se concentra en la planicie del río y en las tierras bajas del extremo noreste, hacia la
  costa; las sierras a ambos lados quedan casi sin marcas. Eta dejó más área inundada que Iota (23,259 contra 19,273 ha), y el 30 de noviembre todavía quedaban 7,794 ha.
- Los pastizales concentran el 70 % de lo inundado en Iota. Los cultivos suman menos hectáreas, pero el 39.8 % de los
  cultivos del área quedó bajo el agua: son la cobertura más expuesta del valle.
- Otsu da entre el 41 % y el 64 % del área de la U-Net en cada fecha.
- UNOSAT reportó unos 170 km² de agua en unos 15,000 km² de Alta Verapaz, Izabal y Zacapa con la misma pasada de Iota. La
  U-Net marca 193 km² solo en esta área de 3,477 km². Las cifras no se pueden comparar directamente (distinta área y
  posiblemente distinta definición de agua), pero indican que este mapa puede estar marcando de más o que el de UNOSAT es
  más conservador. La comparación píxel a píxel queda pendiente de conseguir su shapefile.

## Limitaciones

- Sen1Floods11 no tiene eventos de Centroamérica, y los chips de prueba son de los mismos eventos que los de
  entrenamiento; Bolivia es la única prueba independiente.
- En el artículo de Sen1Floods11, Otsu en VH superó a la red convolucional entrenada con etiquetas manuales (IoU de agua
  de inundación 0.285 contra 0.242). El cuaderno reporta ambos.
- El radar subestima el agua bajo vegetación densa y en zonas urbanas; la sombra de radar en laderas puede parecer agua
  (por eso el filtro de pendiente).
- Georreferencia sin modelo de elevación: adecuada en las tierras bajas del valle, con desplazamientos en las sierras.
- Las escenas del catálogo `sentinel-1-rtc` (ya corregidas por relieve) piden cuenta de Planetary Computer; el cuaderno
  las usa solo si se da la clave (`FUENTE_S1 = "rtc"`).
- No hay validación de campo ni comparación píxel a píxel con UNOSAT en esta corrida. Para Eta no se encontró producto
  de referencia en Guatemala (Copernicus EMS EMSR481 cubrió solo Honduras).
- Pastizal húmedo o recién anegado y algunos cultivos pueden tener retrodispersión baja parecida al agua; parte de las
  hectáreas en pastizal podría ser suelo saturado y no lámina de agua.
- La curva de validación oscila entre épocas (IoU de 0.434 a 0.663); el checkpoint elegido es el mejor en validación, no
  un promedio.
- El área analizada es el rectángulo en UTM 15 N que contiene el área de interés (347,704 ha), un poco mayor que el
  rectángulo en grados (unos 3,300 km²).

## Cómo correrlo en Colab

1. Abre [Google Colab](https://colab.research.google.com), ve a **Archivo > Subir cuaderno** y sube
   `notebooks/01_inundaciones_sentinel1_guatemala.ipynb`.
2. **Entorno de ejecución > Cambiar tipo de entorno de ejecución > GPU T4**.
3. Cambia valores solo en la sección 0 (área, fechas, filtros, épocas). Por defecto corre el caso del Motagua.
4. **Entorno de ejecución > Ejecutar todas** y acepta montar Google Drive. Todo se guarda en `MyDrive/inundaciones_s1`.
5. Si la sesión se reinicia, vuelve a correr todo: no se repiten descargas ni épocas ya entrenadas.
6. Al final se descarga `resultados_inundaciones_<área>.zip` con `outputs/figuras` y `outputs/tablas`.

**Referencia UNOSAT (opcional):** el producto TC20201119GTM está registrado en el
[geoportal BTAA](https://geo.btaa.org/catalog/83ebbce2-d7de-47ab-8544-b28279a21c08). Si consigues su shapefile, súbelo a
`MyDrive/inundaciones_s1/referencias/` y pon su ruta en `REFERENCIAS["iota"]`.

**Otra área o fecha:** cambia `AOI_BBOX` (o `AOI_GEOJSON`), `FECHA_PREVIA` y `FECHAS_EVENTOS`, y deja `ESCENAS_FIJAS = {}`
para que el cuaderno busque las escenas de la órbita `ORBITA_RELATIVA`.

## Estructura del repositorio

```
inundaciones-sentinel1-guatemala/
├── README.md
├── requirements.txt
├── .gitignore
├── docs/antecedentes.md
├── notebooks/01_inundaciones_sentinel1_guatemala.ipynb
├── data/aoi_valle_motagua.geojson
├── data/escenas_sentinel1_izabal_2020.csv
├── data/capas_auxiliares.csv
├── scripts/verificar_escenas.py
└── outputs/
    ├── figuras/   01 a 06 (ejemplos, curvas, matriz de confusión, radar, mapa, área por cobertura)
    └── tablas/    métricas, matrices de confusión, áreas, escenas usadas, historial y resumen.json
```

## Qué se probó y qué no

- **Corrido en Google Colab (24 dic 2026):** entrenamiento completo con Sen1Floods11 y aplicación al valle del
  Motagua con las ocho escenas GRD reales; resultados arriba.
- **Probado antes (CPU, sin GPU, 24 dic 2026):** el cuaderno completo con 24 chips reales de Sen1Floods11 y escenas GRD
  sintéticas (geometría de radar con puntos de control y XML de calibración y ruido en formato ESA): descarga y caché,
  calibración, ruido térmico, georreferencia, unión de marcos, capas auxiliares, entrenamiento de 2 épocas, reanudación,
  evaluación, mapas, comparación con una referencia, tablas y zip.
- **No probado:** la fuente `rtc` (requiere clave de Planetary Computer) y la comparación con un shapefile real de UNOSAT.

## Referencias

- Bonafilia, D., Tellman, B., Anderson, T. e Issenberg, E. (2020). Sen1Floods11: a georeferenced dataset to train and
  test deep learning flood algorithms for Sentinel-1. CVPR Workshops, 210-211.
- Ronneberger, O., Fischer, P. y Brox, T. (2015). U-Net: Convolutional networks for biomedical image segmentation.
  MICCAI.
- Otsu, N. (1979). A threshold selection method from gray-level histograms. IEEE Transactions on Systems, Man, and
  Cybernetics, 9(1), 62-66.
- Zanaga, D. et al. (2021). ESA WorldCover 10 m 2020 v100. doi:10.5281/zenodo.5571936.
- Pekel, J.-F., Cottam, A., Gorelick, N. y Belward, A. S. (2016). High-resolution mapping of global surface water and its
  long-term changes. Nature, 540, 418-422.
- ESA. Sentinel-1 GRD (Copernicus); Copernicus DEM GLO-30. Acceso por Microsoft Planetary Computer.
- UNITAR-UNOSAT (2020). Satellite detected waters in Alta Verapaz, Izabal and Zacapa departments of Guatemala as of
  18 November 2020 (TC20201119GTM).
- Stewart, S. R. (2021). Tropical Cyclone Report: Hurricane Iota (AL312020). National Hurricane Center.
