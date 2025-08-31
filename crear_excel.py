import pandas as pd
import os

# Leer el archivo CSV
df = pd.read_csv('ejemplo_obras.csv')

# Guardar como Excel
df.to_excel('ejemplo_obras.xlsx', index=False)

print("Archivo ejemplo_obras.xlsx creado exitosamente")
print(f"Ubicación: {os.path.abspath('ejemplo_obras.xlsx')}")
