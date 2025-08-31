import pandas as pd

# Crear datos de ejemplo
data = {
    'ITEM': [1, 2, 3, 4, 5],
    'NOMBRE': ['Puente Test', 'Viaducto Test', 'Paso Test', 'Túnel Test', 'Muro Test'],
    'SUBTRAMO': ['Tramo A', 'Tramo B', 'Tramo A', 'Tramo C', 'Tramo B'],
    'HABILITADO': ['Sí', 'No', 'Sí', 'Sí', 'No'],
    'ESTATUS': ['Construido', 'En Construcción', 'Finalizado', 'No Habilitado', 'No Comenzado'],
    'AVANCE': [100, 75, 100, 0, 0],
    'OBSERVACIONES': ['Completado', 'En progreso', 'Terminado', 'Pendiente', 'Sin iniciar']
}

df = pd.DataFrame(data)
df.to_excel('obras_test.xlsx', index=False)
print("Archivo Excel creado: obras_test.xlsx")
