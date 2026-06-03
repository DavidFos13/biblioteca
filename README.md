# Sistema de Gestión de Biblioteca - 1º DAM

## Análisis Inicial de Código Base
- **Qué hace el proyecto:** Establece la infraestructura inicial para la persistencia transaccional y utilidades lógicas de la biblioteca.
- **Problemas detectados:** El archivo `src/utils.py` presenta alta complejidad ciclomática, variables abstractas que rompen la legibilidad (`x`, `data`, `top`) y funciones monolíticas de más de 20 líneas.
- **Partes confusas / Funciones mal diseñadas:** Los flujos alternativos condicionales duplican la lógica de transformación de cadenas de manera ineficiente.