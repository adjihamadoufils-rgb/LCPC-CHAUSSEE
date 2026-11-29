# LCPC CHAUSSEE V7.1 - 20 FICHES D'ESSAIS - CORRIGE
# Bugs corrigés: N°10 Densité à sable + N°19 Béton (37.8 MPa)
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
import shutil

BLEU = (0.06, 0.16, 0.27, 1)
JAUNE = (1, 0.76, 0, 1)
BLANC = (1,1,1,1)
VERT = (0.2,0.7,0.3,1)

# ================= 20 ESSAIS - V7.1 CORRIGE =================
ESSAIS = {
 1: ("Teneur en eau", "NF P 94-050", [("Masse totale humide a (g)", "a"), ("Masse totale seche b (g)", "b"), ("Masse tare c (g)", "c")], "w = (a-b)/(b-c)*100"),
 2: ("Masse volumique apparente", "NF P 94-053", [("Masse echantillon (g)", "m"), ("Volume (cm3)", "v")], "rho = m / v"),
 3: ("Analyse granulometrique", "NF P 94-056", [("% passant 0.08 mm", "p008"), ("% passant 2 mm", "p2"), ("% passant 10 mm", "p10"), ("D60 (mm)", "d60"), ("D10 (mm)", "d10")], "Cu = D60/D10"),
 4: ("Limites d'Atterberg", "NF P 94-051", [("Limite liquidite LL (%)", "ll"), ("Limite plasticite LP (%)", "lp")], "IP = LL - LP"),
 5: ("Equivalent de sable", "NF EN 933-8", [("Hauteur sable h1 (mm)", "h1"), ("Hauteur totale h2 (mm)", "h2")], "ES = h1/h2*100"),
 6: ("Proctor Modifie", "NF P 94-093", [("Densite seche max OPM (t/m3)", "dmax"), ("Wopt (%)", "wopt"), ("Densite site (t/m3)", "dsite")], "Compacite = dsite/dmax*100"),
 7: ("CBR", "NF P 94-078", [("Force a 2.5 mm (kN)", "f25"), ("Force a 5 mm (kN)", "f5")], "CBR25=100*F/13.35 / CBR5=100*F/20"),
 8: ("Los Angeles", "NF EN 1097-2", [("Masse initiale M0 (g)", "m0"), ("Masse apres essai M1 (g)", "m1")], "LA = (M0-M1)/M0*100"),
 9: ("Micro-Deval", "NF EN 1097-1", [("Masse initiale M0 (g)", "m0"), ("Masse apres M1 (g)", "m1")], "MDE = (M0-M1)/M0*100"),
 10: ("Densite in situ a sable", "NF P 94-061-3", [("Masse sol humide (g)", "mh"), ("Volume trou (cm3)", "vol"), ("Teneur en eau w (%)", "w")], "rho_h = mh/vol / rho_d = rho_h/(1+w)"),
 11: ("Densite membrane / Troxler", "NF P 94-061-2", [("Densite humide (t/m3)", "rh"), ("Teneur en eau w (%)", "w")], "rho_d = rho_h/(1+w)"),
 12: ("Essai de plaque", "NF P 94-117-1", [("EV1 (MPa)", "ev1"), ("EV2 (MPa)", "ev2")], "K = EV2/EV1"),
 13: ("Deflexion Benkelman", "NF P 98-200-2", [("Deflexion gauche (1/100 mm)", "dg"), ("Deflexion droite (1/100 mm)", "dd")], "D = (dg+dd)/2"),
 14: ("Penetrabilite bitume", "NF EN 1426", [("Penetration 1 (1/10 mm)", "p1"), ("Penetration 2 (1/10 mm)", "p2"), ("Penetration 3 (1/10 mm)", "p3")], "Moyenne des 3"),
 15: ("Ramollissement Bille-Anneau", "NF EN 1427", [("Temp 1 (C)", "t1"), ("Temp 2 (C)", "t2")], "TBA = (T1+T2)/2"),
 16: ("Marshall", "NF P 98-251-2", [("Stabilite (kN)", "stab"), ("Fluage (mm)", "flu")], "Stabilite / Fluage"),
 17: ("Duriez", "NF P 98-251-4", [("Resistance a sec Rs (MPa)", "rs"), ("Resistance humide Rh (MPa)", "rh")], "r = Rh/Rs"),
 18: ("Extraction - Teneur en bitume", "NF EN 12697-1", [("Masse enrobe (g)", "me"), ("Masse granulats secs (g)", "mg")], "TL = (Me-Mg)/Me*100"),
 19: ("Beton - Affaissement + Compression", "NF EN 12350/12390", [("Affaissement (cm)", "aff"), ("Charge rupture (kN)", "charge"), ("Section (cm2)", "sec")], "Rc = Charge*10 / Section"),
 20: ("Sclerometre", "NF EN 12504-2", [("Indice 1", "i1"), ("Indice 2", "i2"), ("Indice 3", "i3")], "Moyenne indices"),
}

def calculer_essai(nid, vals):
    # Vérifie si une case est vide
    for k, x in vals.items():
        if str(x).strip() == "":
            return "⚠️ Remplis toutes les cases !", ""
    try:
        v = {k: float(x) for k, x in vals.items()}
        if nid == 1: r = (v['a']-v['b'])/(v['b']-v['c'])*100; return f"W = {r:.2f} %", "CONFORME" if r < 30 else "A VERIFIER"
        if nid == 2: r = v['m']/v['v']; return f"rho = {r:.3f} g/cm3", "MESURE OK"
        if nid == 3: r = v['d60']/v['d10'] if v['d10'] != 0 else 0; return f"Cu = {r:.2f} | Passant 0.08mm: {v['p008']:.1f}%", "CONFORME" if v['p008'] < 15 else "NON CONFORME"
        if nid == 4: r = v['ll']-v['lp']; return f"IP = {v['ll']:.1f} - {v['lp']:.1f} = {r:.1f} %", "CONFORME" if r < 30 else "NON CONFORME - Sol trop plastique"
        if nid == 5: r = v['h1']/v['h2']*100; return f"ES = {r:.1f} %", "CONFORME" if r >= 60 else "NON CONFORME"
        if nid == 6: r = v['dsite']/v['dmax']*100; return f"Compacite = {r:.1f} % | OPM: {v['dmax']} t/m3 - Wopt: {v['wopt']}%", "CONFORME" if r >= 95 else "NON CONFORME - Recompactage"
        if nid == 7:
            c25 = v['f25']/13.35*100; c5 = v['f5']/20*100; r = max(c25, c5)
            return f"CBR 2.5: {c25:.1f}% | CBR 5: {c5:.1f}% | Retenu: {r:.1f}%", "CONFORME" if r >= 10 else "NON CONFORME"
        if nid == 8: r = (v['m0']-v['m1'])/v['m0']*100; return f"LA = {r:.1f} %", "CONFORME" if r <= 40 else "NON CONFORME"
        if nid == 9: r = (v['m0']-v['m1'])/v['m0']*100; return f"MDE = {r:.1f} %", "CONFORME" if r <= 35 else "NON CONFORME"
        # CORRIGE V7.1 - N°10 : plus de 1.8 en dur, vrai calcul
        if nid == 10:
            rh = v['mh']/v['vol']; rd = rh/(1+v['w']/100); return f"rho_h = {rh:.3f} | rho_d = {rd:.3f} t/m3", "MESURE OK"
        if nid == 11: r = v['rh']/(1+v['w']/100); return f"rho_d = {r:.3f} t/m3", "MESURE OK"
        if nid == 12: r = v['ev2']/v['ev1']; return f"EV2={v['ev2']:.0f} MPa | K = {r:.2f}", "CONFORME" if r <= 2.2 else "NON CONFORME"
        if nid == 13: r = (v['dg']+v['dd'])/2; return f"Deflexion moyenne = {r:.0f} 1/100 mm", "CONFORME" if r < 100 else "NON CONFORME"
        if nid == 14: r = (v['p1']+v['p2']+v['p3'])/3; return f"Penetrabilite = {r:.0f} 1/10 mm", "CONFORME"
        if nid == 15: r = (v['t1']+v['t2'])/2; return f"TBA = {r:.1f} °C", "CONFORME"
        if nid == 16: return f"Stabilite = {v['stab']:.1f} kN | Fluage = {v['flu']:.1f} mm", "CONFORME" if v['stab'] >= 8 else "NON CONFORME"
        if nid == 17: r = v['rh']/v['rs']; return f"r = Rh/Rs = {r:.3f}", "CONFORME" if r >= 0.75 else "NON CONFORME"
        if nid == 18: r = (v['me']-v['mg'])/v['me']*100; return f"Teneur en bitume = {r:.2f} %", "CONFORME"
        # CORRIGE V7.1 - N°19 : Rc = Charge*10 / Section = 37.8 MPa
        if nid == 19: r = v['charge']*10/v['sec']; return f"Affaissement = {v['aff']:.0f} cm | Rc = {r:.1f} MPa", "CONFORME" if r >= 25 else "NON CONFORME"
        if nid == 20: r = (v['i1']+v['i2']+v['i3'])/3; return f"Indice moyen = {r:.1f}", "MESURE OK"
    except Exception as e:
        return "⚠️ Vérifie les nombres !", ""
    return "---", ""

class NavBar(BoxLayout):
    def __init__(self, sm, **kwargs):
        super().__init__(orientation='horizontal', size_hint_y=None, height=dp(60), **kwargs)
        with self.canvas.before:
            Color(*BLEU); self.rect = RoundedRectangle(pos=self.pos, size=self.size)
        self.bind(pos=lambda o, v: setattr(self.rect, 'pos', v), size=lambda o, v: setattr(self.rect, 'size', v))
        for nom, scr in [("🏠 Accueil","accueil"), ("📋 Projets","projet"), ("🧪 Essais","essais"), ("👤 Profil","profil")]:
            b = Button(text=nom, background_normal='', background_color=BLEU, color=BLANC, font_size=12, bold=True)
            b.bind(on_press=lambda x, s=scr: setattr(sm, 'current', s))
            self.add_widget(b)

class AccueilScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical')
        head = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(260), padding=10)
        head.add_widget(Image(source="logo.png", size_hint_y=None, height=dp(130), allow_stretch=True, keep_ratio=True))
        head.add_widget(Image(source="profil.png", size_hint_y=None, height=dp(110), allow_stretch=True, keep_ratio=True))
        head.add_widget(Label(text="LCPC CHAUSSEE - V7.1", font_size=16, bold=True, color=BLEU, size_hint_y=None, height=dp(25)))
        root.add_widget(head)
        scroll = ScrollView(); grid = GridLayout(cols=2, spacing=10, padding=12, size_hint_y=None); grid.bind(minimum_height=grid.setter('height'))
        for t, scr in [("📋 Nouveau\nProjet","projet"), ("🧪 20 Essais\nGéotechniques","essais"), ("🛣️ Dimensionnement\nChaussées","dim"), ("📄 Fiches\nPDF","essais"), ("ℹ️ À propos","apropos"), ("👤 Profil","profil")]:
            b = Button(text=t, background_normal='', background_color=BLANC, color=(0,0,0,1), font_size=14, bold=True, size_hint_y=None, height=dp(100))
            b.bind(on_press=lambda x, s=scr: setattr(self.manager, 'current', s))
            grid.add_widget(b)
        scroll.add_widget(grid); root.add_widget(scroll)
        root.add_widget(NavBar(self.manager)); self.add_widget(root)

class ProjetScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical')
        root.add_widget(Label(text="Nouveau Projet", font_size=20, bold=True, color=BLEU, size_hint_y=None, height=dp(50)))
        scroll = ScrollView(); lay = BoxLayout(orientation='vertical', spacing=8, padding=15, size_hint_y=None); lay.bind(minimum_height=lay.setter('height'))
        def titre(t): lay.add_widget(Label(text=t, font_size=16, bold=True, color=BLEU, size_hint_y=None, height=dp(30)))
        def champ(h):
            ti = TextInput(hint_text=h, multiline=False, size_hint_y=None, height=dp(48), font_size=14); lay.add_widget(ti); return ti
        titre("1. Entreprise")
        self.ent_nom = champ("Nom entreprise * ex: LCPC CHAUSSEE"); self.ent_tel = champ("Tél entreprise"); self.ent_email = champ("E-mail entreprise"); self.ent_adresse = champ("Adresse entreprise")
        titre("2. Logo entreprise - Galerie")
        self.logo_preview = Image(source="logo.png", size_hint_y=None, height=dp(120), allow_stretch=True, keep_ratio=True); lay.add_widget(self.logo_preview)
        self.ent_logo = champ("Fichier logo"); self.ent_logo.text = "logo.png"
        b = Button(text="🖼️ Choisir logo depuis Galerie", background_normal='', background_color=BLEU, color=BLANC, size_hint_y=None, height=dp(50)); b.bind(on_press=self.choisir_logo); lay.add_widget(b)
        titre("3. Projet")
        self.projet = champ("Nom projet *"); self.localisation = champ("Localisation projet *"); self.maitre = champ("Maître d'ouvrage")
        titre("4. Réalisateur")
        self.real_nom = champ("Nom réalisateur * ex: ING. ADJI HAMADOU ADJI"); self.real_fonction = champ("Fonction ex: Conducteur Travaux Géotechnique"); self.real_tel = champ("Tél réalisateur")
        self.res = Label(text="", font_size=14, size_hint_y=None, height=dp(30)); lay.add_widget(self.res)
        bs = Button(text="✅ ENREGISTRER LE PROJET", background_normal='', background_color=JAUNE, color=(0,0,0,1), font_size=16, bold=True, size_hint_y=None, height=dp(55)); bs.bind(on_press=self.save); lay.add_widget(bs)
        scroll.add_widget(lay); root.add_widget(scroll); root.add_widget(NavBar(self.manager)); self.add_widget(root)
    def choisir_logo(self, inst):
        try:
            from plyer import filechooser
            filechooser.open_file(on_selection=self.logo_choisi, filters=["*.png","*.jpg","*.jpeg"])
        except Exception as e: self.res.text = f"Galerie: {e}"
    def logo_choisi(self, sel):
        if sel:
            try: shutil.copy(sel[0], "logo_entreprise.png"); self.ent_logo.text = "logo_entreprise.png"
            except: self.ent_logo.text = sel[0]
            self.logo_preview.source = self.ent_logo.text; self.logo_preview.reload()
    def save(self, inst):
        app = App.get_running_app()
        app.data = {"entreprise_nom": self.ent_nom.text, "entreprise_tel": self.ent_tel.text, "entreprise_email": self.ent_email.text, "entreprise_adresse": self.ent_adresse.text, "entreprise_logo": self.ent_logo.text or "logo.png", "projet": self.projet.text, "localisation": self.localisation.text, "maitre": self.maitre.text, "realisateur_nom": self.real_nom.text, "realisateur_fonction": self.real_fonction.text, "realisateur_tel": self.real_tel.text}
        self.res.text = "✅ Projet enregistré ! Va dans Essais."
        self.manager.current = "essais"

class EssaisScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical')
        root.add_widget(Label(text="20 Essais Géotechniques", font_size=20, bold=True, color=BLEU, size_hint_y=None, height=dp(50)))
        scroll = ScrollView(); lay = BoxLayout(orientation='vertical', spacing=6, padding=12, size_hint_y=None); lay.bind(minimum_height=lay.setter('height'))
        for nid, (nom, norme, _, _) in ESSAIS.items():
            b = Button(text=f"{nid}. {nom}\n{norme}", background_normal='', background_color=BLANC, color=(0,0,0,1), font_size=13, bold=True, size_hint_y=None, height=dp(52))
            b.bind(on_press=lambda x, n=nid: self.ouvrir(n))
            lay.add_widget(b)
        scroll.add_widget(lay); root.add_widget(scroll); root.add_widget(NavBar(self.manager)); self.add_widget(root)
    def ouvrir(self, nid):
        app = App.get_running_app(); app.essai_actuel = nid
        self.manager.current = "fiche"

class FicheScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root = BoxLayout(orientation='vertical'); self.add_widget(self.root)
    def on_enter(self):
        self.root.clear_widgets()
        app = App.get_running_app(); nid = getattr(app, 'essai_actuel', 1)
        nom, norme, champs_mes, formule = ESSAIS[nid]
        self.nid = nid
        self.root.add_widget(Label(text=f"Fiche - {nom}", font_size=18, bold=True, color=BLEU, size_hint_y=None, height=dp(40)))
        self.root.add_widget(Label(text=f"{norme} | Formule: {formule}", font_size=12, color=BLEU, size_hint_y=None, height=dp(25)))
        scroll = ScrollView(); lay = BoxLayout(orientation='vertical', spacing=7, padding=14, size_hint_y=None); lay.bind(minimum_height=lay.setter('height'))
        def titre(t): lay.add_widget(Label(text=t, font_size=15, bold=True, color=BLEU, size_hint_y=None, height=dp(28)))
        def champ(h):
            ti = TextInput(hint_text=h, multiline=False, size_hint_y=None, height=dp(46), font_size=14); lay.add_widget(ti); return ti
        titre("EN-TÊTE - Identification")
        self.pk = champ("PK * ex: PK 12+500"); self.num_ech = champ("N° Échantillon * ex: ECH-045")
        self.nature = champ("Nature du matériau ex: Grave latéritique"); self.provenance = champ("Provenance ex: Carrière Bongor")
        self.couche = champ("Couche / Destination ex: Fondation"); self.date_prel = champ("Date prélèvement ex: 20/11/2026")
        self.date_essai = champ("Date essai ex: 21/11/2026"); self.operateur = champ("Opérateur ex: ADJI HAMADOU")
        titre("MESURES")
        self.mes = {}
        for label, cle in champs_mes:
            self.mes[cle] = champ(label)
        self.res = Label(text="Résultat : ...", font_size=15, bold=True, size_hint_y=None, height=dp(70)); lay.add_widget(self.res)
        b1 = Button(text="🧮 CALCULER", background_normal='', background_color=BLEU, color=BLANC, bold=True, size_hint_y=None, height=dp(50)); b1.bind(on_press=self.calculer); lay.add_widget(b1)
        b2 = Button(text="📄 EXPORTER FICHE PDF", background_normal='', background_color=JAUNE, color=(0,0,0,1), bold=True, size_hint_y=None, height=dp(55)); b2.bind(on_press=self.export_pdf); lay.add_widget(b2)
        scroll.add_widget(lay); self.root.add_widget(scroll); self.root.add_widget(NavBar(self.manager))
    def calculer(self, inst):
        vals = {k: t.text for k, t in self.mes.items()}
        r, conf = calculer_essai(self.nid, vals)
        self.resultat = r; self.conformite = conf
        self.res.text = f"{r}\n{conf}"
    def export_pdf(self, inst):
        try: self.calculer(None)
        except: pass
        from fpdf import FPDF
        app = App.get_running_app(); d = getattr(app, 'data', {"entreprise_nom":"LCPC CHAUSSEE","entreprise_tel":"","entreprise_email":"","entreprise_adresse":"","entreprise_logo":"logo.png","projet":"","localisation":"","maitre":"","realisateur_nom":"","realisateur_fonction":"","realisateur_tel":""})
        nom, norme, champs_mes, formule = ESSAIS[self.nid]
        pdf = FPDF(); pdf.add_page()
        try: pdf.image(d['entreprise_logo'], x=10, y=5, w=30)
        except: pass
        pdf.set_font("Helvetica","B",14); pdf.set_xy(45,6); pdf.cell(150,7, d['entreprise_nom'])
        pdf.set_font("Helvetica","",9); pdf.set_xy(45,14); pdf.cell(150,5, f"{d['entreprise_adresse']} | {d['entreprise_tel']} | {d['entreprise_email']}")
        pdf.line(10,25,200,25)
        pdf.set_font("Helvetica","B",13); pdf.set_xy(10,28); pdf.cell(190,8, f"FICHE D'ESSAI - {nom} - {norme}", align="C", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica","",10)
        pdf.multi_cell(190,6, f"Projet: {d['projet']} | PK: {self.pk.text} | N Echantillon: {self.num_ech.text}\nNature: {self.nature.text} | Provenance: {self.provenance.text} | Couche / Destination: {self.couche.text}\nDate prelevement: {self.date_prel.text} | Date essai: {self.date_essai.text} | Operateur: {self.operateur.text}\nRealise par: {d['realisateur_nom']} - {d['realisateur_fonction']} - {d['realisateur_tel']} | Localisation: {d['localisation']}")
        pdf.line(10, pdf.get_y()+2, 200, pdf.get_y()+2); pdf.ln(4)
        pdf.set_font("Helvetica","B",11); pdf.cell(190,7, "1. MESURES / CALCULS", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica","",10)
        mesures_txt = "\n".join([f"{label}: {self.mes[cle].text}" for label, cle in champs_mes]) + f"\nFormule: {formule}"
        pdf.multi_cell(190,6, mesures_txt)
        pdf.set_font("Helvetica","B",11); pdf.cell(190,7, "2. RESULTATS", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica","B",12); pdf.multi_cell(190,7, getattr(self, 'resultat', '---'))
        pdf.set_font("Helvetica","",10); pdf.multi_cell(190,6, f"Conformite: {getattr(self, 'conformite', '')}\n\nObservations: ________________________________\nSpecification: ____________  Conforme: OUI / NON\n\nFait a ________ le ________\nOperateur: ________  Verifie par: ________  Approuve par: ________")
        pdf.output(f"/sdcard/Download/Fiche_{nom}.pdf")
        self.res.text = f"PDF généré !\nTéléchargements / Fiche_{nom}.pdf"

class SimpleScreen(Screen):
    def __init__(self, nom, **kwargs):
        super().__init__(**kwargs)
        lay = BoxLayout(orientation='vertical'); lay.add_widget(Label(text=nom, font_size=20, bold=True, color=BLEU))
        lay.add_widget(Label(text="Module LCPC CHAUSSEE V7.1", font_size=14)); lay.add_widget(NavBar(self.manager)); self.add_widget(lay)

class ProfilScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical')
        root.add_widget(Label(text="Profil", font_size=20, bold=True, color=BLEU, size_hint_y=None, height=dp(50)))
        root.add_widget(Image(source="profil.png", size_hint_y=None, height=dp(350), allow_stretch=True, keep_ratio=True))
        root.add_widget(Label(text="LCPC CHAUSSEE", font_size=18, bold=True, color=BLEU, size_hint_y=None, height=dp(30)))
        b = Button(text="ℹ️ À propos", background_normal='', background_color=BLEU, color=BLANC, size_hint_y=None, height=dp(50))
        b.bind(on_press=lambda x: setattr(self.manager, 'current', 'apropos')); root.add_widget(b)
        root.add_widget(NavBar(self.manager)); self.add_widget(root)

class AproposScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = BoxLayout(orientation='vertical')
        root.add_widget(Label(text="À propos", font_size=20, bold=True, color=BLEU, size_hint_y=None, height=dp(50)))
        scroll = ScrollView(); lay = BoxLayout(orientation='vertical', spacing=10, padding=20, size_hint_y=None); lay.bind(minimum_height=lay.setter('height'))
        lay.add_widget(Image(source="logo.png", size_hint_y=None, height=dp(140), allow_stretch=True, keep_ratio=True))
        lay.add_widget(Label(text="LCPC CHAUSSEE - V7.1", font_size=18, bold=True, color=BLEU, size_hint_y=None, height=dp(30)))
        lay.add_widget(Label(text="Développé par\nING. ADJI HAMADOU ADJI\nConducteur de Travaux Géotechnique\nE-mail : adjihamadoufils@gmail.com\nWhatsApp : +235 95 15 57 70\nTél : +235 66 46 44 05\nBONGOR - Tchad", font_size=14, size_hint_y=None, height=dp(150)))
        scroll.add_widget(lay); root.add_widget(scroll); root.add_widget(NavBar(self.manager)); self.add_widget(root)

class LCPCApp(App):
    data = {"entreprise_nom":"LCPC CHAUSSEE","entreprise_tel":"","entreprise_email":"","entreprise_adresse":"","entreprise_logo":"logo.png","projet":"","localisation":"","maitre":"","realisateur_nom":"","realisateur_fonction":"","realisateur_tel":""}
    essai_actuel = 1
    def build(self):
        self.title = "LCPC CHAUSSEE"
        sm = ScreenManager(transition=SlideTransition())
        sm.add_widget(AccueilScreen(name="accueil")); sm.add_widget(ProjetScreen(name="projet"))
        sm.add_widget(EssaisScreen(name="essais")); sm.add_widget(FicheScreen(name="fiche"))
        sm.add_widget(SimpleScreen("Dimensionnement des Chaussées - LCPC / CEBTP", name="dim"))
        sm.add_widget(ProfilScreen(name="profil")); sm.add_widget(AproposScreen(name="apropos"))
        return sm

if __name__ == '__main__':
    LCPCApp().run()
