# Sistema de Gestión de Biblioteca - 1º DAM

## Análisis Inicial de Código Base
- **Qué hace el proyecto:** Establece la infraestructura inicial para la persistencia transaccional y utilidades lógicas de la biblioteca.
- **Problemas detectados:** El archivo `src/utils.py` presenta alta complejidad ciclomática, variables abstractas que rompen la legibilidad (`x`, `data`, `top`) y funciones monolíticas de más de 20 líneas.
- **Partes confusas / Funciones mal diseñadas:** Los flujos alternativos condicionales duplican la lógica de transformación de cadenas de manera ineficiente.

# Sistema de Biblioteca - Documentación de Despliegue e Incidencias (1º DAM)

## Protocolo de Ejecución y Despliegue del Entorno
1. **Inicialización Base de Datos:** Ejecute desde la raíz el script `python src/crear_bd.py` para instanciar la base de datos relacional SQLite local con soporte activo para restricciones de claves foráneas.
2. **Compilación Documental Automatizada:** Utilice el comando operativo `pdoc src -o docs` para regenerar los ficheros HTML de ayuda y documentación técnica basados en los docstrings del código fuente.

## Protocolo de Ejecución de Pruebas Unitarias
Para lanzar de manera sistemática la suite de pruebas unitarias y de validación de negocio automatizadas, ejecute:
```bash
python -m unittest discover tests