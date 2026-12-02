# ADR-0003: Eliminar python-multipart

- **Estado:** propuesta
- **Fecha:** 2026-12-02
- **Decisores:** El autor y el revisor (o Tech Lead).

## Contexto
Metimos python-multipart para poder subir justificantes médicos en el futuro, pero esa idea se quedó aparcada, nadie la usa en el código y Trivy avisó de que tiene 4 fallos de seguridad graves.

## Opciones consideradas
1. **Actualizarla:** como propone Dependabot, pero seguiría instalada sin servir para nada.
2. **Borrarla:** quitando 2 líneas y viendo que las 43 pruebas siguen pasando.
3. **Dejarla así:** con Trivy en rojo y teniendo que justificar por escrito por qué no la arreglamos.

## Decisión
Eliminarla porque nadie la usa y tiene 4 CVE.

## Consecuencias
- Positivas: Nos quitamos 4 fallos de seguridad de encima y Trivy pasa a verde.
- Negativas (lo que aceptamos pagar): Si algún día hacemos lo de los justificantes médicos, tocará volver a instalarla.
