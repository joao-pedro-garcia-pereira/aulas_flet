import flet as ft


def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(
            ft.Text("Para de ser curioso!!")
        )
    page.add(
        ft.Text("Teste de curiosidade"),
        ft.Image(
            src=f"images/curioso.png",
            height=300
        ),
        ft.Button(
            content="Não clique aqui",
            on_click=mostrar_mensagem
        )

    )

ft.run(main)