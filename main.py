import flet as ft


def main(page: ft.Page):
    page.title = "Flet counter example"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    def on_btn_click(e):
        btn_change.content = "눌렸습니다"
        page.update()

    text_hello = ft.Text("안녕하세요")
    btn_change = ft.Button("눌러 주세요", on_click=on_btn_click)

    page.add(
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                text_hello,
                btn_change,
            ],
        )
    )


if __name__ == "__main__":
    ft.run(main)
