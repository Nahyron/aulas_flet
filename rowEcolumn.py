import flet as ft


#colocar o scroll
# def main(page: ft.Page):
#     page.scroll = ft.ScrollMode.AUTO
#     page.scroll = ft.ScrollMode.ALWAYS

#     for i in range(100):
#         page.add(ft.Text(f"Item {i}"))

# def main(page: ft.Page):
        # page.add(
        #     ft.Column(
        #         controls=[
        #             ft.Text(f"Item [I]") for i in range(100)
        #         ],
        #         height=300,
        #         scroll=ft.ScrollMode.ALWAYS
        #     )
        # )


def main(page: ft.Page):
    page.add(
        ft.Column([
            ft.Text("Titulo do App", size=22, weight="bold"),
            ft.Row([
                ft.ElevatedButton("Botão 1"),
                ft.ElevatedButton("Botão 2"),
                ft.ElevatedButton("Botão 3"),
            ], spacing=10),
            ft.Text("Rodapé do app")
        ], spacing=20)
    )
   
ft.run(main)
