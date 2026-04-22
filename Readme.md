# 📊 Tarea 4 - Visualización de Telemetría con MongoDB, Flask y Grafana

## 🧾 Descripción

En esta práctica se desarrolló una solución completa para la gestión y visualización de datos de telemetría de racks, utilizando una arquitectura basada en:

* Base de datos NoSQL (MongoDB Atlas)
* API REST desarrollada con Flask
* Visualización de datos en Grafana mediante el plugin Infinity

El objetivo principal fue simular la recolección de datos de consumo energético y temperatura, almacenarlos en la nube y posteriormente visualizarlos de forma dinámica mediante dashboards interactivos.

---

## 🏗️ Arquitectura de la solución

La solución implementada sigue el siguiente flujo:

1. Un archivo CSV contiene datos simulados de telemetría.
2. Un script en Python carga estos datos hacia MongoDB Atlas.
3. Una API REST en Flask expone los datos mediante endpoints.
4. Grafana consume los endpoints utilizando Infinity Datasource.
5. Se construyen dashboards dinámicos con selección de racks.

---

## 📁 Estructura del proyecto

```
Tarea4/
│
├── data/
│   └── telemetria_racks.csv
│
├── evidencias/
│   ├── 1.Creación_Cluster.png
│   ├── 2.Carga_Datos.png
│   ├── 3.Base_Datos_Visible.png
│   ├── 4.Grafana_Dashboard.png
│
├── app.py
├── cargar_csv.py
├── test_connection.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuración del entorno

### 1. Instalación de dependencias

```bash
pip install -r requirements.txt
```

---

### 2. Variables de entorno

Crear archivo `.env` con la siguiente configuración:

```
MONGO_URI=mongodb+srv://usuario:password@cluster.mongodb.net/
DB_NAME=telemetria_dc
COLLECTION_NAME=lecturas
PORT=5000
```

---

## 📥 Carga de datos a MongoDB

Ejecutar el script:

```bash
python cargar_csv.py
```

Este proceso inserta aproximadamente 1000 registros en la colección correspondiente.

---

## 🔌 Ejecución de la API

Iniciar el servidor Flask:

```bash
python app.py
```

Endpoints disponibles:

* Obtener racks:

```
http://localhost:5000/racks
```

* Consumo energético:

```
http://localhost:5000/energia?rack=Rack-A
```

* Temperatura:

```
http://localhost:5000/temperatura?rack=Rack-A
```

---

## 📊 Configuración en Grafana

### 🔹 Datasource

Se utilizó el plugin:

* Infinity Datasource

Configurado con:

```
http://host.docker.internal:5000
```

---

### 🔹 Dashboards creados

Se implementaron dos paneles principales:

1. Consumo energético del rack
2. Temperatura del rack

Ambos configurados como:

* Tipo: Time Series
* Fuente: API REST
* Conversión de timestamp a tipo tiempo

---

### 🔹 Variable dinámica

Se implementó una variable tipo Query:

* Nombre: `rack`
* Fuente: endpoint `/racks`

Esto permite cambiar dinámicamente entre:

* Rack-A
* Rack-B

Los paneles se actualizan automáticamente según la selección.

---

## 📸 Evidencias

Se incluyen capturas de:

* Creación del cluster en MongoDB Atlas
* Inserción de datos
* Visualización en Data Explorer
* Dashboard final en Grafana

---

## ✅ Resultados obtenidos

* Integración exitosa entre MongoDB, Flask y Grafana
* Visualización en tiempo real de métricas de telemetría
* Implementación de dashboards dinámicos
* Manejo de variables en Grafana

---

## 🧠 Conclusión

Esta práctica permitió comprender el flujo completo de datos desde su generación hasta su visualización, aplicando herramientas modernas utilizadas en entornos reales de monitoreo y análisis.

Se logró una solución funcional, escalable y adaptable a diferentes escenarios de monitoreo.

---
