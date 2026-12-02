# ADR-0002: La arquitectura como prueba con import-linter

- **Estado:** propuesta
- **Fecha:** 2026-12-02
- **Decisores:** El autor y el revisor (o Tech Lead).

## Contexto
Arquitectura hexagonal: ahora el dominio no conoce la infraestructura ni nada.

## Opciones consideradas
1. **Revisar manualmente:** Gemini se equivocó.
2. **Utilizar import-linter.**
3. **No hacer nada.**

## Decisión
Elegimos import-linter: 2 broken y 3 contracts en segundos.

## Consecuencias
- Riesgo: un import puede llegar a donde no queremos, y eso es un error.
