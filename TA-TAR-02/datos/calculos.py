#!/usr/bin/env python3
"""Cálculos de TA-TAR-02: MoSCoW, Kano, votación ponderada y Spearman.

Lee los CSV de esta carpeta y escribe:
  - datos/resultados/*.csv   (resultados en tabla, para revisión)
  - generados/*.tex          (tablas que main.tex incluye)

Uso (desde la carpeta TA-TAR-02):  python3 datos/calculos.py
Requiere solo la biblioteca estándar de Python 3.8+.
"""
import csv
import os
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
RES = os.path.join(BASE, 'resultados')
GEN = os.path.join(RAIZ, 'generados')
os.makedirs(RES, exist_ok=True)
os.makedirs(GEN, exist_ok=True)

ORDEN_MOSCOW = ['M', 'S', 'C', 'W']
NOMBRE_MOSCOW = {'M': 'Must', 'S': 'Should', 'C': 'Could', 'W': "Won't"}

# Tabla de evaluación de Kano (Berger et al., 1993).
# Respuestas: 1 Me gusta, 2 Lo espero, 3 Me da igual, 4 Puedo tolerarlo, 5 Me disgusta.
# Filas = respuesta a la pregunta funcional; columnas = respuesta a la disfuncional.
TABLA_KANO = {
    1: {1: 'Q', 2: 'A', 3: 'A', 4: 'A', 5: 'O'},
    2: {1: 'R', 2: 'I', 3: 'I', 4: 'I', 5: 'M'},
    3: {1: 'R', 2: 'I', 3: 'I', 4: 'I', 5: 'M'},
    4: {1: 'R', 2: 'I', 3: 'I', 4: 'I', 5: 'M'},
    5: {1: 'R', 2: 'R', 3: 'R', 4: 'R', 5: 'Q'},
}
NOMBRE_KANO = {'M': 'Obligatoria (M)', 'O': 'Unidimensional (O)', 'A': 'Atractiva (A)',
               'I': 'Indiferente (I)', 'R': 'Inversa (R)', 'Q': 'Cuestionable (Q)'}
DESEMPATE_KANO = ['M', 'O', 'A', 'I', 'R', 'Q']  # regla M > O > A > I


def leer(nombre):
    """Lee un CSV separado por coma, punto y coma o tabulador (Excel en español usa ';')."""
    ruta = os.path.join(BASE, nombre)
    if not os.path.exists(ruta):
        return []
    with open(ruta, encoding='utf-8-sig', newline='') as f:
        texto = f.read()
    primera = texto.splitlines()[0] if texto.strip() else ''
    sep = max([',', ';', '\t'], key=primera.count) if primera else ','
    filas = list(csv.DictReader(texto.splitlines(), delimiter=sep))
    return [{(k or '').strip(): (v or '').strip() for k, v in fila.items()} for fila in filas]


def escribir_csv(nombre, cabecera, filas):
    with open(os.path.join(RES, nombre), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(cabecera)
        w.writerows(filas)


def tex(s):
    s = str(s)
    for a, b in [('\\', r'\textbackslash{}'), ('&', r'\&'), ('%', r'\%'), ('$', r'\$'),
                 ('#', r'\#'), ('_', r'\_'), ('{', r'\{'), ('}', r'\}'), ('~', r'\textasciitilde{}'),
                 ('^', r'\textasciicircum{}'), ('−', r'$-$'), ('×', r'$\times$'), ('÷', r'$\div$')]:
        s = s.replace(a, b)
    return s


def escribir_tex(nombre, contenido):
    with open(os.path.join(GEN, nombre), 'w', encoding='utf-8') as f:
        f.write(contenido)


def rangos(valores, descendente=False):
    """Rangos con empates promediados (1 = primero)."""
    idx = sorted(range(len(valores)), key=lambda i: valores[i], reverse=descendente)
    r = [0.0] * len(valores)
    i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and valores[idx[j + 1]] == valores[idx[i]]:
            j += 1
        prom = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[idx[k]] = prom
        i = j + 1
    return r


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    if sxx == 0 or syy == 0:
        return None
    return sxy / (sxx * syy) ** 0.5


def num(v):
    try:
        return float(str(v).replace(',', '.'))
    except (TypeError, ValueError):
        return None


avisos = []

# ---------------- Requisitos y MoSCoW ----------------
req = leer('requisitos.csv')
ids = [r['id'].strip() for r in req]
completos = [r for r in req if r['enunciado'].strip() and r['moscow'].strip().upper()[:1] in ORDEN_MOSCOW]
n_rf = sum(1 for r in req if r['tipo'].strip().lower().startswith('func') and r['enunciado'].strip())
n_rnf = sum(1 for r in req if not r['tipo'].strip().lower().startswith('func') and r['enunciado'].strip())

filas_req = []
for r in req:
    if not r['enunciado'].strip():
        continue
    filas_req.append(f"{tex(r['id'])} & {tex(r['tipo'])} & {tex(r['enunciado'])} \\\\")
escribir_tex('tabla_requisitos.tex', '\n'.join(filas_req) if filas_req else
             r'-- & -- & \emph{Pendiente: completar datos/requisitos.csv.} \\')

esfuerzo_total = 0.0
esfuerzo_cat = defaultdict(float)
filas_m = []
for r in completos:
    cat = r['moscow'].strip().upper()[:1]
    e = num(r['esfuerzo_ph']) or 0.0
    esfuerzo_total += e
    esfuerzo_cat[cat] += e
    filas_m.append((ORDEN_MOSCOW.index(cat), r['id'], cat, r['justificacion_moscow'], e))
filas_m.sort()
escribir_tex('tabla_moscow.tex', '\n'.join(
    f"{tex(i)} & {NOMBRE_MOSCOW[c]} & {tex(j)} & {e:g} \\\\" for _, i, c, j, e in filas_m)
    if filas_m else r'-- & -- & \emph{Pendiente: completar MoSCoW en datos/requisitos.csv.} & -- \\')
filas_esf = []
for c in ORDEN_MOSCOW:
    n = sum(1 for r in completos if r['moscow'].strip().upper()[:1] == c)
    pct = 100 * esfuerzo_cat[c] / esfuerzo_total if esfuerzo_total else 0
    filas_esf.append([NOMBRE_MOSCOW[c], n, f'{esfuerzo_cat[c]:g}', f'{pct:.1f}'])
escribir_csv('moscow_esfuerzo.csv', ['categoria', 'n_requisitos', 'esfuerzo_ph', 'porcentaje'], filas_esf)
pct_must = 100 * esfuerzo_cat['M'] / esfuerzo_total if esfuerzo_total else 0
escribir_tex('tabla_esfuerzo.tex', '\n'.join(f"{a} & {b} & {c} & {d}\\,\\% \\\\" for a, b, c, d in filas_esf)
             + f"\n\\midrule\nTotal & {len(completos)} & {esfuerzo_total:g} & 100\\,\\% \\\\")
escribir_tex('valores.tex', '')  # se reescribe al final
if esfuerzo_total and pct_must > 60:
    avisos.append(f'El grupo Must usa {pct_must:.1f} % del esfuerzo: supera el 60 %.')
if len([r for r in req if r['enunciado'].strip()]) < 20 or n_rf < 12 or n_rnf < 8:
    avisos.append(f'Requisitos redactados: {n_rf} funcionales y {n_rnf} de calidad (se piden 20, con 12 y 8 como mínimo).')

# ---------------- Kano ----------------
car = leer('kano_caracteristicas.csv')
cuenta = defaultdict(Counter)
participantes_kano = set()
ancho = leer('respuestas_kano.csv')
if ancho:
    # Formato ancho: Pregunta, Caracteristica, Tipo (F/D), P01, P02, ...
    cols_p = [c for c in ancho[0] if c not in ('Pregunta', 'Caracteristica', 'Característica', 'Tipo')]
    pares = defaultdict(dict)
    for r in ancho:
        k = r.get('Caracteristica') or r.get('Característica', '')
        tipo = r.get('Tipo', '').upper()[:1]
        for p in cols_p:
            v = num(r.get(p))
            if v is not None:
                pares[(k, p)][tipo] = int(v)
    for (k, p), fd in pares.items():
        if 'F' in fd and 'D' in fd:
            cuenta[k][TABLA_KANO[fd['F']][fd['D']]] += 1
            participantes_kano.add(p)
else:
    # Formato largo: participante, caracteristica, funcional, disfuncional
    for r in leer('kano_respuestas.csv'):
        f, d = num(r.get('funcional')), num(r.get('disfuncional'))
        if f is None or d is None:
            continue
        cuenta[r['caracteristica']][TABLA_KANO[int(f)][int(d)]] += 1
        participantes_kano.add(r['participante'])
filas_k_csv, filas_k_tex = [], []
for c in car:
    k = c['id'].strip()
    cnt = cuenta.get(k, Counter())
    total = sum(cnt.values())
    if total:
        maximo = max(cnt.values())
        clase = next(x for x in DESEMPATE_KANO if cnt.get(x, 0) == maximo)
        base = cnt['A'] + cnt['O'] + cnt['M'] + cnt['I']
        better = (cnt['A'] + cnt['O']) / base if base else 0
        worse = -(cnt['O'] + cnt['M']) / base if base else 0
    else:
        clase, better, worse = '-', 0, 0
    filas_k_csv.append([k, c['caracteristica'], c['requisito']] + [cnt.get(x, 0) for x in 'MOAIRQ'] +
                       [total, clase, f'{better:.2f}', f'{worse:.2f}'])
    filas_k_tex.append(f"{tex(k)} & {tex(c['caracteristica'])} & {tex(c['requisito'])} & " +
                       ' & '.join(str(cnt.get(x, 0)) for x in 'MOAIRQ') +
                       f" & {NOMBRE_KANO.get(clase, '--').split(' (')[0] if clase != '-' else '--'} & {better:.2f} & {worse:.2f} \\\\")
escribir_csv('kano_clasificacion.csv', ['id', 'caracteristica', 'requisito', 'M', 'O', 'A', 'I', 'R', 'Q',
                                        'n', 'clase', 'better', 'worse'], filas_k_csv)
escribir_tex('tabla_kano.tex', '\n'.join(filas_k_tex) if any(c['caracteristica'].strip() for c in car)
             else r'-- & \emph{Pendiente: completar los CSV de Kano.} & & & & & & & & & & \\')
if len(participantes_kano) < 5:
    avisos.append(f'Kano: {len(participantes_kano)} participantes con respuestas (se piden al menos 5).')

# ---------------- Votación ponderada ----------------
crudo = leer('votacion_ponderada.csv') or leer('votacion.csv')
vot, votantes = [], []
if crudo:
    col_id = next((c for c in crudo[0] if c.lower() in ('requisito', 'codigo', 'código', 'id')), list(crudo[0])[0])
    filas_req = [r for r in crudo if r.get(col_id) in ids]
    # Votantes = columnas con solo números o vacías (se ignora la del texto del requisito)
    votantes = [c for c in crudo[0] if c != col_id and
                all(num(r.get(c)) is not None or not r.get(c) for r in filas_req)]
    vot = [dict(r, requisito=r[col_id]) for r in filas_req]
sumas = {v: 0.0 for v in votantes}
puntos = {}
for r in vot:
    tot = 0.0
    for v in votantes:
        p = num(r.get(v))
        if p is not None:
            sumas[v] += p
            tot += p
    puntos[r['requisito'].strip()] = tot
votantes_validos = [v for v in votantes if sumas[v] > 0]
for v in votantes_validos:
    if abs(sumas[v] - 100) > 1e-6:
        avisos.append(f'Votación: {v} repartió {sumas[v]:g} puntos, no 100.')
if len(votantes_validos) < 3:
    avisos.append(f'Votación: {len(votantes_validos)} personas con votos (se piden al menos 3).')
ids_v = [i for i in ids if i in puntos]
pts = [puntos[i] for i in ids_v]
r_vot = rangos(pts, descendente=True) if pts else []
orden_vot = sorted(zip(ids_v, pts, r_vot), key=lambda t: (t[2], t[0]))
escribir_csv('votacion_orden.csv', ['requisito', 'puntos_totales', 'rango'],
             [[i, f'{p:g}', f'{r:g}'] for i, p, r in orden_vot])
if votantes_validos:
    por_id = {x['requisito'].strip(): x for x in vot}
    cuerpo = '\n'.join(
        f"{r:g} & {tex(i)} & " + ' & '.join(f"{(num(por_id[i].get(v)) or 0):g}" for v in votantes)
        + f" & {p:g} \\\\" for i, p, r in orden_vot)
    cab = 'Rango & ID & ' + ' & '.join(tex(v) for v in votantes) + ' & Total'
    escribir_tex('tabla_votacion.tex',
                 '\\begin{longtable}{@{}r l ' + 'r' * len(votantes) + ' r@{}}\n'
                 '\\caption{Puntos por votante y orden resultante}\\label{tab:votos}\\\\\n'
                 '\\toprule ' + cab + ' \\\\ \\midrule \\endfirsthead\n'
                 '\\toprule ' + cab + ' \\\\ \\midrule \\endhead\n'
                 + cuerpo + '\n\\bottomrule\n\\end{longtable}\n')
else:
    escribir_tex('tabla_votacion.tex',
                 '\\emph{Pendiente: completar datos/votacion.csv y ejecutar datos/calculos.py.}\n')

# ---------------- Spearman MoSCoW vs. votación ----------------
mos = {r['id'].strip(): ORDEN_MOSCOW.index(r['moscow'].strip().upper()[:1]) for r in completos}
comunes = [i for i in ids if i in mos and i in puntos and votantes_validos]
rho_txt, n_txt = 'pendiente', str(len(comunes))
filas_sp = []
if len(comunes) >= 3:
    r_m = rangos([mos[i] for i in comunes])
    r_v = rangos([puntos[i] for i in comunes], descendente=True)
    rho = pearson(r_m, r_v)
    d2 = sum((a - b) ** 2 for a, b in zip(r_m, r_v))
    n = len(comunes)
    rho_simple = 1 - 6 * d2 / (n * (n ** 2 - 1))
    rho_txt = f'{rho:.3f}' if rho is not None else 'indefinido'
    for i, a, b in zip(comunes, r_m, r_v):
        filas_sp.append([i, NOMBRE_MOSCOW[ORDEN_MOSCOW[mos[i]]], f'{a:g}', f'{puntos[i]:g}', f'{b:g}', f'{a - b:g}', f'{(a - b) ** 2:g}'])
    escribir_csv('spearman.csv', ['requisito', 'moscow', 'rango_moscow', 'puntos', 'rango_votacion', 'd', 'd2'], filas_sp)
    escribir_tex('tabla_spearman.tex', '\n'.join(' & '.join(tex(x) for x in f) + r' \\' for f in filas_sp)
                 + f"\n\\midrule\n & & & & & $\\sum d^2$ & {d2:g} \\\\")
    extra = f'\\newcommand{{\\SumaDcuadrado}}{{{d2:g}}}\\newcommand{{\\RhoSimple}}{{{rho_simple:.3f}}}'
else:
    escribir_tex('tabla_spearman.tex', r'-- & \emph{Pendiente} & & & & & \\')
    extra = r'\newcommand{\SumaDcuadrado}{pendiente}\newcommand{\RhoSimple}{pendiente}'

escribir_tex('valores.tex', '\n'.join([
    f'\\newcommand{{\\PorcentajeMust}}{{{pct_must:.1f}}}',
    f'\\newcommand{{\\NumParticipantesKano}}{{{len(participantes_kano)}}}',
    f'\\newcommand{{\\NumVotantes}}{{{len(votantes_validos)}}}',
    f'\\newcommand{{\\RhoSpearman}}{{{rho_txt}}}',
    f'\\newcommand{{\\NSpearman}}{{{n_txt}}}',
    extra, '']))

print('Cálculos terminados.')
print(f'  Must: {pct_must:.1f} % del esfuerzo')
print(f'  Kano: {len(participantes_kano)} participantes')
print(f'  Votación: {len(votantes_validos)} votantes')
print(f'  Spearman (MoSCoW vs. votación): rho = {rho_txt} con n = {n_txt}')
for a in avisos:
    print('  AVISO:', a)
