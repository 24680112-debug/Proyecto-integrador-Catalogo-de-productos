import flet as ft

class ProductCard(ft.Container):
    def __init__(self, nombre, descripcion, precio, imagen):
        super().__init__()

        self.agregar = None

        self.width = 250
        self.border_radius = 15
        self.padding = 10
        self.bgcolor = "white"

        self.shadow = ft.BoxShadow(
            blur_radius=15,
            spread_radius=1,
            color="#dcdde1",
            offset=ft.Offset(3, 5)
        )

        self.on_hover = self.hover

        # Botón agregar
        self.boton_agregar = ft.ElevatedButton(
            "Agregar al carrito",
            bgcolor="#3742FA",
            color="white",
            height=35,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8)
            ),
            on_click=self.click_agregar
        )

        # Botón favorito
        self.favorito = ft.IconButton(
            icon=ft.Icons.FAVORITE_BORDER,
            icon_color="#ff4757"
        )

        self.content = ft.Column(
            spacing=8,
            controls=[

                ft.Container(
                    content=ft.Image(
                        src=f"/{imagen}",
                        width=230,
                        height=140,
                        fit="cover"
                    ),
                    border_radius=10,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS
                ),

                ft.Text(
                    nombre,
                    size=17,
                    weight="bold"
                ),

                ft.Text(
                    descripcion,
                    size=12,
                    color="#57606f"
                ),

                ft.Text(
                    f"$ {precio}",
                    size=16,
                    weight="bold",
                    color="#2ed573"
                ),

                ft.Row(
                    alignment="spaceBetween",
                    controls=[
                        self.favorito,
                        self.boton_agregar
                    ]
                )
            ]
        )

    def click_agregar(self, e):
        if self.agregar:
            self.agregar(e)

    def hover(self, e):
        if e.data == "true":
            self.scale = 1.03
            self.shadow = ft.BoxShadow(
                blur_radius=20,
                color="#b2bec3",
                offset=ft.Offset(4,6)
            )
        else:
            self.scale = 1
        self.update()