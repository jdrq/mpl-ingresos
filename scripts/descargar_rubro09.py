"""
descargar_rubro09.py
-------------------------------------------------------------------
Descarga los 5 archivos .xls de Consulta Amigable (MEF) que alimentan
historico-rubro09.html (Rubro 09: Recursos Directamente Recaudados) de la MPL y los guarda
en xlsrubro09/.

Nota: derechos_adm.xls cubre 5 de los 9 conceptos del JSON en un solo archivo (el portal muestra
esas filas juntas en el nivel "Detalle Sub-Genérica"), por eso son 5 archivos y no 9.

MODO DE USO:
    python scripts/descargar_rubro09.py            -> descarga + push
    python scripts/descargar_rubro09.py --nogh     -> descarga sin push
MODO NUBE:
    python scripts/descargar_rubro09.py --headless --sin-pausa --nogh
Despues: python scripts/actualizar_json_rubro09.py  (en la nube: con --auto)

VERSION 3 (10-dic-2026): motor comun en scripts/mef_nube.py (ver ese archivo).
Cada archivo se valida con las MISMAS filas que luego lee actualizar_json_rubro09.py.
"""
import mef_nube as mef

ANIO = "2026"   # FIJO a proposito: se cambia a mano en enero, junto con el dashboard

CFG = mef.crear_config(
    anio=ANIO, codigo="140301-301238", siglas="Municipalidad Provincial de Lambayeque",
    pasos_muni=[
        ("Nivel de Gobierno", "M: GOBIERNOS LOCALES"),
        ("Gob.Loc./Mancom.",  "M: MUNICIPALIDADES"),
        ("Departamento",      ": LAMBAYEQUE"),
        ("Municipalidad",     "140301-301238: MUNICIPALIDAD"),
    ])

RUBRO = "RECURSOS DIRECTAMENTE RECAUDADOS"

ARCHIVOS = [
    {"nombre": "venta_bienes.xls",
     "pasos": [("Rubro", "09: RECURSOS DIRECTAMENTE"),
               ("Genérica", "3: VENTA DE BIENES Y"),
               ("Sub-Genérica", "1: VENTA DE BIENES")],
     "boton_final_sin_fila": "Detalle Sub-Genérica",
     "valida": {"rubro": RUBRO, "filas": [("contiene", "VENTA DE BIENES AGRICOLAS Y FORESTALES")]}},

    {"nombre": "derechos_adm.xls",
     "pasos": [("Rubro", "09: RECURSOS DIRECTAMENTE"),
               ("Genérica", "3: VENTA DE BIENES Y"),
               ("Sub-Genérica", "2: DERECHOS Y TASAS")],
     "boton_final_sin_fila": "Detalle Sub-Genérica",
     "valida": {"rubro": RUBRO, "filas": [
         ("contiene", "DERECHOS ADMINISTRATIVOS GENERALES"),
         ("contiene", "DERECHOS ADMINISTRATIVOS DE VIVIENDA Y CONSTRUCCION"),
         ("contiene", "DERECHOS ADMINISTRATIVOS DE TRANSPORTES Y COMUNICACIONES"),
         ("contiene", "DERECHOS ADMINISTRATIVOS DE INDUSTRIA Y COMERCIO"),
         ("contiene", "OTROS DERECHOS ADMINISTRATIVOS")]}},

    {"nombre": "otro_prest_servicios.xls",
     "pasos": [("Rubro", "09: RECURSOS DIRECTAMENTE"),
               ("Genérica", "3: VENTA DE BIENES Y"),
               ("Sub-Genérica", ": VENTA DE SERVICIOS")],
     "boton_final_sin_fila": "Detalle Sub-Genérica",
     "valida": {"rubro": RUBRO, "filas": [("contiene", "OTROS INGRESOS POR PRESTACION DE SERVICIOS")]}},

    {"nombre": "infr_transito.xls",
     "pasos": [("Rubro", "09: RECURSOS DIRECTAMENTE"),
               ("Genérica", ": OTROS INGRESOS"),
               ("Sub-Genérica", "2: MULTAS Y SANCIONES NO"),
               ("Detalle Sub-Genérica", "1: MULTAS Y SANCIONES NO")],
     "boton_final_sin_fila": "Específica",
     "valida": {"rubro": RUBRO, "filas": [("inicia", "5: DE TRANSPORTE")]}},

    {"nombre": "intereses.xls",
     "pasos": [("Rubro", "09: RECURSOS DIRECTAMENTE"),
               ("Genérica", ": OTROS INGRESOS"),
               ("Sub-Genérica", ": RENTAS DE LA PROPIEDAD"),
               ("Detalle Sub-Genérica", ": RENTAS DE LA PROPIEDAD FINANCIERA")],
     "boton_final_sin_fila": "Específica",
     "valida": {"rubro": RUBRO, "filas": [("inicia", "1: INTERESES")]}},
]

TAREAS = [mef.tarea_rubro(CFG, c) for c in ARCHIVOS]

if __name__ == "__main__":
    mef.correr(CFG, "Rubro 09 (Recursos Directamente Recaudados)", "xlsrubro09", TAREAS,
               mensaje_commit=f"Descargar XLS Rubro 09 - {mef.ahora():%d/%m/%Y}")
