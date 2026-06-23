# API de Algoritmos de Ordenamiento

API REST construida con **FastAPI** que genera una lista de `n` números enteros
aleatorios y la ordena con **5 algoritmos** distintos, midiendo el tiempo de
ejecución de cada uno en **milisegundos**.

Algoritmos implementados (sin usar `sort()` ni `sorted()`):

1. Bubble Sort
2. Selection Sort
3. Insertion Sort
4. Quick Sort
5. Merge Sort

## Endpoints

| Método | Ruta                | Descripción                                            |
|--------|---------------------|--------------------------------------------------------|
| GET    | `/`                 | Mensaje de bienvenida e instrucciones de uso.          |
| GET    | `/ordenar?n=100`    | Genera `n` enteros y ejecuta los 5 algoritmos.         |
| GET    | `/docs`             | Documentación interactiva (Swagger UI, automática).    |

Pruebas obligatorias del examen:

```
/ordenar?n=100
/ordenar?n=1000
/ordenar?n=5000
```

---

## Probar localmente (opcional, antes de subir)

```bash
pip install -r requirements.txt
python main.py
```

Luego abre: http://localhost:8000/docs

### O con Docker localmente

```bash
docker build -t api-ordenamiento .
docker run -p 8000:8000 api-ordenamiento
```

---

## Desplegar en Azure for Students (contenedor)

> Requisitos: tener instalado **Azure CLI** (`az`) y **Docker**, e iniciar sesión
> con `az login`.

### Opción A — Más simple: `az webapp up` (Azure construye el contenedor)

Desde esta carpeta:

```bash
az webapp up --runtime "PYTHON:3.12" --sku F1 --name <NOMBRE-UNICO-APP> --location eastus
```

- `<NOMBRE-UNICO-APP>` debe ser único a nivel global (será parte de la URL).
- `--sku F1` usa el plan gratuito.
- Al terminar, te da la URL pública: `https://<NOMBRE-UNICO-APP>.azurewebsites.net`

Si FastAPI no arranca solo, configura el comando de inicio:

```bash
az webapp config set --name <NOMBRE-UNICO-APP> --resource-group <GRUPO> \
  --startup-file "uvicorn main:app --host 0.0.0.0 --port 8000"
```

### Opción B — Contenedor con Docker Hub (recomendada para el examen)

1. Construye y sube la imagen a Docker Hub:

   ```bash
   docker build -t <usuario-dockerhub>/api-ordenamiento:latest .
   docker login
   docker push <usuario-dockerhub>/api-ordenamiento:latest
   ```

2. Crea el grupo de recursos y el plan:

   ```bash
   az group create --name rg-ordenamiento --location eastus
   az appservice plan create --name plan-ordenamiento \
     --resource-group rg-ordenamiento --is-linux --sku B1
   ```

   > Nota: para desplegar un **contenedor Docker propio** en App Service (Linux)
   > se requiere mínimo el plan **B1**. El plan gratuito `F1` **no** soporta
   > contenedores personalizados. Azure for Students cubre B1 con tu crédito.

3. Crea la Web App apuntando a tu imagen:

   ```bash
   az webapp create --resource-group rg-ordenamiento --plan plan-ordenamiento \
     --name <NOMBRE-UNICO-APP> \
     --deployment-container-image-name <usuario-dockerhub>/api-ordenamiento:latest
   ```

4. Indica a Azure en qué puerto escucha el contenedor:

   ```bash
   az webapp config appsettings set --resource-group rg-ordenamiento \
     --name <NOMBRE-UNICO-APP> --settings WEBSITES_PORT=8000
   ```

5. URL pública final:

   ```
   https://<NOMBRE-UNICO-APP>.azurewebsites.net
   ```

   Verifica con: `https://<NOMBRE-UNICO-APP>.azurewebsites.net/ordenar?n=100`

---

## Notas sobre n = 5000

Bubble Sort, Selection Sort e Insertion Sort son **O(n²)**, por lo que con
`n = 5000` pueden tardar varios segundos cada uno (es lo esperado y debe
documentarse en el informe). Quick Sort y Merge Sort son **O(n log n)** y
responden casi al instante. El límite de recursión se elevó en `main.py`
para evitar errores con tamaños grandes.
