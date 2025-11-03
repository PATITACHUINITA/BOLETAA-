import flet as ft

def main(page: ft.Page):
    page.title = "Boleta de calificaciones"
    page.bgcolor = "purple"
    page.window_width = 1600
    page.window_height = 600

    # Lista de alumnos
    lista_alumnos = ft.Dropdown(
        width=300,
        label="Alumnos",
        options=[
            ft.dropdown.Option("Juan Manuel Martínez"),
            ft.dropdown.Option("María Fernanda Pérez"),
            ft.dropdown.Option("José Luis González"),
            ft.dropdown.Option("Ana María Sánchez"),
            ft.dropdown.Option("Pedro Pérez Pérez"),
        ],
    )

    # Dropdowns de materias
    esp = ft.Dropdown(width=180, label="Español", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    mat = ft.Dropdown(width=180, label="Matemáticas", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    ing = ft.Dropdown(width=180, label="Inglés", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    info = ft.Dropdown(width=180, label="Informática", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    hist = ft.Dropdown(width=180, label="Historia", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    geo = ft.Dropdown(width=180, label="Geografía", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])
    hum = ft.Dropdown(width=180, label="Humanidades", options=[ft.dropdown.Option(str(i)) for i in range(10, 101, 10)])

    label_promedio = ft.Text(value="", size=20, color="white")

    # Tabla de calificaciones
    tabla_calificaciones = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("Alumno")),
            ft.DataColumn(label=ft.Text("Español")),
            ft.DataColumn(label=ft.Text("Matemáticas")),
            ft.DataColumn(label=ft.Text("Inglés")),
            ft.DataColumn(label=ft.Text("Informática")),
            ft.DataColumn(label=ft.Text("Historia")),
            ft.DataColumn(label=ft.Text("Geografía")),
            ft.DataColumn(label=ft.Text("Humanidades")),
            ft.DataColumn(label=ft.Text("Promedio")),
        ],
        rows=[]
    )

    # Función para calcular promedio
    def calcular_promedio(e):
        notas = [
            int(esp.value or 0),
            int(mat.value or 0),
            int(ing.value or 0),
            int(info.value or 0),
            int(hist.value or 0),
            int(geo.value or 0),
            int(hum.value or 0),
        ]
        promedio = sum(notas) / len(notas)
        label_promedio.value = f"{promedio:.2f}"

        nueva_fila = ft.DataRow(
            cells=[
                ft.DataCell(ft.Text(lista_alumnos.value or "")),
                ft.DataCell(ft.Text(esp.value or "")),
                ft.DataCell(ft.Text(mat.value or "")),
                ft.DataCell(ft.Text(ing.value or "")),
                ft.DataCell(ft.Text(info.value or "")),
                ft.DataCell(ft.Text(hist.value or "")),
                ft.DataCell(ft.Text(geo.value or "")),
                ft.DataCell(ft.Text(hum.value or "")),
                ft.DataCell(ft.Text(f"{promedio:.2f}")),
            ]
        )
        tabla_calificaciones.rows.append(nueva_fila)
        page.update()

    # Botón de acción
    boton_calcular = ft.ElevatedButton(
        text="Calcular Promedio",
        on_click=calcular_promedio,
        bgcolor="white",
        color="black",
    )

    # Acomodar los dropdowns de forma ordenada y adaptable
    fila_dropdowns = ft.ResponsiveRow(
        controls=[
            ft.Container(lista_alumnos, col={"xs": 12, "sm": 6, "md": 4, "lg": 3}),
            ft.Container(esp, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(mat, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(ing, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(info, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(hist, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(geo, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
            ft.Container(hum, col={"xs": 6, "sm": 4, "md": 2, "lg": 2}),
        ],
        spacing=15,
        run_spacing=15,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    fila_boton = ft.Row(
        [boton_calcular, label_promedio],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20,
    )

    # Agregar todo a la página
    page.add(
        ft.Column(
            [
                fila_dropdowns,
                fila_boton,
                tabla_calificaciones,
            ],
            spacing=25,
            alignment=ft.MainAxisAlignment.CENTER,
        )
    )

ft.app(target=main, view=ft.WEB_BROWSER)
