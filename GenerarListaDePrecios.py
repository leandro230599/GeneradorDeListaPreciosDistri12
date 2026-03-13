import csv
from datetime import datetime
from collections import defaultdict
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Spacer, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def pulse_enter():
    input("\nPulsa ENTER para continuar con la ejecucion del script y generar la lista de precios en PDF...")

def ejecucion():
    archivo = "Precios.csv"

    categorias = defaultdict(lambda: defaultdict(list))
    
    categoria_alta_map = {
        "ADEREZOS":"ALMACEN",
        "ARROCES":"ALMACEN",
        "YERBAS":"ALMACEN",
        
        "AGUAS":"BEBIDAS",
        "CERVEZA":"BEBIDAS",
        "ESPUMANTE":"BEBIDAS",
        "SABORIZADO":"BEBIDAS",
        "JUGO":"BEBIDAS",
        "APERITIVO":"BEBIDAS",
        "ENERGIZANTE":"BEBIDAS",
        "GASEOSA":"BEBIDAS",
        "BAR":"BEBIDAS",
        "VINO":"BEBIDAS",
        "WHISKY":"BEBIDAS",
        
    }

    with open(archivo, encoding="gb18030") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            
            subcategoria = row[header.index("商品附加信息")].strip()
            producto = row[header.index("物价牌打印商品名称")].strip()
            bulto = row[header.index("规格")]
            precio_bulto = row[header.index("零售价")]
            
            if not producto:
                continue

            if not subcategoria:
                subcategoria = "GENERAL"

            categoria_alta=categoria_alta_map.get(subcategoria,"GENERAL")

            try:
                bulto = float(bulto)
                precio_bulto = float(precio_bulto)
                if bulto <= 0 or precio_bulto <= 0:
                    continue
            except:
                continue

            precio_unidad = precio_bulto / bulto

            categorias[categoria_alta][subcategoria].append([
                producto,
                int(bulto),
                f"${precio_bulto:.0f}",
                f"${precio_unidad:.0f}"
            ])

    elementos = []
    
    styles = getSampleStyleSheet()
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    titulo_fecha = Paragraph(f"<b>Lista de precios - Generado el {fecha}</b>", styles["Title"])
    elementos.append(titulo_fecha)
    elementos.append(Spacer(1,20))

    col_widths = [300,50,110,110]

    for categoria_alta, subcats in sorted(categorias.items()):
        cat_table = Table([[categoria_alta]], colWidths=[sum(col_widths)])

        cat_table.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,-1),colors.darkred),
            ("TEXTCOLOR",(0,0),(-1,-1),colors.white),
            ("ALIGN",(0,0),(-1,-1),"CENTER"),
            ("FONTSIZE",(0,0),(-1,-1),14),
            ("GRID",(0,0),(-1,-1),1,colors.black)
        ]))

        elementos.append(cat_table)
        elementos.append(Spacer(1,10))

        for subcat, productos in sorted(subcats.items()):

            subcat_table = Table([[subcat]], colWidths=[sum(col_widths)])

            subcat_table.setStyle(TableStyle([
                ("BACKGROUND",(0,0),(-1,-1),colors.lightgrey),
                ("ALIGN",(0,0),(-1,-1),"CENTER"),
                ("GRID",(0,0),(-1,-1),0.5,colors.black)
            ]))

            elementos.append(subcat_table)

            tabla = [["Producto","Bulto","Precio Bulto","Precio Unidad"]]

            for p in productos:
                tabla.append(p)

            t = Table(tabla, colWidths=col_widths)

            t.setStyle(TableStyle([
                ("BACKGROUND",(0,0),(-1,0),colors.grey),
                ("TEXTCOLOR",(0,0),(-1,0),colors.white),
                ("ALIGN",(0,0),(-1,-1),"CENTER"),
                ("GRID",(0,0),(-1,-1),0.5,colors.grey)
            ]))

            elementos.append(t)
            elementos.append(Spacer(1,15))

    pdf = SimpleDocTemplate("lista_precios.pdf", pagesize=A4)

    pdf.build(elementos)
    
print("Script desarrollado por Leandro Lopez")
print("Para la correcta ejecucion del script, el archivo de precios debe estar en el escritorio y debe llamarse Precios.csv, y el PDF de la lista se generara ahi")
print("Tambien si tenes una lista de precios ya generada con este programa, en el escritorio, generara problemas, para la correcta ejecucion, mantene cerrado el PDF previo o mantenelo en otra carpeta, ya que sino habra error por querer modificar algo ya abierto")
ejecuto = False
while not ejecuto:
    pulse_enter()
    try:
        ejecucion()
        ejecuto = True
    except:
        print("Hubo un error, recorda cumplir con las instrucciones de uso mencionadas arriba")
    
