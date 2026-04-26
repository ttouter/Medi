import flet as ft

def alta_trabajadores_view(page: ft.Page, volver):

    nombre = ft.TextField(label="Nombre(s)", expand=True)
    ap_paterno = ft.TextField(label="Apellido Paterno", expand=True)
    ap_materno = ft.TextField(label="Apellido Materno", expand=True)

    fecha_nac = ft.TextField(label="Fecha de Nacimiento", hint_text="DD/MM/AAAA", read_only=True)

    def seleccionar_fecha(e):
        date_picker.open = True
        page.update()

    def cambiar_fecha(e):
        if date_picker.value:
            fecha_nac.value = str(date_picker.value.date())
            fecha_ingreso.value = str(date_picker.value.date())
        page.update()

    date_picker = ft.DatePicker(on_change=cambiar_fecha)
    page.overlay.append(date_picker)

    btn_fecha_nac = ft.IconButton(
        icon=ft.Icons.CALENDAR_MONTH,
        on_click=seleccionar_fecha
    )

    btn_fecha_ingre = ft.IconButton(
        icon=ft.Icons.CALENDAR_MONTH,
        on_click=seleccionar_fecha
    )

    genero = ft.Dropdown(
        label="Género",
        options=[
            ft.dropdown.Option("Masculino"),
            ft.dropdown.Option("Femenino"),
        ],
    )

    curp = ft.TextField(label="CURP")
    rfc = ft.TextField(label="RFC")

    direccion = ft.TextField(label="Dirección completa", multiline=True)

    telefono = ft.TextField(label="Teléfono")
    correo = ft.TextField(label="Correo electrónico")

    puesto = ft.Dropdown(
        label="Puesto",
        options=[
            ft.dropdown.Option("Médico General"),
            ft.dropdown.Option("Recepcionista"),
            ft.dropdown.Option("Administrador"),
            ft.dropdown.Option("Mantenimiento"),
        ],
    )

    cedula = ft.TextField(label="Cédula Profesional", disabled=True)

    turno = ft.Dropdown(
        label="Turno",
        options=[
            ft.dropdown.Option("Matutino"),
            ft.dropdown.Option("Vespertino"),
            ft.dropdown.Option("Nocturno"),
            ft.dropdown.Option("Mixto"),
        ],
    )

    fecha_ingreso = ft.TextField(label="Fecha de Ingreso", hint_text="DD/MM/AAAA", read_only=True)

    def cambiar_puesto(e):
        if puesto.value == "Médico General":
            cedula.disabled = False
        else:
            cedula.disabled = True
            cedula.value = ""
        page.update()

    # 👇 IMPORTANTE para tu versión de Flet
    puesto.on_select = cambiar_puesto

    mensaje = ft.Text()

    def guardar(e):
        mensaje.value = "Datos guardados correctamente"
        mensaje.color = "green"
        page.update()

    btn_guardar = ft.ElevatedButton(
        "Guardar",
        icon=ft.Icons.SAVE,
        on_click=guardar
    )

    return ft.View(
        route="/alta_trabajadores",
        controls=[
            ft.Container(
                expand=True,
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Card(
                                    elevation=5,
                                    content=ft.Container(
                                        width=900,
                                        padding=25,
                                        content=ft.Column(
                                            [
                                                ft.Text("Registro de Personal Médico", size=26, weight="bold"),

                                                ft.Divider(),

                                                # -------- DATOS PERSONALES --------
                                                ft.Text("Datos Personales", weight="bold"),
                                                ft.Row([nombre, ap_paterno, ap_materno]),
                                                ft.Row([fecha_nac, btn_fecha_nac, genero]),
                                                ft.Row([curp, rfc]),
                                                direccion,
                                                ft.Row([telefono, correo]),

                                                ft.Divider(),

                                                # -------- DATOS PROFESIONALES --------
                                                ft.Text("Datos Profesionales", weight="bold"),
                                                ft.Row([puesto, cedula]),
                                                ft.Row([turno, fecha_ingreso, btn_fecha_ingre]),

                                                ft.Row(
                                                    [
                                                        btn_guardar,
                                                        ft.ElevatedButton("Volver", on_click=volver)
                                                    ],
                                                    alignment=ft.MainAxisAlignment.END
                                                ),

                                                mensaje
                                            ],
                                            spacing=15
                                        )
                                    )
                                )
                            ],
                            alignment=ft.MainAxisAlignment.CENTER
                        )
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    expand=True
                )
            )
        ]
    )