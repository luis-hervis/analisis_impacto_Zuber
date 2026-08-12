# Análisis de Impacto y Preferencias de Pasajeros - Zuber (Chicago) 🚕 🌧️

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Manipulation-150458.svg)](https://pandas.pydata.org/)
[![SQL](https://img.shields.io/badge/SQL-Data_Extraction-orange.svg)]()
[![TripleTen](https://img.shields.io/badge/Bootcamp-TripleTen-success.svg)]()

## 📌 Descripción del Proyecto
Este proyecto forma parte del Sprint 8 del programa de Ciencia de Datos de TripleTen. El objetivo principal es analizar los datos de la empresa de viajes compartidos **Zuber** en la ciudad de Chicago durante noviembre de 2017. A través de este análisis, buscamos comprender las preferencias de los pasajeros, identificar las empresas líderes del sector, mapear los destinos más populares y, finalmente, probar una hipótesis estadística sobre cómo las condiciones climáticas (específicamente la lluvia) impactan la duración de los viajes hacia el Aeropuerto Internacional O'Hare.

## 🎯 Objetivos
1. **Extracción de Datos:** Obtener datos meteorológicos de Chicago mediante técnicas de *Web Scraping*.
2. **Análisis Exploratorio (SQL):** Consultar y consolidar bases de datos relacionales para obtener volúmenes de viajes por compañía y barrio de destino.
3. **Análisis Exploratorio (Python):** Visualizar e identificar patrones de mercado utilizando librerías de análisis de datos.
4. **Prueba de Hipótesis:** Determinar estadísticamente si el clima adverso en los días sábados altera significativamente la duración de los viajes del centro de la ciudad (Loop) al aeropuerto.

## 🛠️ Tecnologías y Herramientas Utilizadas
* **Lenguajes:** Python, SQL (PostgreSQL)
* **Recolección de Datos:** `requests`, `BeautifulSoup` (Web Scraping)
* **Manipulación y Análisis de Datos:** `pandas`
* **Visualización:** `matplotlib`, `seaborn`
* **Análisis Estadístico:** `scipy.stats` (Prueba t de Student)
* **Entorno:** Jupyter Notebook / Entorno macOS

## 📂 Metodología y Estructura
El proyecto se desarrolla en las siguientes fases:
1. **Paso 1:** Código de *Web Scraping* para parsear el HTML de una web climática y transformarlo en un DataFrame.
2. **Pasos 2 y 3:** Consultas SQL (`JOIN`, `CASE`, `EXTRACT`) para estructurar los datos desde la base de datos de Zuber. *(Los resultados de estas consultas se exportaron a archivos CSV para el análisis en Python).*
3. **Paso 4:** Limpieza, validación de tipos de datos y generación de gráficos de barras para estudiar el Top 10 de barrios y el Top 15 de empresas de taxis.
4. **Paso 5:** Planteamiento de las hipótesis Nula ($H_0$) y Alternativa ($H_a$), verificación de varianzas (Prueba de Levene) y ejecución de la Prueba T de muestras independientes con un nivel de significación ($\alpha$) de 0.05.

## 📝 Conclusiones Principales
*   El mercado de taxis en Chicago durante el periodo analizado está fuertemente dominado por **Flash Cab**.
*   El barrio **Loop** (distrito financiero) concentra la mayor cantidad de finalizaciones de viajes.
*   Tras la prueba de hipótesis, se **rechazó la hipótesis nula**, concluyendo estadísticamente que las tormentas y lluvias los días sábados aumentan de forma significativa la duración promedio de los viajes hacia el Aeropuerto O'Hare.

**Autor**: Luis Ariel Hervis Chavez

*Estudiante de Ciencia de Datos*