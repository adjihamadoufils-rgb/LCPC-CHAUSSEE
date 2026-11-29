# LCPC CHAUSSEE - main.py
# Images : logo.jpg et profil.png (a placer a cote de main.py)

from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivymd.app import MDApp
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.dialog import MDDialog
import os

LOGO_FILE = "logo.jpg"
PROFIL_FILE = "profil.png"

KV = '''
ScreenManager:
    SplashScreen:
    LoginScreen:
    MenuScreen:
    DashboardScreen:

<SplashScreen>:
    name: "splash"
    MDBoxLayout:
        orientation: "vertical"
        spacing: 20
        padding: 40
        md_bg_color: 1, 1, 1, 1
        Widget:
        Image:
            source: "logo.jpg"
            size_hint: None, None
            size: 200, 200
            pos_hint: {"center_x": 0.5}
        MDLabel:
            text: "LCPC CHAUSSEE"
            halign: "center"
            font_style: "H4"
            bold: True
            theme_text_color: "Custom"
            text_color: 0.07, 0.2, 0.45, 1
            size_hint_y: None
            height: 40
        MDLabel:
            text: "Conception • Dimensionnement • Contrôle des chaussées"
            halign: "center"
            font_style: "Caption"
            size_hint_y: None
            height: 30
        MDLabel:
            text: "Chargement..."
            halign: "center"
            font_style: "Caption"
            size_hint_y: None
            height: 30
        Widget:

<LoginScreen>:
    name: "login"
    MDBoxLayout:
        orientation: "vertical"
        padding: 30
        spacing: 20
        md_bg_color: 1, 1, 1, 1
        Widget:
            size_hint_y: None
            height: 20
        Image:
            source: "logo.jpg"
            size_hint: None, None
            size: 140, 140
            pos_hint: {"center_x": 0.5}
        MDLabel:
            text: "Bienvenue"
            halign: "center"
            font_style: "H5"
            bold: True
            size_hint_y: None
            height: 40
        MDTextField:
            id: username
            hint_text: "Nom d'utilisateur"
            icon_right: "account"
            size_hint_x: 0.9
            pos_hint: {"center_x": 0.5}
        MDTextField:
            id: password
            hint_text: "Mot de passe"
            password: True
            icon_right: "lock"
            size_hint_x: 0.9
            pos_hint: {"center_x": 0.5}
        MDRaisedButton:
            text: "SE CONNECTER"
            pos_hint: {"center_x": 0.5}
            size_hint_x: 0.9
            md_bg_color: 0.07, 0.2, 0.45, 1
            on_release: app.login()
        MDTextButton:
            text: "Continuer sans compte"
            pos_hint: {"center_x": 0.5}
            on_release: app.root.current = "menu"
        Widget:

<MenuScreen>:
    name: "menu"
    MDBoxLayout:
        orientation: "vertical"
        MDTopAppBar:
            title: "LCPC CHAUSSEE"
            md_bg_color: 0.07, 0.2, 0.45, 1
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: 20
                spacing: 15
                size_hint_y: None
                height: self.minimum_height
                MDCard:
                    orientation: "horizontal"
                    padding: 15
                    spacing: 15
                    size_hint_y: None
                    height: 90
                    radius: [15, 15, 15, 15]
                    Image:
                        source: "profil.png"
                        size_hint: None, None
                        size: 60, 60
                    MDBoxLayout:
                        orientation: "vertical"
                        MDLabel:
                            text: "Adji - LCPC"
                            font_style: "Subtitle1"
                            bold: True
                        MDLabel:
                            text: "Technicien Chaussée"
                            font_style: "Caption"
                MDRaisedButton:
                    text: "NOUVELLE ÉTUDE"
                    size_hint_x: 1
                    md_bg_color: 0.07, 0.2, 0.45, 1
                    on_release: app.root.current = "dashboard"
                MDRaisedButton:
                    text: "MES PROJETS"
                    size_hint_x: 1
                    md_bg_color: 0.9, 0.45, 0.1, 1
                    on_release: app.show_projets()
                MDRaisedButton:
                    text: "CALCULS CHAUSSÉE"
                    size_hint_x: 1
                    md_bg_color: 0.1, 0.6, 0.4, 1
                    on_release: app.root.current = "dashboard"
                MDRaisedButton:
                    text: "PARAMÈTRES"
                    size_hint_x: 1
                    md_bg_color: 0.5, 0.5, 0.5, 1
                    on_release: app.show_settings()
                Image:
                    source: "logo.jpg"
                    size_hint: None, None
                    size: 100, 100
                    pos_hint: {"center_x": 0.5}

<DashboardScreen>:
    name: "dashboard"
    MDBoxLayout:
        orientation: "vertical"
        MDTopAppBar:
            title: "Tableau de bord"
            md_bg_color: 0.07, 0.2, 0.45, 1
            left_action_items: [["arrow-left", lambda x: setattr(app.root, "current", "menu")]]
        ScrollView:
            MDBoxLayout:
                orientation: "vertical"
                padding: 20
                spacing: 15
                size_hint_y: None
                height: self.minimum_height
                MDLabel:
                    text: "Calcul Rapide - Chaussée"
                    font_style: "H6"
                    bold: True
                    size_hint_y: None
                    height: 40
                MDTextField:
                    id: trafic
                    hint_text: "Trafic (véhicules / jour)"
                    input_filter: "int"
                MDTextField:
                    id: epaisseur
                    hint_text: "Épaisseur (cm)"
                    input_filter: "float"
                MDRaisedButton:
                    text: "CALCULER"
                    size_hint_x: 1
                    md_bg_color: 0.07, 0.2, 0.45, 1
                    on_release: app.calculer()
                MDLabel:
                    id: resultat
                    text: "Résultat : -"
                    halign: "center"
                    font_style: "Subtitle1"
                    size_hint_y: None
                    height: 40
                Image:
                    source: "logo.jpg"
                    size_hint: None, None
                    size: 80, 80
                    pos_hint: {"center_x": 0.5}
'''


class SplashScreen(Screen):
    pass


class LoginScreen(Screen):
    pass


class MenuScreen(Screen):
    pass


class DashboardScreen(Screen):
    pass


class LCPCApp(MDApp):
    dialog = None

    def build(self):
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"
        print(f"Logo existe: {os.path.exists(LOGO_FILE)}")
        print(f"Profil existe: {os.path.exists(PROFIL_FILE)}")
        sm = Builder.load_string(KV)
        Clock.schedule_once(lambda dt: setattr(sm, "current", "login"), 2.5)
        return sm

    def login(self):
        self.root.current = "menu"

    def show_projets(self):
        self.show_dialog(
            "Mes Projets",
            "Aucun projet pour le moment.\nCrée une Nouvelle Étude pour commencer.",
        )

    def show_settings(self):
        self.show_dialog(
            "Paramètres",
            f"Logo: {LOGO_FILE}\nProfil: {PROFIL_FILE}\nVersion: 1.0",
        )

    def calculer(self):
        screen = self.root.get_screen("dashboard")
        trafic = screen.ids.trafic.text
        ep = screen.ids.epaisseur.text
        if not trafic or not ep:
            screen.ids.resultat.text = "Remplis les 2 champs !"
            return
        try:
            t = float(trafic)
            e = float(ep)
        except ValueError:
            screen.ids.resultat.text = "Valeurs invalides"
            return
        # Formule provisoire : a remplacer par la vraie methode de dimensionnement
        res = e * 1.5 + (t / 1000)
        screen.ids.resultat.text = f"Résultat (indicatif) : {res:.2f}"

    def show_dialog(self, title, text):
        if not self.dialog:
            self.dialog = MDDialog(
                title=title,
                text=text,
                buttons=[MDRaisedButton(text="OK", on_release=lambda x: self.dialog.dismiss())],
            )
        else:
            self.dialog.title = title
            self.dialog.text = text
        self.dialog.open()


if __name__ == "__main__":
    LCPCApp().run()
