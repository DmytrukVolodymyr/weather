from kivymd.app import MDApp
from kivymd.uix.label import MDLabel
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen



class WeatherApp(MDApp):
    def build(self):
        return MDLabel(text="Hello, World", halign="center")


WeatherApp().run()
