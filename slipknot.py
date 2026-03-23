import flet as ft

def main(page: ft.Page):
    def entrar_rock(e):
        page.add(
            ft.Text("você oficialmente está no rock")
        )
    page.add(
        ft.Text("tome está camisa de presente, para você poder entrar no rock"),
        ft.Image(
            src="images/slipknot-camisa.jpg",
            height=200
        ),
        ft.Button(
            content="clique para entrar no rock",
            on_click=entrar_rock
        )
    )
    
ft.run(main)