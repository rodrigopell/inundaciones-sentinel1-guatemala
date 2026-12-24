# Antecedentes: mapeo de inundaciones con Sentinel-1 en Guatemala

Documento del agente de Antecedentes (24 de diciembre de 2026). Solo se citan fuentes que se abrieron; lo que no se pudo abrir se marca como "sin verificar".

## Caso

Inundaciones en el departamento de Izabal (valle bajo del río Motagua y lago de Izabal) por las tormentas Eta e Iota, noviembre de 2020. Sensor: Sentinel-1 (radar de apertura sintética, banda C, polarizaciones VV y VH), que ve a través de las nubes que cubrían la región durante ambos eventos. Modelo: U-Net entrenada con el conjunto público Sen1Floods11.

## Qué pasó en Guatemala

- Eta e Iota afectaron Guatemala entre el 3 y el 17 de noviembre de 2020; CONRED reportó 16 de 22 departamentos afectados. El desborde del Motagua inundó unos 150 km² en Los Amates, Morales, Puerto Barrios y El Estor, con unas 8,600 personas afectadas directamente según UNITAR (Cruz Roja/IFRC, actualización de 6 meses, MDR43007).
- El 4 de noviembre de 2020, el desborde del Motagua obligó a evacuar 30 familias en Creek Zarco, Morales, y el muelle municipal de Puerto Barrios se inundó (AGN, con datos de CONRED).
- Iota tocó tierra en Nicaragua hacia las 03:40 UTC del 17 de noviembre de 2020 y se disipó sobre El Salvador el 18 de noviembre a las 18:00 UTC. En Guatemala, Puerto Barrios registró 337 mm y Las Vegas 510 mm; INSIVUMEH reportó ríos sobre nivel de inundación en al menos 12 puntos (NHC, informe de Iota, 18 de mayo de 2021).
- La NASA (GPM IMERG) estimó más de 305 mm acumulados por Eta e Iota en muchas partes de Belice, Guatemala y Honduras (1 al 18 de noviembre de 2020).

## Quién ya mapeó estas inundaciones

| Entidad | Tipo | Qué hizo | Zona | Fecha | Enlace |
|---|---|---|---|---|---|
| UNITAR-UNOSAT | ONU | Agua detectada con Sentinel-1 del 18 nov 2020 (18:06 hora local): ~170 km² inundados en ~15,000 km² analizados; ~17,500 personas expuestas. Código TC20201119GTM | Alta Verapaz, Izabal, Zacapa | 19 nov 2020 | [BTAA](https://geo.btaa.org/catalog/83ebbce2-d7de-47ab-8544-b28279a21c08) |
| UNITAR-UNOSAT | ONU | Agua detectada con Sentinel-1 del 23 nov 2020 (05:45 hora local): ~150 km² en ~6,000 km² analizados; ~8,600 personas expuestas | Izabal | nov 2020 | [BTAA](https://geo.btaa.org/catalog/82e3f31c-2f40-4753-bd01-6ec81defb207) |
| Copernicus EMS (Rapid Mapping) | Gobierno (UE) | Activación EMSR482 (Iota), 17 nov 2020; 12 áreas, entre ellas "Motaguan Basin" y "Lake Izabal", con delimitaciones entregadas del 22 al 26 nov 2020 | Guatemala, Honduras, Nicaragua | nov 2020 | [EMSR482](https://mapping.emergency.copernicus.eu/activations/EMSR482) |
| Copernicus EMS (Rapid Mapping) | Gobierno (UE) | Activación EMSR481 (Eta) solo en Honduras (Ulúa, Choluteca, Aguán) | Honduras | 11 nov 2020 | [EMSR481](https://mapping.emergency.copernicus.eu/activations/EMSR481) |
| UN-SPIDER | ONU | Solicitó EMSR481 a pedido de COPECO y CEPREDENAC y distribuyó mapas de inundación en Centroamérica | Centroamérica | nov 2020 | [UN-SPIDER](https://un-spider.org/es/node/12561) |
| NASA DEVELOP (con CRRH, CEPREDENAC y SICA) | Gobierno (EE. UU.) / regional | Mapas históricos de agua superficial 2015-2021 con Sentinel-1, Landsat, Sentinel-2, VIIRS y MODIS usando HYDRAFloods en Google Earth Engine; caso de Eta e Iota | Centroamérica, incluida Guatemala | 18 nov 2021 | [NTRS](https://ntrs.nasa.gov/citations/20210026458) |
| SERVIR (HYDRAFloods) | Programa (NASA/USAID) | Paquete abierto (GPL v3) para mapas de agua superficial; ejemplo con Sentinel-1 y umbral "Edge Otsu" en Earth Engine | Global | v0.1.17, 16 oct 2020 | [PyPI](https://pypi.org/project/hydrafloods/0.1.17/) |
| Copernicus GFM (CEMS, GloFAS) | Gobierno (UE) | Máscaras de inundación casi en tiempo real para cada escena Sentinel-1 IW GRD, con archivo desde 2015; conjunto de tres algoritmos (DLR, LIST, TUW), 20 m | Global | Krullikowski et al. | [arXiv:2304.12488](https://arxiv.org/abs/2304.12488) |
| Cloud to Street | Empresa | Creó y publicó Sen1Floods11 (11 eventos, 446 chips etiquetados a mano) | Global (sin Guatemala) | 2020 | [GitHub](https://github.com/cloudtostreet/Sen1Floods11) |
| IBM y NASA | Investigación / empresa | Prithvi-EO-2.0-300M-TL ajustado con Sen1Floods11, pero usa **Sentinel-2** (6 bandas ópticas), no radar | Global | 2024 | [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11) |

Otros productos de UNOSAT para Guatemala en noviembre de 2020 (lista de GDACS): Petén al 18 nov (~100 km² en ~3,400 km²), Petén y Chiapas al 22 nov (~380 km²) y agua con edificios posiblemente afectados en Izabal al 25 nov con WorldView-3 (~100 km² en ~230 km²). **Para Eta no encontré ningún producto de agua o inundación de UNOSAT ni de Copernicus EMS en Guatemala**: EMSR481 cubrió solo Honduras. Eta se valida solo contra Otsu y con la serie de fechas.

Instituciones nacionales (CONRED, INSIVUMEH, MAGA, SEGEPLAN): aparecen como fuente de reportes de daños y niveles de ríos en las referencias anteriores. No encontré un mapa de inundación satelital publicado por ellas para Izabal en 2020 (búsqueda no exhaustiva). Empresas de radar comercial (por ejemplo ICEYE) y Floodbase (nombre actual de Cloud to Street): sin verificar.

## Productos de referencia para validar

1. **UNOSAT TC20201119GTM**: misma pasada de Sentinel-1 que la escena posterior de este proyecto (S1A, 19 nov 2020 00:06 UTC = 18 nov 18:06 hora local). Es la comparación más directa. El shapefile se descarga a mano desde UNOSAT o HDX y se carga en el cuaderno con `REFERENCIA_VECTOR`.
2. **Copernicus EMS EMSR482**, áreas Motaguan Basin y Lake Izabal: delimitación hecha por analistas; las fechas de imagen no aparecen en la página de la activación.
3. **Copernicus GFM**: el archivo desde 2015 debería incluir noviembre de 2020 (sin verificar para Izabal).
4. **JRC Global Surface Water** (agua permanente) y **ESA WorldCover 2020** (cobertura del suelo) como capas auxiliares, ambos en Microsoft Planetary Computer.

## Qué aporta este proyecto

- Ya existen mapas de agua para Izabal en noviembre de 2020 (UNOSAT, Copernicus EMS) y herramientas abiertas basadas en umbrales (HYDRAFloods, GFM). **El proyecto no descubre una inundación nueva.**
- Lo que agrega: (1) un flujo abierto y reproducible en Google Colab, sin Google Earth Engine ni cuentas de pago, que va de la escena GRD cruda al mapa; (2) un modelo de deep learning (U-Net) evaluado contra un umbral de Otsu en el mismo conjunto de prueba; (3) una serie de cuatro fechas de la misma órbita (antes, Eta, Iota y retiro del agua) con área inundada por cobertura del suelo (cultivos, pastos, zona urbana), que los mapas de emergencia no resumen; (4) comparación píxel a píxel con UNOSAT en la misma pasada, lista en el cuaderno para cuando se consiga su shapefile.
- Limitación conocida de partida: en Sen1Floods11 el umbral de Otsu en VH superó al modelo convolucional entrenado con etiquetas manuales (IoU de agua de inundación 0.285 contra 0.242 en la prueba, y 0.324 contra 0.291 en Bolivia; Bonafilia et al., 2020). Superar a Otsu no está garantizado y el cuaderno reporta ambos.

## Referencias

- AGN (4 nov 2020). Tormenta tropical Eta afecta los departamentos de Izabal, Petén y Alta Verapaz. https://agn.gt/tormenta-tropical-eta-afecta-los-departamentos-de-izabal-peten-y-alta-verapaz/
- Bonafilia, D., Tellman, B., Anderson, T. e Issenberg, E. (2020). Sen1Floods11: a georeferenced dataset to train and test deep learning flood algorithms for Sentinel-1. CVPR Workshops, 210-211. https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html
- Copernicus EMS. EMSR481 y EMSR482. https://mapping.emergency.copernicus.eu/activations/EMSR482
- IFRC (2021). Central America: Hurricanes Eta & Iota, 6-months operation update (MDR43007). https://reliefweb.int/report/guatemala/central-america-hurricanes-eta-iota-6-months-operation-update-mdr43007
- Krullikowski, C. et al. Estimating ensemble likelihoods for the Sentinel-1 based Global Flood Monitoring product of the Copernicus Emergency Management Service. https://arxiv.org/abs/2304.12488
- NASA GPM (20 nov 2020). IMERG sees heavy rainfall in Central America from Eta and Iota. https://gpm.nasa.gov/applications/weather/imerg-sees-heavy-rainfall-central-america-eta-and-iota
- Stewart, S. R. (2021). Tropical Cyclone Report: Hurricane Iota (AL312020). NHC. https://www.nhc.noaa.gov/data/tcr/AL312020_Iota.pdf
- UNITAR-UNOSAT (2020). Satellite detected waters in Alta Verapaz, Izabal and Zacapa departments of Guatemala as of 18 November 2020 (TC20201119GTM). https://geo.btaa.org/catalog/83ebbce2-d7de-47ab-8544-b28279a21c08
- UNITAR-UNOSAT (2020). Satellite detected water in Izabal department of Guatemala as of 23 November 2020. https://geo.btaa.org/catalog/82e3f31c-2f40-4753-bd01-6ec81defb207
- GDACS. Lista de productos UNOSAT para Eta e Iota. https://www.gdacs.org/contentdata/maps/unosat/TC/1000743/content.xml
- UN-SPIDER. UN-SPIDER supports disaster response efforts to Hurricane Eta in Central America. https://un-spider.org/es/node/12561
- Williams, C. et al. (2021). Central America Disasters: Using Earth Observations to Map Flooding. NASA DEVELOP. https://ntrs.nasa.gov/citations/20210026458
