# Análisis de Ingresos por Plan Telecom — Megaline

## Resumen Ejecutivo

Este proyecto analiza el uso y los ingresos mensuales de clientes de Megaline con dos planes de prepago: Surf y Ultimate. El objetivo es determinar qué plan genera mayores ingresos promedio y si existen diferencias relevantes entre clientes del área NY-NJ y clientes de otras regiones.

El proyecto se presenta como un **sistema de analítica de ingresos telecom**, no como una tarea académica. Convierte registros operativos crudos en una tabla mensual por usuario y usa pruebas estadísticas para apoyar decisiones de presupuesto comercial.

## Problema de Negocio

Megaline ofrece dos planes:

- **Surf**: cuota mensual baja, menor paquete incluido y mayor exposición a cargos excedentes.
- **Ultimate**: cuota mensual alta, mayor paquete incluido y tarifas excedentes menores.

El área comercial necesita decidir dónde enfocar su presupuesto publicitario y entender qué plan genera más ingresos bajo comportamiento real de consumo.

## Objetivo Técnico

Construir un flujo reproducible que:

1. Cargue tablas de usuarios, llamadas, mensajes, internet y planes.
2. Aplique las reglas de facturación.
3. Agregue consumo por usuario y mes.
4. Calcule ingresos mensuales por cliente.
5. Compare distribuciones de consumo e ingresos por plan.
6. Pruebe hipótesis de ingresos con métodos estadísticos adecuados.

## Dataset

El análisis usa cinco archivos CSV relacionales:

| Archivo | Descripción |
|---|---|
| `megaline_users.csv` | Datos de cliente, ciudad, fecha de registro, churn y plan |
| `megaline_calls.csv` | Llamadas individuales con duración y fecha |
| `megaline_messages.csv` | Mensajes enviados por usuario y fecha |
| `megaline_internet.csv` | Sesiones web con MB consumidos |
| `megaline_plans.csv` | Paquetes incluidos, cuotas y tarifas excedentes |

## Lógica de Facturación

El modelo de ingresos aplica las reglas de Megaline:

- Cada llamada se redondea individualmente al minuto superior.
- El consumo mensual de internet se suma y luego se redondea a GB completos.
- El ingreso mensual es la cuota base más cargos excedentes por minutos, mensajes y datos.

## Metodología

### 1. Preparación de Datos

Las fechas se convierten a formato datetime. Cada evento de uso se asigna a un mes de facturación. Las llamadas, mensajes y sesiones de internet se agregan en una tabla mensual por usuario.

### 2. Ingeniería de Ingresos

Se calculan:

- número mensual de llamadas
- minutos mensuales redondeados
- SMS mensuales
- MB y GB mensuales
- límites incluidos por plan
- excedentes de minutos, SMS y datos
- ingreso mensual final

### 3. Análisis de Comportamiento

Se comparan planes usando:

- minutos promedio
- mensajes
- consumo de internet
- ingresos
- varianza y desviación estándar
- histogramas y comparación de distribuciones

### 4. Pruebas de Hipótesis

Se prueban dos hipótesis:

1. El ingreso promedio difiere entre clientes Surf y Ultimate.
2. El ingreso promedio difiere entre clientes del área NY-NJ y clientes de otras regiones.

Se usa la prueba t de Welch porque no se asume igualdad de varianzas ni tamaños de muestra similares.

## Resultados

| Métrica | Resultado |
|---|---|
| Ingreso mensual promedio, Surf | ~60.71 USD |
| Ingreso mensual promedio, Ultimate | ~72.31 USD |
| Ingreso mensual promedio global | ~64.35 USD |
| p-value comparación de planes | ~3.17e-15 |
| p-value NY-NJ vs otras regiones | ~0.034 |

La comparación entre planes muestra evidencia fuerte de diferencia en ingresos promedio.

## Insights

Ultimate genera mayor ingreso promedio por su cuota base más alta. Sin embargo, Surf produce ingresos excedentes relevantes porque sus usuarios superan con mayor frecuencia los límites incluidos.

La diferencia regional NY-NJ aparece como estadísticamente detectable, pero su impacto práctico debe evaluarse junto con tamaño de efecto y tamaño de mercado antes de mover presupuesto publicitario.

## Impacto

Este análisis puede apoyar:

- asignación de presupuesto publicitario por plan
- revisión de estrategia de precios
- campañas de migración de plan
- segmentación de clientes
- monitoreo de riesgo de excedentes
- decisiones regionales de marketing

## Estructura del Repositorio

```text
telecom-revenue-plan-analysis/
├── data/
├── notebooks/
│   ├── project_EN.ipynb
│   └── project_ES.ipynb
├── src/
│   ├── revenue.py
│   └── statistics.py
├── reports/
│   └── figures/
├── README.md
├── README_EN.md
├── README_ES.md
├── docs/
├── requirements.txt
└── .gitignore
```

## Cómo Ejecutar

```bash
pip install -r requirements.txt
jupyter lab notebooks/project_ES.ipynb
```

## Próximos Pasos

1. Agregar tamaños de efecto para diferencias de ingreso.
2. Analizar cohortes mensuales por fecha de registro.
3. Crear segmentos de retención y migración de plan.
4. Desarrollar un dashboard para marketing y pricing.
5. Extender el análisis hacia forecasting de ingresos.
