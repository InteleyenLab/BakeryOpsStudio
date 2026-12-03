# BakeryOpsStudio

Herramienta de operación para panaderías y negocios de repostería.

## Problema

Una panadería necesita saber cuánto cuesta realmente producir una tanda y qué precio mínimo sostiene el margen deseado.

## Qué incluye

- Modelo de costos por lote.
- Costos de ingredientes, mano de obra y empaque.
- Precio sugerido por unidad según margen.
- Resumen de costo y facturación esperada.
- Interfaz web heredada del prototipo y lógica Python separada para uso automatizado.

## Arquitectura

- `src/bakery_ops/production_plan.py`: dominio de costos y precio.
- `tests/test_production_plan.py`: pruebas de cálculo.
- `ui/`, `models/`, `data/`: capas existentes del prototipo operativo.

## Uso local

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -e .
pytest
```

Ejemplo:

```python
from bakery_ops.production_plan import RecipeBatch
print(RecipeBatch("Croissant de almendra", 24, 72000, 36000, 12000).production_summary())
```

## Estado

Prototipo funcional orientado a operación de panadería. Los precios deben contrastarse con costos reales, desperdicio y demanda local.