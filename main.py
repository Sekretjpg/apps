from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

# Установим размер окна для тестирования на компьютере (опционально)
Window.size = (400, 600)

class CounterApp(App):
    # Инициализируем счетчик
    clicks = 0

    def build(self):
        # 1. Создаем главный контейнер (Вертикальный макет)
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=20)

        # 2. Создаем виджет для отображения счета
        self.count_label = Label(
            text=f"Количество кликов: {self.clicks}",
            font_size='32sp',
            size_hint=(1, 0.8) # Занимает 80% места по высоте
        )

        # 3. Создаем кнопку
        self.click_button = Button(
            text="Нажми меня!",
            font_size='40sp',
            size_hint=(1, 0.2) # Занимает 20% места по высоте
        )

        # 4. Привязываем метод 'on_button_press' к событию нажатия кнопки
        self.click_button.bind(on_press=self.on_button_press)

        # 5. Добавляем виджеты в главный контейнер
        main_layout.add_widget(self.count_label)
        main_layout.add_widget(self.click_button)

        return main_layout

    def on_button_press(self, instance):
        """Обрабатывает нажатие кнопки: увеличивает счетчик и обновляет текст."""
        self.clicks += 1
        self.count_label.text = f"Количество кликов: {self.clicks}"
        print(f"Клик! Текущий счет: {self.clicks}") # Вывод в консоль

# Запуск приложения
if __name__ == '__main__':
    CounterApp().run()