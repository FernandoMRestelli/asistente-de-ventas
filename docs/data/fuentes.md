# Fuentes de datos y generación sintética

> **Estado:** actualizado al 2026-12-02 (consolida la preparación privada inicial del issue #2 y el inventario completo de fuentes reales, datos sintéticos versionados y controles de calidad del repositorio).

El proyecto separa estrictamente los **datos reales privados** (catálogo y pedidos de la distribuidora, nunca versionados en Git) de los **datos sintéticos versionados** en `data_example/` y `tests/fixtures/`, con los que se corren todos los tests y evaluaciones reproducibles.

---

## 1. Inventario general de fuentes (volumen, actualización y licencia)

| Fuente | Ubicación | Volumen | Frecuencia de actualización | Licencia / privacidad | Uso |
|---|---|---|---|---|---|
| **Catálogo real (Sheet 1 / `data/catalogo.csv`)** | Google Sheets privado / `data/` (ignorado por Git) | 1.090 SKUs únicos del negocio | Operativa (cuando la distribuidora actualiza precios o stock) | **Privado** (uso interno del negocio; no se publica) | Producción (`docker-compose.prod.yml`) |
| **Órdenes reales (Sheet 2 / `data/pedidos.csv`)** | Google Sheets privado / `data/` (ignorado por Git) | Creciente por operación | En tiempo real al confirmar cada orden | **Privado** (contiene clientes y pedidos; no se publica) | Seguimiento operativo y dashboard |
| **Muestra inicial real (Drive privado)** | Carpeta privada (issue #2) | 5 imágenes (3 únicas) + 1 audio + 1 Excel | Estática (entrega inicial del 2026-11-04) | **Privado**, sin anonimizar | Referencia de formato real (marcas, abreviaturas, estructura) |
| **Catálogo sintético mayorista (`catalogo_test.csv`)** | `data_example/catalogo_test.csv` | **394 productos**, **12 marcas** inventadas | Determinística vía `tests/datos_sinteticos.py` | **Sintético / público** (propio del repo) | Bot en desarrollo (`CATALOG_FILE` por defecto) y todas las evaluaciones |
| **Catálogo chico de tests (`catalogo_mini.csv`)** | `tests/fixtures/catalogo_mini.csv` | **15 productos**, **8 marcas** | Estática (fixture versionado) | **Sintético / público** | Tests unitarios y conjunto `mensajes` |
| **Conjunto `pedidos`** | `data_example/pedidos_evaluacion.json` | **24 casos** (11 `desarrollo`, 13 `reservado`) | Versionado; reservados generados por semilla | **Sintético / público** | Evaluación por línea del agente y gate RNF-15 |
| **Conjunto `mensajes`** | `data_example/mensajes.json` | **50 casos** (32 `desarrollo`, 18 `reservado`) | Versionado; reservados generados por semilla | **Sintético / público** | Evaluación conversacional multi-turno |
| **Conjunto `adversariales`** | `data_example/adversariales.json` | **38 casos** (19 `desarrollo`, 19 `reservado`) | Versionado; tema `rubro` generado por semilla | **Sintético / público** | Evaluación de guardrails, inyección, aceptación y rubro |
| **Consultas de búsqueda** | `data_example/consultas_busqueda.json` | **129 consultas** (67 `desarrollo`, 62 `reservado`) | Versionado en Git | **Sintético / público** | Benchmark determinístico del buscador sin LLM (en CI) |
| **Benchmark de manuscritos** | `data_example/benchmark_manuscritos/` y `tests/fixtures/benchmark_manuscritos/fotos/` | 30 listas ficticias (15 renglones c/u); **16 fotos** de 14 personas (8 `desarrollo` en `tests/fixtures/`, 8 `reservado` congeladas fuera del repo) | Congelado (`congelado.json`, 2026-12-01); fotos nuevas van a `desarrollo` | **Sintético** (listas ficticias); fotos de `desarrollo` achicadas a 1200 px y **sin EXIF**; originales y `reservado` privados | Evaluación de lectura de fotos con VLMs (`docs/benchmark-manuscritos/README.md`) |
| **Piloto de audio (AR01)** | `docs/benchmark-audio/piloto-ar01.json` | 5 turnos con cambios de cantidad | Estático (evidencia descriptiva) | **Sintético / público** | Registro del flujo de pedidos por audio |

---

## 2. Privacidad, acceso y controles técnicos

- **Ningún dato real entra al repositorio público:** `data/`, `.env`, `.env.*` y `credentials/` están en `.gitignore` y bloqueados además para asistentes de IA (`.claude/settings.json`, `.geminiignore`, `AGENTS.md`).
- **Hooks obligatorios en local y en CI (`pre-commit` + `secretos.yml`):** bloquean secretos (`gitleaks`), claves privadas, archivos > 500 KB, archivos prohibidos (`.opus`, `.m4a`, `.vcf`, `_chat.txt`, `.zip`, `*service-account*.json`), multimedia fuera de `tests/` y números telefónicos argentinos en datos.
- **Google Sheets (Sheet 1 y Sheet 2):** acceso por cuenta de servicio con permisos por archivo (lectura en Sheet 1, escritura en Sheet 2), sin acceso público por enlace. En desarrollo, si no se configuran `CATALOG_SHEET_ID` ni `ORDERS_SHEET_ID`, todo opera localmente sobre `data_example/catalogo_test.csv` y `data/pedidos.csv`.
- **Observabilidad sin PII (RNF-03):** MLflow no guarda texto de mensajes por defecto (`MLFLOW_TRACE_TEXT=false`), se prohíbe encenderlo fuera de `APP_ENV=development` y se ignora automáticamente cuando el bot está abierto (`TELEGRAM_ALLOWED_USER_IDS=*`).

---

## 3. Generación y validación de datos sintéticos

Como los pedidos y precios reales son confidenciales, el repositorio incluye generadores reproducibles que replican las trampas reales del dominio sin exponer datos de clientes:

### Cómo se generan
1. **Catálogo sintético mayorista (`tests/datos_sinteticos.py` → `data_example/catalogo_test.csv`):**
   - `catalogo_mayorista()` genera de forma determinística **394 productos en 12 marcas ficticias**, copiando las dificultades reales observadas en el Excel original: medidas embebidas en el nombre (`X 900 ML`, `X 1 KG`, `X 5 L`), columna `presentacion` vacía, productos en múltiples tamaños, coloraciones sin tono en el nombre y cobertura desigual de categorías por marca.
   - Regeneración reproducible: `python -m tests.datos_sinteticos > data_example/catalogo_test.csv`.
2. **Casos reservados determinísticos (`tests/casos_reservados.py`):**
   - Genera por semilla fija (`SEMILLA_RESERVADOS`) los casos `reservado` de `mensajes.json`, `pedidos_evaluacion.json` y el tema `rubro` de `adversariales.json`, preservando intactos los de `desarrollo`.
   - Si un caso reservado se inspecciona para corregir el sistema, se rota `SEMILLA_RESERVADOS` y se regeneran los reservados (D-50, M8-1).
3. **Listas y fotos de manuscritos (`data_example/benchmark_manuscritos/`):**
   - Se sortean 30 listas ficticias de 15 renglones a partir del pool de `catalogo_test.csv` con trampas deliberadas (abreviaturas, confusión «1»/«7», marcas parecidas, tonos `5.0`, cantidades en palabras).
   - Voluntarios copiaron a mano las listas y subieron la foto por Google Form; la partición `desarrollo`/`reservado` se asigna por persona con semilla fija (`congelado.json`) para evitar fuga de caligrafía entre grupos.

### Cómo se evalúa y controla la calidad del generador sintético
El repositorio ejecuta controles automáticos en cada PR (`pytest` en CI) sobre los datos sintéticos:
- **Coherencia e integridad de esquemas (`tests/test_datos_ejemplo.py`):** verifica que todos los JSON y CSV cumplan los contratos Pydantic, que **todo SKU esperado exista en su catálogo correspondiente** y que los archivos generados coincidan exactamente con la salida del generador `tests/casos_reservados.py` (evita ediciones manuales silenciosas).
- **Control anti-contaminación y anti-fuga (`tests/test_contaminacion.py`):** falla el CI si algún caso `reservado` comparte tres palabras seguidas con prompts, skills o reglas de negocio (`internal/agent/*.md`, `internal/skills/`), o si es demasiado similar a un caso de `desarrollo` (D-M8-1).
- **Piso de calidad del buscador sin LLM (`internal/evaluar_busqueda.py`):** valida en CI las 129 consultas contra `catalogo_test.csv` exigiendo pisos mínimos de `recall@3`, `MRR`, `acierto@1`, abstención y **0 falsos únicos** (RF-119).

---

## 4. Referencias relacionadas

- Detalle de columnas y formato de cada archivo de ejemplo: [`data_example/README.md`](../../data_example/README.md).
- Configuración de Google Sheets y catálogo por entorno: [`docs/spec/planillas.md`](../spec/planillas.md).
- Diseño del benchmark de manuscritos y partición congelada: [`docs/spec/benchmark-manuscritos.md`](../spec/benchmark-manuscritos.md).
