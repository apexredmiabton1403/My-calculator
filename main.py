from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
import math

class CalcApp(App):
    def build(self):
        self.expr = ""
        
        main = BoxLayout(orientation='vertical', padding=10, spacing=5)
        
        self.label = Label(text="0", font_size='40sp', halign='right', valign='middle', color=(1,1,1,1))
        self.label.bind(size=self.label.setter('text_size'))
        main.add_widget(self.label)
        
        grid = GridLayout(cols=4, spacing=5)
        
        buttons = [
            'C', '(', ')', '/',
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+',
            '0', '.', '=', '='
        ]
        
        for text in buttons:
            btn = Button(text=text, font_size='20sp')
            if text == '=':
                btn.background_color = (0.16, 0.38, 1, 1)
                btn.bind(on_press=self.calc)
            elif text == 'C':
                btn.background_color = (0.8, 0.2, 0.2, 1)
                btn.bind(on_press=self.clear)
            else:
                btn.bind(on_press=self.press)
            grid.add_widget(btn)
        
        main.add_widget(grid)
        return main

    def press(self, instance):
        if self.label.text == "0" or self.label.text == "Error":
            self.label.text = ""
        self.label.text += instance.text

    def clear(self, instance):
        self.label.text = "0"

    def calc(self, instance):
        try:
            res = eval(self.label.text)
            self.label.text = str(res)
        except:
            self.label.text = "Error"

if __name__ == "__main__":
    CalcApp().run()
