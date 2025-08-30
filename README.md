# Dashboard de Obras de Arte

Un dashboard interactivo para el control y seguimiento de obras de arte en construcción.

## Características

- 📊 **Dashboard interactivo** con tarjetas de estadísticas en tiempo real
- 📁 **Carga de archivos Excel** (.xlsx, .xls) 
- ✏️ **Edición en línea** de todos los campos de la tabla
- 📈 **Porcentajes de avance** con formato automático (0-100%)
- 🗂️ **Múltiples sectores** (2000, 3000, 5000+6000)
- 💾 **Exportación** a Excel e imagen PNG
- 🔄 **Actualización automática** de estadísticas

## Archivos principales

- `obras_de_arte.html` - Dashboard principal con todas las funcionalidades
- `dashboard_v2.html` - Versión alternativa del dashboard
- `dashboard.html` - Dashboard base
- `index.html` - Página de redirección

## Cómo usar

1. Abrir un servidor local: `python -m http.server 8000`
2. Navegar a `http://localhost:8000`
3. Cargar archivo Excel usando el botón "Seleccionar archivo"
4. Editar datos haciendo clic en el botón de editar (✎)
5. Exportar resultados usando los botones de exportación

## Tecnologías utilizadas

- HTML5 / CSS3 / JavaScript
- SheetJS para manejo de archivos Excel
- html2canvas para exportación de imágenes
- Material Design Icons
- Google Fonts (Inter)

## Funcionalidades del Dashboard

### Tarjetas de Estadísticas
- **Total Obras de Arte**: Contador automático de filas
- **Obras Habilitadas**: Obras marcadas como "Sí"
- **Obras Ejecutadas**: Obras con estatus "Completado"  
- **Obras Pendientes**: Obras no completadas

### Tabla Editable
- Edición en línea de todos los campos
- Validación automática de porcentajes (0-100%)
- Dropdowns para campos específicos (Habilitado, Estatus)
- Eliminación de filas con confirmación

### Importación/Exportación
- Carga de archivos Excel con conversión automática
- Exportación a Excel preservando el formato
- Exportación a imagen PNG del dashboard completo

## Actualizaciones Recientes

- ✅ Corrección del formato de porcentajes (decimal a entero)
- ✅ Actualización automática de tarjetas al editar
- ✅ Validación de rangos de porcentajes (0-100%)
- ✅ Mejora en la funcionalidad de edición de campos
- ✅ Interfaz responsive con Material Design

---

Desarrollado para el control eficiente de obras de arte en proyectos de construcción.
