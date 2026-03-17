
import tkinter as tk
from tkinter import filedialog
import pandas as pd
import os

root = tk.Tk() 
root.withdraw()

ruta_archivo = filedialog.askopenfilename( 
    title="  seleccione un archivo excel",
    filetypes= [( "Archivos de excel", "*.xlsx *.xls")]


)

print ("Archibo seleccionado ", ruta_archivo)


if ruta_archivo:
    df = pd.read_excel(ruta_archivo)
    print(df.head())
else:
    print("No se seleciono ningun archivo")


seleccionar_columas = [ 
    'Posting Date' , 
    'Document No.', 
    'monto'

]

df_filtrado = df[seleccionar_columas].copy()
print (df_filtrado)


ruta_salida = filedialog.askdirectory(
        title="Seleccione la carpeta de salida"
    )

if ruta_salida:
    archivo_salida = os.path.join(ruta_salida, "Salida.xlsx")
    df_filtrado.to_excel(archivo_salida, index=False)

    print("Archivo guardado en:", archivo_salida)

else:
    print("No se seleccionó ningún archivo")


