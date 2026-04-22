import flet as ft
from typing import Any
from app.services.transacciones_api_productos import list_products
from app.styles.estilos import Colors, Textos_estilos

def products_view(page: ft.Page) -> ft.Control:
    # 1. Definir columnas
    columnas = [
        ft.DataColumn(label=ft.Text("Nombre", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Cantidad", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Ingreso", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Min", style=Textos_estilos.H4)),
        ft.DataColumn(label=ft.Text("Max", style=Textos_estilos.H4)),
    ]

    # 2. Inicializar la tabla vacía para evitar errores de renderizado
    tabla = ft.DataTable(
        columns=columnas,
        rows=[], # Se llenará después
        width=900,
        heading_row_height=60,
        heading_row_color=ft.Colors.BLUE_100,
        data_row_max_height=60,
        data_row_min_height=48
    )

    total_text = ft.Text(
        "Total de productos: 0",
        style=Textos_estilos.H4,
        color=ft.Colors.BLACK
    )

    # 3. Función para cargar datos (Evita que la UI se congele)
    def cargar_datos():
        try:
            data = list_products(limit=200, offset=0)
            productos = data.get("productos", []) or []
            
            filas = []
            for p in productos:
                filas.append(
                    ft.DataRow(
                        cells=[
                            # Usamos .get con valores por defecto para evitar celdas vacías
                            ft.DataCell(ft.Text(str(p.get("name", "Sin nombre")))),
                            ft.DataCell(ft.Text(str(p.get("quantity", "0")))),
                            ft.DataCell(ft.Text(str(p.get("ingreso_date", "")))),
                            ft.DataCell(ft.Text(str(p.get("min_stock", "0")))),
                            ft.DataCell(ft.Text(str(p.get("max_stock", "0")))),
                        ]
                    )
                )
            
            # Actualizamos los controles con los datos reales
            tabla.rows = filas
            total_text.value = f"Total de productos: {len(productos)}"
            page.update() # 👈 CRUCIAL: Notifica a Flet que los datos cambiaron

        except Exception as ex:
            print(f"Error cargando productos: {ex}")

    # 4. Construcción de la Interfaz
    btn_nuevo = ft.ElevatedButton( # Cambiado a ElevatedButton para mejor estilo
        "Nuevo registro",
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE
    )

    contenido = ft.Column(
        spacing=25,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            btn_nuevo,
            total_text,
            ft.Container(
                content=tabla,
                padding=10,
                bgcolor=ft.Colors.GREY_100,
                border_radius=10
            )
        ]
    )

    tarjeta = ft.Container(
        content=contenido,
        padding=25,
        border_radius=15,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(
            blur_radius=15,
            color=ft.Colors.BLACK26
        )
    )

    # Ejecutar la carga de datos
    cargar_datos()

    return tarjeta
