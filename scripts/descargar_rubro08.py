"""
descargar_rubro08.py
-------------------------------------------------------------------
Descarga los 6 archivos .xls de Consulta Amigable (MEF) que alimentan
historico-rubro08.html (Rubro 08: Impuestos Municipales) de la MPL y los guarda en xlsrubro08/.

MODO DE USO:
    python scripts/descargar_rubro08.py            -> descarga + push
    python scripts/descargar_rubro08.py --nogh     -> descarga sin push
MODO NUBE:
    python scripts/descargar_rubro08.py --headless --sin-pausa --nogh
Despues: python scripts/actualizar_json_rubro08.py  (en la nube: con --auto)

VERSION 3 (10-dic-2026): motor comun en scripts/mef_nube.py (ver ese archivo).
Cada archivo se valida con las MISMAS filas que luego lee actualizar_json_rubro08.py.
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

RUBRO = "IMPUESTOS MUNICIPALES"

ARCHIVOS = [
    {"nombre": "predial.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", "1: IMPUESTOS Y CONTRIBUCIONES"),
               ("Sub-Genérica", ": IMPUESTO A LA PROPIEDAD"),
               ("Detalle Sub-Genérica", "1: IMPUESTO SOBRE LA"),
               ("Específica", ": PREDIAL")],
     "boton_final_sin_fila": "Detalle Específica",
     "valida": {"rubro": RUBRO, "filas": [("inicia", "1: PREDIAL"),
                                           ("inicia", "2: PREDIAL - REGULARIZACIÓN")]}},

    {"nombre": "alcabala.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", "1: IMPUESTOS Y CONTRIBUCIONES"),
               ("Sub-Genérica", ": IMPUESTO A LA PROPIEDAD"),
               ("Detalle Sub-Genérica", "1: IMPUESTO SOBRE LA"),
               ("Específica", ": ALCABALA")],
     "boton_final_sin_fila": "Detalle Específica",
     "valida": {"rubro": RUBRO, "filas": [("inicia", "1: ALCABALA")]}},

    {"nombre": "patri_vehicular.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", "1: IMPUESTOS Y CONTRIBUCIONES"),
               ("Sub-Genérica", ": IMPUESTO A LA PROPIEDAD"),
               ("Detalle Sub-Genérica", "2: IMPUESTO SOBRE LA")],
     "boton_final_sin_fila": None,
     "valida": {"rubro": RUBRO, "filas": [("contiene", "IMPUESTO SOBRE LA PROPIEDAD NO INMUEBLE")]}},

    {"nombre": "imp_selec_espe.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", "1: IMPUESTOS Y CONTRIBUCIONES"),
               ("Sub-Genérica", "3: IMPUESTOS A LA PRODUCCION")],
     "boton_final_sin_fila": None,
     "valida": {"rubro": RUBRO, "filas": [("contiene", "IMPUESTOS A LA PRODUCCION Y EL CONSUMO")]}},

    {"nombre": "sanc_tributarias.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", "1: IMPUESTOS Y CONTRIBUCIONES"),
               ("Sub-Genérica", ": OTROS INGRESOS IMPOSITIVOS")],
     "boton_final_sin_fila": "Detalle Sub-Genérica",
     "valida": {"rubro": RUBRO, "filas": [("contiene", "MULTAS Y SANCIONES TRIBUTARIAS")]}},

    {"nombre": "intereses.xls",
     "pasos": [("Rubro", ": IMPUESTOS MUNICIPALES"),
               ("Genérica", ": OTROS INGRESOS"),
               ("Sub-Genérica", ": RENTAS DE LA PROPIEDAD"),
               ("Detalle Sub-Genérica", ": RENTAS DE LA PROPIEDAD FINANCIERA")],
     "boton_final_sin_fila": "Específica",
     "valida": {"rubro": RUBRO, "filas": [("inicia", "1: INTERESES")]}},
]

TAREAS = [mef.tarea_rubro(CFG, c) for c in ARCHIVOS]

if __name__ == "__main__":
    mef.correr(CFG, "Rubro 08 (Impuestos Municipales)", "xlsrubro08", TAREAS,
               mensaje_commit=f"Descargar XLS Rubro 08 - {mef.ahora():%d/%m/%Y}")
