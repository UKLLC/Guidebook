# Understanding: SPF (Sun Probability Framework) 

>Last modified: 08 Dec 2026

<div style="background-color: rgba(0, 178, 169, 0.3); padding: 5px; border-radius: 5px;"><strong>The Sun Probability Framework (SPF) datasets provide the annual mean cloud probability (%) aggregated to small area geographies across the United Kingdom. </strong></div> 

<br> 

## Introduction

Sunlight exposure shapes human behaviour, health, and wellbeing in profound ways. From mood and physical activity to the price of houses, the presence or absence of sunlight has measurable impacts on daily life. Despite its importance, researchers and policymakers have lacked accessible, high-resolution data on local sunlight conditions. 

Current approaches use regional data sets that are too broad, or sun-angle calculations that can be inaccessible and computationally expensive. The SPF toolkit addresses this gap by translating complex satellite cloud mask data into simple measures of sunlight probability at the geographic scales researchers already work with. 

SPF delivers processed sunlight exposure metrics based on cloud cover data using Sentinel-2 satellite imagery at 20-metre resolution, aggregated to Lower layer Super Output Area (LSOA) boundaries to match the geographic units used throughout UK administrative data. [IMAGO, the Data Service for Imagery](https://data.imago.ac.uk/) have calculated this using cloud mask layers, providing annual measures of sunlight availability that can be directly linked to census data, health records, survey responses, or any georeferenced dataset using standard LSOA codes. 

## Methodology 

Cloud probability is derived from Sentinel-2 Level-2A Bottom-of-Atmosphere (BOA) surface reflectance imagery, Collection 1, accessed via [Google Earth Engine](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_CLOUD_PROBABILITY), covering the period 1 January 2018 to 31 December 2025. Data is processed at 20-metre spatial resolution. To reduce spatial artifacts arising from urban features and algorithmic misclassification at building boundaries as well as temporal gaps between different satellite orbits, a combination of a reflective surfaces correction and a quantile mapping of high-acquisition into low- acquisition pixels was performed. The small area aggregation was performed using exact pixel-area weighting to account for partial pixel-boundary intersections. All processing was conducted by the Imago Team. 

## Caveats: 

- It is important to note that the underlying input data has a spatial resolution of 20-metres, and cloud probability estimates are aggregated to small area boundaries, which vary substantially in geographic area.  

## Limitations: 

- Researchers should consult the [Sentinel-2 Data Quality Report](https://sentinels.copernicus.eu/documents/247904/685211/Sentinel-2-L1C-Data-Quality-Report-September-2020.pdf) for further information on known quality limitations and uncertainties in the source imagery. 


## Useful Syntax 

IMAGO has produced useful syntax that can support with calculating annual change, preparing summary statistics, plotting distributions and exploring the areas with the largest increases and decreases in SPF:  [Training syntax](https://imago-sdruk.github.io/Imago_training/spf_1.html)

IMAGO has also developed a training guide outlining how Sun Probability Framework (SPF) values can be explored and compared across different communities: [Training Guide](https://imago-sdruk.github.io/Imago_training/spf_2.html)

 