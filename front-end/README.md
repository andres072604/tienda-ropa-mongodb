# Front-end de inventario

Interfaz independiente para listar, crear, editar y eliminar prendas mediante Ajax (`fetch`) y la API REST.

## Iniciar

1. Inicie MongoDB y la API siguiendo las instrucciones de `API/README.md`.
2. Desde esta carpeta, sirva los archivos estáticos. Por ejemplo:

   ```bash
   python -m http.server 5500
   ```

3. Abra `http://localhost:5500` en el navegador.
4. En el panel de conexión, escriba la dirección de la API (`http://127.0.0.1:5000/api/v1`) y el mismo Bearer Token configurado como `API_TOKEN` en la API; pulse **Conectar**.

La interfaz consulta `/prendas` y `/marca`, y usa POST, PUT y DELETE para guardar cambios. El token y la dirección se conservan solo durante la pestaña actual. La API permite CORS únicamente desde servidores locales `localhost` y `127.0.0.1`.
