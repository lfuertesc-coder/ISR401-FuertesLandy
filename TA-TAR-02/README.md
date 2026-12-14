# TA-TAR-02 — SUM

## Datos de identificación

- Estudiante: Landy Lorena Fuertes Calvo
- Universidad: Universidad Técnica Estatal de Quevedo
- Carrera: Software
- Asignatura: Ingeniería de Requerimientos
- Nivel: Cuarto
- Docente: Gleiston C. Guerrero Ulloa
- Modalidad: Individual

## Tema

Priorización de requisitos con MoSCoW, Kano y votación ponderada.

## Dominio asignado

Dominio 6: Asociación de productores de cacao: acopio y pagos.

## Objetivo

Identificar y priorizar los requisitos de un sistema de gestión de acopio y pagos de cacao mediante las técnicas MoSCoW, Kano y votación ponderada.

## Estado del trabajo

- [x] Identificación del dominio asignado.
- [x] Recopilación inicial de información.
- [x] Identificación preliminar de requisitos.
- [ ] Aplicación de encuestas Kano.
- [ ] Votación ponderada.
- [ ] Análisis de resultados.
- [ ] Elaboración del informe final.

## Compilación

Requisitos: Python 3.8 o superior y una distribución LaTeX completa (TeX Live 2022+, MiKTeX u Overleaf).

Desde la carpeta `TA-TAR-02/`:

```bash
python3 datos/calculos.py      # 1. recalcula resultados y tablas desde los CSV
pdflatex main.tex              # 2. primera pasada
bibtex main                    # 3. referencias
pdflatex main.tex              # 4. segunda pasada
pdflatex main.tex              # 5. resuelve referencias cruzadas
```

Archivo principal: `main.tex`. Resultado: `main.pdf`.

## Uso de inteligencia artificial

Se utilizó ChatGPT como apoyo en la organización preliminar de los requisitos, y Claude (Anthropic) como apoyo para revisar la redacción de los requisitos según ISO/IEC/IEEE 29148 e ISO/IEC 25010, y para preparar la plantilla LaTeX, el script de cálculos y el formato de los instrumentos. Los datos de las encuestas, la priorización y el análisis son de elaboración propia y se verificaron con los participantes.
