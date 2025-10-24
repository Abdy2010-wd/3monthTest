import flet as ft

def main(page: ft.Page):
    page.title = "Список покупок"
    page.window_width = 400
    page.window_height = 500

    items_list = ft.Column() 
    
    def add_item(e):
        if not item_input.value.strip():
            return

        checkbox = ft.Checkbox(label=item_input.value)
        row = ft.Row(alignment="spaceBetween")

        delete_btn = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color="red",
            tooltip="Удалить",
            on_click=lambda e: delete_item(row)
        )

        row.controls = [checkbox, delete_btn]
        items_list.controls.append(row)

        # Очистка поля ввода
        item_input.value = ""
        page.update()

    def delete_item(row):
        items_list.controls.remove(row)
        page.update()

    item_input = ft.TextField(label="Новый товар", width=250)
    add_button = ft.ElevatedButton("Добавить", on_click=add_item)

    page.add(
        ft.Text("🛒 Список покупок", size=24, weight="bold"),
        ft.Row([item_input, add_button]),
        items_list
    )

# Запуск приложения
ft.app(target=main)
