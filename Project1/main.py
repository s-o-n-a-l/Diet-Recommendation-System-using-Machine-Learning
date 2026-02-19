from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager

import datetime
from datetime import date
from kivymd.uix.behaviors import FakeRectangularElevationBehavior
from kivymd.color_definitions import colors, hue, palette
from kivymd.uix.floatlayout import MDFloatLayout
from kivy.core.window import Window
from kivy.core.text import LabelBase
from kivymd.uix.label import MDLabel
from kivy.clock import Clock
import json
import requests
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.button import MDFlatButton
from kivy.uix.widget import Widget
from kivymd.icon_definitions import md_icons

from kivymd.uix.dialog import MDDialog
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.vector import Vector
from kivy.graphics import Ellipse, Color, Rectangle
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from random import random
from math import atan2, sqrt, pow, degrees, sin, cos, radians
import matplotlib.pyplot as plt
from kivy.core.window import Window
from kivy.uix.carousel import Carousel
import ahpy



Window.size = (350, 580)

LabelBase.register(name="kaushan-script", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Kaushan_Script\KaushanScript-Regular.ttf")
LabelBase.register(name="open-sans", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Open_Sans\static\OpenSans\OpenSans-Regular.ttf")
LabelBase.register(name="OpenSans-Bold", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Open_Sans\static\OpenSans\OpenSans-Bold.ttf")
LabelBase.register(name="Poppins", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Poppins\Poppins-Regular.ttf")
LabelBase.register(name="Poppins-Bold", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Poppins\Poppins-Bold.ttf")
LabelBase.register(name="Poppins-SemiBold", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Poppins\Poppins-SemiBold.ttf")
LabelBase.register(name="Poppins-ExtraBold", fn_regular=r"C:\Users\Sarat\PycharmProjects\Project1-20220425T101019Z-001\Poppins\Poppins-ExtraBold.ttf")

def todo(self):
    early_breakfast_obesity_comparisons = {('Cranberries', 'Methi Jeera water'): 1, ('Cranberries', 'lukewarm lemon water'): 2, ('Cranberries', 'Turkish Apricots'): 48,
             ('Methi Jeera water', 'Cranberries'): 46, ('Methi Jeera water', 'lukewarm lemon water'): 2, ('Methi Jeera water', 'Turkish Apricots'): 48,
             ('lukewarm lemon water', 'Cranberries'): 46, ('lukewarm lemon water', 'Methi Jeera water'): 1, ('lukewarm lemon water', 'Turkish Apricots'): 48,
             ('Turkish Apricots', 'Cranberries'): 46, ('Turkish Apricots', 'Methi Jeera water'): 1, ('Turkish Apricots', 'lukewarm lemon water'): 2,
             }
    early_breakfast_obesity = ahpy.Compare(name='Food', comparisons=early_breakfast_obesity_comparisons, precision=3, random_index='saaty')
    print('early_breakfast_obesity')
    print(early_breakfast_obesity.target_weights)
    {'water': 0.327, 'soda': 0.19, 'coffee': 0.177, 'milk': 0.129, 'beer': 0.116, 'tea': 0.042, 'wine': 0.019}
    print(early_breakfast_obesity.consistency_ratio)

    screen_manager.get_screen("Todo").early.text = f"{early_breakfast_obesity}"




class TodoCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MHCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MDCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MCCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MACard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MSCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass


class BarCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class Content(BoxLayout):
    pass

class MenuCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class SnackCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DinnerCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DACard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DBCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DCCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DDCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DECard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class OACard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class OBCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class OCCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class ODCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class OECard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MOCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MJCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class MKCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class SSCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class SJCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class WWCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class EECard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class RRCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class TTCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class YYCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class QQCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class IICard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class OOCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class PPCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class AACard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class DZCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class FFCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class GGCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class HHCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class JJCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class LLCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class ZZCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class XXCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class CCCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class VVCard(FakeRectangularElevationBehavior, MDFloatLayout):
    pass

class Demo(ScreenManager):
    pass


class NutritionGuide(MDApp):

    def build(self):
        global screen_manager

        self.url = "https://test-b3624-default-rtdb.firebaseio.com/.json"

        screen_manager = ScreenManager()
        screen_manager.add_widget(Builder.load_file("pre-splash.kv"))
        screen_manager.add_widget(Builder.load_file("welcome.kv"))
        screen_manager.add_widget(Builder.load_file("signup.kv"))
        screen_manager.add_widget(Builder.load_file("login.kv"))
        screen_manager.add_widget(Builder.load_file("page.kv"))
        screen_manager.add_widget(Builder.load_file("menu.kv"))
        screen_manager.add_widget(Builder.load_file("state.kv"))
        screen_manager.add_widget(Builder.load_file("planoption.kv"))
        screen_manager.add_widget(Builder.load_file("PlanOptio.kv"))
        screen_manager.add_widget(Builder.load_file("PlanOpti.kv"))
        screen_manager.add_widget(Builder.load_file("kobesity.kv"))
        screen_manager.add_widget(Builder.load_file("kdiabetic.kv"))
        screen_manager.add_widget(Builder.load_file("kmaint.kv"))
        screen_manager.add_widget(Builder.load_file("Mmaint.kv"))
        screen_manager.add_widget(Builder.load_file("Mdiabetic.kv"))
        screen_manager.add_widget(Builder.load_file("Mobesity.kv"))
        screen_manager.add_widget(Builder.load_file("Pdiabetics.kv"))
        screen_manager.add_widget(Builder.load_file("Pmaint.kv"))

        screen_manager.add_widget(Builder.load_file("Pobesity.kv"))
        screen_manager.add_widget(Builder.load_file("mainscreen.kv"))
        screen_manager.add_widget(Builder.load_file("Pobesity.kv"))
        screen_manager.add_widget(Builder.load_file("mainscreen.kv"))
        screen_manager.add_widget(Builder.load_file("back.kv"))



        return screen_manager




    def BMR(self):
        Age = screen_manager.get_screen('page').ids.age.text
        Weight = screen_manager.get_screen('page').ids.age.text
        Height = screen_manager.get_screen('page').ids.age.text
        if Age.split() != 20 or Weight.split() != 5  or Height.split() != 7:
            screen_manager.get_screen('Pmaint').manager.current = 'Pmaint'
        else:
            print(Age, Weight, Height)





    def on_start(self):
        Clock.schedule_once(self.welcome, 9)

    def welcome(self, *args):
        screen_manager.current = "welcome"


    def page(self, *args):
        screen_manager.current = "page"

    def next(self):
        self.root.ids.slide.load_next(mode='next')



    def previous(self):
        self.root.ids.slide.previous()


    def menu(self, *args):
        submitage = screen_manager.get_screen('page').ids.age.text
        submitweight = screen_manager.get_screen('page').ids.weight.text
        submitheight = screen_manager.get_screen('page').ids.height.text


        if submitage.split() == [] or submitweight.split() == [] or submitheight.split() == []:
            cancel_btn_username_dialogue = MDFlatButton(text='Retry', on_release=self.close_username_dialog)
            self.dialog = MDDialog(title='Invalid Input', text='Please Enter a valid Input', size_hint=(0.7, 0.2),
                                   buttons=[cancel_btn_username_dialogue])
            self.dialog.open()
        else:
            print(submitage, submitweight, submitheight)
            submit_info = str(
                {f'\"{submitage}\":{{"Weight":\"{submitweight}\","Height":\"{submitheight}\"}}'})
            submit_info = submit_info.replace(".", "-")
            submit_info = submit_info.replace("\'", "")
            to_database = json.loads(submit_info)
            print((to_database))
            requests.patch(url=self.url, json=to_database)
            screen_manager.get_screen('menu').manager.current = 'menu'



    def check(self, checkbox, active):
        if active:
            print("Male")

    def check1(self, checkbox, active):
        if active:
            print("Female")

    def check2(self, checkbox, active):
        if active:
            print("Other")

    def check3(self, checkbox, active):
        if active:
            print("Sedentary")

    def check4(self, checkbox, active):
        if active:
            print("Lightly Active")

    def check5(self, checkbox, active):
        if active:
            print("Active")

    def check6(self, checkbox, active):
        if active:
            print("Very Active")

    def signup(self):
        signupEmail = screen_manager.get_screen('signup').ids.signup_email.text
        signupPassword = screen_manager.get_screen('signup').ids.signup_password.text
        signupUsername = screen_manager.get_screen('signup').ids.signup_username.text
        if signupEmail.split() == [] or signupPassword.split() == [] or signupUsername.split() == []:
            cancel_btn_username_dialogue = MDFlatButton(text='Retry', on_release=self.close_username_dialog)
            self.dialog = MDDialog(title='Invalid Input', text='Please Enter a valid Input', size_hint=(0.7, 0.2),
                                   buttons=[cancel_btn_username_dialogue])
            self.dialog.open()
        if len(signupUsername.split()) > 1:
            cancel_btn_username_dialogue = MDFlatButton(text='Retry', on_release=self.close_username_dialog)
            self.dialog = MDDialog(title='Invalid Username', text='Please enter username without space',
                                   size_hint=(0.7, 0.2), buttons=[cancel_btn_username_dialogue])
            self.dialog.open()
        else:
            print(signupEmail, signupPassword)
            signup_info = str(
                {f'\"{signupEmail}\":{{"Password":\"{signupPassword}\","Username":\"{signupUsername}\"}}'})
            signup_info = signup_info.replace(".", "-")
            signup_info = signup_info.replace("\'", "")
            to_database = json.loads(signup_info)
            print((to_database))
            requests.patch(url = self.url,json = to_database)
            screen_manager.get_screen('login').manager.current = 'login'
    auth = '52HjNCO6aiwWFafSIiejofSdTqQiVqwG4yjVrWii'



    def login(self):
        loginEmail = screen_manager.get_screen('login').ids.login_email.text
        loginPassword = screen_manager.get_screen('login').ids.login_password.text

        self.login_check = False
        supported_loginEmail = loginEmail.replace('.', '-')
        supported_loginPassword = loginPassword.replace('.', '-')
        request = requests.get(self.url + '?auth=' + self.auth)
        data = request.json()
        emails = set()
        for key, value in data.items():
            emails.add(key)
        if supported_loginEmail in emails and supported_loginPassword == data[supported_loginEmail]['Password']:
            self.username = data[supported_loginEmail]['Username']
            self.login_check = True
            screen_manager.get_screen('page').manager.current = 'page'
        else:
            print("user no longer exists")

    def close_username_dialog(self, obj):
        self.dialog.dismiss()

    def username_changer(self):
        if self.login_check:
            screen_manager.get_screen('mainscreen').ids.username_info.text = f"welcome {self.username}"




if __name__ == "__main__":
    NutritionGuide().run()
