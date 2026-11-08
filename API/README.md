# API REST - Tienda de ropa

API desarrollada con Flask y PyMongo para la base `tienda_ropa_db` del proyecto. Sigue la estructura por capas solicitada: controladores, modelos y servicios de reportes.

## Requisitos y ejecución

- Python 3.10 o superior.
- MongoDB local o MongoDB Atlas accesible desde la computadora.

Desde `API/data/v1`, instale las dependencias y configure las variables de entorno indicadas en `API/.env.example`:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copie `API/.env.example` como `.env` dentro de `API/data/v1` y defina `MONGO_URI`, `MONGO_DB` y `API_TOKEN`. `MONGO_DB` debe coincidir con `tienda_ropa_db`; `API_TOKEN` es un valor secreto elegido por el equipo. No se guarda un token real en el repositorio. También puede definir las variables directamente en PowerShell:

```powershell
$env:MONGO_URI = "mongodb://127.0.0.1:27017/"
$env:MONGO_DB = "tienda_ropa_db"
$env:API_TOKEN = "reemplazar-por-un-token-secreto"
python run.py
```

La API escucha en `http://127.0.0.1:5000`. Cada solicitud debe incluir el encabezado:

```http
Authorization: Bearer reemplazar-por-un-token-secreto
Content-Type: application/json
```

La API no crea ni carga datos automáticamente. Primero ejecute `database/operaciones.js` con `mongosh` para preparar los datos de demostración.

## Formato de datos

Los modelos conservan los nombres de las colecciones y campos del Proyecto 1: `usuarios`, `marca`, `prendas` y `ventas`. `marca`, `prendas` y `ventas` usan los identificadores numéricos del proyecto anterior; MongoDB genera el ObjectId de los usuarios. Los campos de `fecha` y `fecha_registro` se reciben como texto `AAAA-MM-DD`, igual que en los datos de ejemplo.

## Endpoints CRUD

Todas las rutas requieren el Bearer Token. En las rutas `:id`, se debe reemplazar `:id` por el identificador del documento. Las respuestas JSON muestran los ObjectId como texto.

| Operación | Método | Ruta | Uso |
|---|---|---|---|
| Listar usuarios | GET | `/api/v1/usuarios` | Devuelve todos los usuarios. |
| Consultar usuario | GET | `/api/v1/usuarios/:id` | Busca un usuario por su ObjectId. |
| Crear usuario | POST | `/api/v1/usuarios` | Envía JSON con `nombre`, `correo`, `telefono`, `fecha_registro`. |
| Actualizar usuario | PUT | `/api/v1/usuarios/:id` | Envía los campos que desea actualizar. |
| Eliminar usuario | DELETE | `/api/v1/usuarios/:id` | Elimina el usuario indicado. |
| Listar marcas | GET | `/api/v1/marca` | Devuelve todas las marcas. |
| Consultar marca | GET | `/api/v1/marca/:id` | Busca por `_id` numérico. |
| Crear marca | POST | `/api/v1/marca` | Envía JSON con `_id`, `nombre` y `pais`. |
| Actualizar marca | PUT | `/api/v1/marca/:id` | Envía los campos que desea actualizar. |
| Eliminar marca | DELETE | `/api/v1/marca/:id` | Elimina la marca indicada. |
| Listar prendas | GET | `/api/v1/prendas` | Devuelve todas las prendas. |
| Consultar prenda | GET | `/api/v1/prendas/:id` | Busca por `_id` numérico. |
| Crear prenda | POST | `/api/v1/prendas` | Envía `_id`, `nombre`, `precio`, `stock`, `id_marca`. |
| Actualizar prenda | PUT | `/api/v1/prendas/:id` | Envía los campos que desea actualizar. |
| Eliminar prenda | DELETE | `/api/v1/prendas/:id` | Elimina la prenda indicada. |
| Listar ventas | GET | `/api/v1/ventas` | Devuelve todas las ventas. |
| Consultar venta | GET | `/api/v1/ventas/:id` | Busca por `_id` numérico. |
| Crear venta | POST | `/api/v1/ventas` | Envía `_id`, `id_prenda`, `cantidad`, `fecha`, `total`. |
| Actualizar venta | PUT | `/api/v1/ventas/:id` | Envía los campos que desea actualizar. |
| Eliminar venta | DELETE | `/api/v1/ventas/:id` | Elimina la venta indicada. |

### Ejemplo: crear una prenda

```http
POST http://127.0.0.1:5000/api/v1/prendas
Authorization: Bearer reemplazar-por-un-token-secreto
Content-Type: application/json
```

```json
{
  "_id": 113,
  "nombre": "Camiseta de prueba",
  "precio": 19.5,
  "stock": 20,
  "id_marca": 1
}
```

## Reportes

| Método | Ruta | Resultado |
|---|---|---|
| GET | `/api/v1/reportes/marcas-con-ventas` | Marcas que aparecen asociadas a por lo menos una venta. |
| GET | `/api/v1/reportes/prendas-vendidas-stock` | Prendas vendidas, cantidad acumulada y stock actual. |
| GET | `/api/v1/reportes/top-marcas` | Las cinco marcas con más registros de venta. |

Los nombres de las rutas de reportes son descriptivos y pueden cambiar si el equipo acuerda otra convención; mantenga la documentación y la colección de Postman sincronizadas.

## Prueba en Postman

Importe `postman/tienda-ropa-api.postman_collection.json`. Configure las variables de colección `baseUrl` (`http://127.0.0.1:5000`) y `token` (el mismo valor asignado a `API_TOKEN`). Cada solicitud usa autorización Bearer. Para la prueba demostrativa, ejecute una solicitud GET, cree un registro con POST, consulte y modifique su ID y finalmente elimínelo; también ejecute los tres reportes.

## Códigos de respuesta

- `200`: consulta o actualización correcta.
- `201`: registro creado.
- `204`: registro eliminado.
- `400`: JSON faltante o inválido.
- `401`: Bearer Token ausente o incorrecto.
- `404`: ruta o registro no encontrado.
- `503`: configuración del token incompleta o error de conexión a MongoDB.
