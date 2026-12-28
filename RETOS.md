# Retos

Haz cada reto en su propia rama y con su Pull Request. Intenta escribirlo primero sin IA y úsala después para revisar. Cierra cada uno explicando en el PR qué probaste y por qué.

## 1. Ver un gate en rojo (CI/CD)

El endpoint `/catalog` tiene un defecto real con ciertos valores de `limit`.

1. Explora los valores límite en http://localhost:8000/docs y encuéntralo.
2. Escribe una prueba que lo demuestre y abre el PR. El pipeline debe quedar en rojo.
3. Corrige `app/main.py` en la misma rama hasta verlo en verde.

**Listo cuando:** el PR muestra una ejecución roja y luego una verde.

## 2. Completar la cobertura de API

Faltan pruebas para login con clave incorrecta, título inexistente y token inventado.

**Listo cuando:** cada caso tiene su prueba y puedes explicar la diferencia entre 401, 403 y 404.

## 3. Romper el contrato

1. En una rama, cambia `name` por `title` en la respuesta del catálogo y mira qué pruebas fallan.
2. Descarta el cambio y agrega un contrato para `/titles/{id}/playback`.
3. Investiga qué agrega Pact frente a un esquema JSON: quién escribe el contrato y quién lo verifica.

**Listo cuando:** puedes explicar por qué un contrato encuentra fallos que una prueba E2E detecta tarde.

## 4. Performance de verdad

1. Agrega un escenario con login y reproducción.
2. Crea uno de estrés que suba usuarios hasta que falle algún threshold.
3. Escribe un informe corto con p95, tasa de errores y punto de quiebre.

**Listo cuando:** el informe está en `performance/INFORME.md` con una recomendación.

## 5. Mobile con Maestro

1. Instala un emulador de Android y Maestro.
2. Automatiza un flujo corto sobre una app de demostración y guárdalo en `mobile/`.
3. Compara Maestro y Appium: velocidad, estabilidad y control.

**Listo cuando:** el flujo pasa tres veces seguidas.

## 6. IA y métricas

1. Pide a una IA casos de prueba para `/login` y documenta cuáles aceptaste, corregiste o descartaste, y por qué.
2. Corre la suite 10 veces y registra si hay pruebas inestables.

**Listo cuando:** `docs/IA_EN_QA.md` muestra tu criterio, no solo la salida de la IA.
