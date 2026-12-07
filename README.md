
# 👕 Tienda de Ropa - MongoDB y API REST

Proyecto del curso **Desarrollo con Plataformas Abiertas**
Universidad Florencio del Castillo - Ingeniería Informática
III Cuatrimestre 2026
Docente: Daniel Bogarin Granados

## Descripción del proyecto

Este proyecto consiste en desarrollar un sistema para administrar una tienda de ropa utilizando MongoDB como base de datos, una API REST desarrollada con Flask y una interfaz web independiente.

El sistema permite administrar usuarios, marcas, prendas y ventas. También cuenta con un inventario de prendas que permite registrar, consultar, modificar y eliminar productos.

Además, incluye tres reportes que permiten consultar las marcas que tienen ventas, las prendas vendidas con su stock restante y las cinco marcas con mayor cantidad de ventas.

## Tecnologías utilizadas

- MongoDB
- Python
- Flask
- JavaScript
- HTML5
- CSS3
- Ajax (Fetch API)
- GitHub
- Visual Studio Code

## Estructura del repositorio

```text
tienda-ropa-mongodb/
│
├── README.md
│
├── database/
│   ├── operaciones.js
│   └── datos_ficticios.json
│
├── API/
│   ├── data/
│   │   └── v1/
│   │       ├── app/
│   │       ├── .env
│   │       ├── requirements.txt
│   │       └── run.py
│   └── postman/
│
└── front-end/
    ├── index.html
    ├── app.js
    ├── styles.css
    └── README.md
```

## Base de datos

Nombre de la base de datos: `tienda_ropa_db`

Colecciones utilizadas:

- `usuarios`
- `marca`
- `prendas`
- `ventas`

Las prendas se relacionan con las marcas mediante el campo `id_marca`. Las ventas se relacionan con las prendas mediante el campo `id_prenda`.

Los archivos de la carpeta `database` contienen las operaciones y los datos ficticios utilizados para las pruebas.

**Importante:** el script `operaciones.js` elimina las colecciones antes de insertar sus datos de ejemplo. Debe ejecutarse únicamente cuando se quiera reiniciar la información de prueba.

## API REST

La API fue desarrollada con Flask y permite realizar operaciones CRUD sobre las colecciones de la base de datos.

Dirección base:

```text
http://127.0.0.1:5000/api/v1
```

### Endpoints principales

| Recurso | Endpoint |
|---|---|
| Usuarios | `/usuarios` |
| Marcas | `/marca` |
| Prendas | `/prendas` |
| Ventas | `/ventas` |

La API permite consultar, registrar, actualizar y eliminar registros mediante los métodos HTTP correspondientes.

### Seguridad

La API utiliza autenticación mediante Bearer Token.

Para configurarla se debe crear o utilizar el archivo `.env` dentro de `API/data/v1/`, con las variables de entorno necesarias:

```env
MONGO_URI=mongodb://127.0.0.1:27017/
MONGO_DB=tienda_ropa_db
API_TOKEN=colocar_un_token_propio
```

El token debe mantenerse privado y no debe publicarse en GitHub.

## Reportes

El sistema cuenta con tres endpoints para generar reportes utilizando consultas de agregación de MongoDB.

| Reporte | Endpoint |
|---|---|
| Marcas con al menos una venta | `/reportes/marcas-con-ventas` |
| Prendas vendidas y stock restante | `/reportes/prendas-vendidas-stock` |
| Cinco marcas más vendidas | `/reportes/top-marcas` |

Los resultados se muestran en tablas dentro de la interfaz web.

## Front-end

La interfaz fue desarrollada utilizando HTML, CSS y JavaScript.

Se encuentra separada de la API y utiliza Ajax mediante Fetch API para comunicarse con el servidor.

Sus principales funcionalidades son:

- Conexión con la API mediante Bearer Token.
- Consulta del inventario de prendas.
- Registro de nuevas prendas.
- Edición de prendas existentes.
- Eliminación de prendas.
- Consulta de los tres reportes de ventas.
- Actualización de la información mostrada en las tablas.

## Instalación y ejecución

### 1. Iniciar MongoDB

Verificar que el servicio de MongoDB esté funcionando en el equipo.

### 2. Instalar las dependencias de Python

Abrir una terminal dentro de `API/data/v1/` y ejecutar:

```bash
pip install -r requirements.txt
```

### 3. Configurar las variables de entorno

Verificar que exista el archivo `.env` con la conexión a MongoDB, el nombre de la base de datos y el token de acceso.

### 4. Ejecutar la API

Desde la carpeta `API/data/v1/`, ejecutar:

```bash
python run.py
```

La API estará disponible en:

```text
http://127.0.0.1:5000
```

### 5. Ejecutar el Front-end

Abrir la carpeta `front-end` en Visual Studio Code y ejecutar `index.html` mediante Live Server.

En la interfaz se debe introducir la dirección de la API y el Bearer Token configurado.

Una vez conectada, se podrá consultar el inventario y los reportes.

## Integrantes

- Rafael Gómez Calderón
- David Serrano Céspedes
