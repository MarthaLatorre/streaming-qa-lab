# Streaming QA Lab

Laboratorio de QA Automation sobre una API ficticia de streaming. Muestra cómo se protege un servicio con pruebas y quality gates en cada Pull Request.

## Qué valida el pipeline

| Gate | Herramienta | Falla cuando |
|---|---|---|
| Lint | Ruff | El código no cumple las reglas |
| SAST | Bandit | Hay un patrón de código inseguro |
| Dependencias | pip-audit | Una librería tiene una vulnerabilidad conocida |
| Smoke y API | pytest | Se rompe un comportamiento |
| Contrato | JSON Schema | La API deja de cumplir lo que espera la app móvil |
| Cobertura | pytest-cov | Baja del 85% |
| Carga | k6 | El p95 llega a 300 ms o los errores al 1% |

## Cómo correrlo (Linux, macOS o WSL)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

Para ver la API: `uvicorn app.main:app --reload` y abre http://localhost:8000/docs

Para la prueba de carga, con la API corriendo y Docker instalado, en otra terminal:

```bash
docker run --rm -i --network host grafana/k6 run - < performance/catalog.js
```

## Estructura

- `app/`: la API que se prueba
- `tests/api/`: comportamiento y permisos por plan
- `tests/contract/`: contrato con la app móvil
- `performance/`: prueba de carga
- `.github/workflows/ci.yml`: pipeline
- `RETOS.md`: plan de trabajo
