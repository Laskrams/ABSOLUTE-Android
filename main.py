import random
import math
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget

BG = (0.035, 0.035, 0.065, 1)
PANEL = (0.075, 0.065, 0.105, 1)
RED = (1.0, 0.16, 0.29, 1)
PURPLE = (0.62, 0.28, 1.0, 1)
WHITE = (0.96, 0.94, 1.0, 1)
MUTED = (0.62, 0.59, 0.69, 1)


DIALOGUES = {
    "intro": [
        "Un adversaire ? Très bien. J'avais besoin d'une distraction.",
        "Le résultat est évident. Mais poursuivons cette formalité.",
        "Bienvenue. Essaie de rendre cette partie intéressante."
    ],
    "wrong": [
        "Non. Même le hasard semble avoir des exigences.",
        "Encore une tentative. Ton optimisme est admirable.",
        "Je vais attendre. L'échec prend parfois son temps."
    ],
    "near": [
        "Une coïncidence. Ne confonds pas cela avec du talent.",
        "Tu te rapproches. Cela ne change rien à ma confiance."
    ],
    "win": [
        "Impossible... Cette donnée ne correspond pas à mes prévisions.",
        "Tu as gagné. Je demande une nouvelle analyse.",
        "Une anomalie. Rien de plus. Recommençons."
    ],
    "loss": [
        "Comme prévu. La réalité confirme mon diagnostic.",
        "Fin de partie. Ma supériorité reste intacte.",
        "Merci pour cette démonstration. Elle était instructive."
    ]
}


class CoreWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.phase = 0
        Clock.schedule_interval(self.animate, 1 / 30)

    def animate(self, dt):
        self.phase += dt * 2.8
        self.canvas.clear()
        with self.canvas:
            cx, cy = self.center
            pulse = (math.sin(self.phase * 2.4) + 1) / 2
            radius = dp(29) + dp(7) * pulse
            Color(RED[0], RED[1], RED[2], 0.18)
            Ellipse(pos=(cx-radius-dp(12), cy-radius-dp(12)),
                   size=(2*(radius+dp(12)), 2*(radius+dp(12))))
            Color(*RED)
            Line(circle=(cx, cy, radius), width=1.4 + pulse)
            Color(*PURPLE)
            Line(circle=(cx, cy, radius * 0.66), width=1.5)
            Color(1, 0.82, 0.9, 1)
            Ellipse(pos=(cx-dp(7), cy-dp(7)), size=(dp(14), dp(14)))
            # Orbiting particles
            for i in range(7):
                angle = self.phase + i * (math.pi * 2 / 7)
                px = cx + math.cos(angle) * (radius + dp(15))
                py = cy + math.sin(angle) * (radius + dp(15))
                Color(*(RED if i % 2 == 0 else PURPLE))
                Ellipse(pos=(px-dp(2), py-dp(2)), size=(dp(4), dp(4)))



class AbsoluteApp(App):
    def build(self):
        Window.clearcolor = BG
        self.secret = 0
        self.max_attempts = 0
        self.attempts = 0
        self.finished = False
        self.player_wins = 0
        self.ai_wins = 0
        self.games = 0
        self.ego = 50

        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))
        header = BoxLayout(orientation="horizontal", size_hint_y=None, height=dp(54))
        title_box = BoxLayout(orientation="vertical", spacing=0)

        title_box.add_widget(Label(
            text="[b]ABSOLUTE[/b]", markup=True, color=WHITE,
            font_size="24sp", halign="left", valign="middle"
        ))
        title_box.add_widget(Label(
            text="LE JEU IMPOSSIBLE  /  NOYAU IA",
            color=MUTED, font_size="9sp", halign="left"
        ))

        header.add_widget(title_box)

        self.online = Label(
            text="[color=ff5268]SYSTÈME EN LIGNE[/color]",
            markup=True, font_size="10sp",
            size_hint_x=None, width=dp(120)
        )
        header.add_widget(self.online)
        root.add_widget(header)

        stats = BoxLayout(size_hint_y=None, height=dp(68), spacing=dp(7))
        self.stat_labels = []

        for caption in ("JOUEUR", "ABSOLUTE", "PARTIES"):
            card = self.panel()
            col = BoxLayout(orientation="vertical", padding=dp(7), spacing=0)
            col.add_widget(Label(text=caption, color=MUTED, font_size="9sp"))
            value = Label(text="00", color=WHITE, font_size="22sp", bold=True)
            col.add_widget(value)
            card.add_widget(col)
            stats.add_widget(card)
            self.stat_labels.append(value)

        root.add_widget(stats)

        core_panel = self.panel()
        core_col = BoxLayout(orientation="vertical", padding=dp(8), spacing=dp(1))

        core_col.add_widget(Label(
            text="[color=aa55ff]N O Y A U   N E U R O N A L[/color]",
            markup=True, color=PURPLE, font_size="10sp",
            size_hint_y=None, height=dp(20)
        ))
        core_col.add_widget(CoreWidget(size_hint_y=1))
        core_col.add_widget(Label(
            text="ABSOLUTE // ACTIF", color=MUTED, font_size="9sp",
            size_hint_y=None, height=dp(18)
        ))

        core_panel.add_widget(core_col)
        root.add_widget(core_panel)

        terminal = self.panel()
        term_col = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(5))

        term_col.add_widget(Label(
            text="[color=ff334f]TERMINAL IA[/color]", markup=True,
            color=RED, bold=True, font_size="10sp",
            size_hint_y=None, height=dp(20)
        ))

        self.dialogue = Label(
        text="",
        color=WHITE,
        font_size="15sp",
        halign="left",
        valign="middle",
        size_hint_y=1
        )

        self.dialogue.bind(
        width=lambda instance, value:
        setattr(instance, "text_size", (value - dp(8), None))
        )
        term_col.add_widget(self.dialogue)

        self.ego_label = Label(
            text="NIVEAU D'EGO : 50%  /  CONFIANT",
            color=PURPLE, font_size="10sp",
            size_hint_y=None, height=dp(22)
        )
        term_col.add_widget(self.ego_label)

        terminal.add_widget(term_col)
        root.add_widget(terminal)

        game_panel = self.panel()
        game_col = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(7))

        game_col.add_widget(Label(
            text="[b]PROTOCOLE DE DÉFI[/b]", markup=True,
            color=RED, font_size="11sp",
            size_hint_y=None, height=dp(22)
        ))

        game_col.add_widget(Label(
            text="Trouve le nombre mystère (1–10)",
            color=WHITE, font_size="16sp",
            size_hint_y=None, height=dp(26)
        ))

        grid = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            size_hint_y=None,
            height=dp(108)
        )

        
        self.number_buttons = []
        for row_numbers in (range(1, 6), range(6, 11)):
            row = BoxLayout(
            spacing=dp(12),
            size_hint_y=None,
            height=dp(48)
            )
            
            for number in row_numbers:
                btn = Button(
                text=str(number),
                background_normal="",
                background_color=(0.13, 0.09, 0.18, 1),
                color=WHITE,
                font_size="19sp",
                size_hint_x=1,
                padding=(dp(8), dp(8))
                )
                
                btn.bind(on_release=lambda instance, n=number: self.guess(n))
                row.add_widget(btn)
                self.number_buttons.append(btn)
            grid.add_widget(row)
        game_col.add_widget(grid)
        self.attempt_label = Label(text="TENTATIVES: 0 / 0", color=MUTED,
                                   font_size="10sp", size_hint_y=None, height=dp(20))
        game_col.add_widget(self.attempt_label)
        self.result = Label(text="ATTENDS QUE TU JOUES.", color=WHITE,
                            font_size="12sp", size_hint_y=None, height=dp(25))
        game_col.add_widget(self.result)
        self.new_btn = Button(text="NOUVELLE PARTIE", size_hint_y=None,
                              height=dp(44), background_normal="",
                              background_color=RED, color=WHITE, bold=True)
        self.new_btn.bind(on_release=self.new_game)
        game_col.add_widget(self.new_btn)
        game_panel.add_widget(game_col)
        root.add_widget(game_panel)

        footer = Label(text="UNWINNABLE  //  Joueur VS ABSOLUTE",
                       color=(0.38, 0.35, 0.44, 1), font_size="8sp",
                       size_hint_y=None, height=dp(16))
        root.add_widget(footer)

        self.new_game()
        return root

    def panel(self):
        box = BoxLayout()
        with box.canvas.before:
            Color(*PANEL)
            box._bg = Rectangle(pos=box.pos, size=box.size)
        def update_bg(instance, value):
            instance._bg.pos = instance.pos
            instance._bg.size = instance.size
        box.bind(pos=update_bg, size=update_bg)
        return box

    def say(self, event):
        self.dialogue.text = random.choice(DIALOGUES[event])

    def new_game(self, *args):
        self.secret = random.randint(1, 10)
        self.max_attempts = random.randint(8, 25)
        self.attempts = 0
        self.finished = False
        self.attempt_label.text = f"ATTEMPTS: 0 / {self.max_attempts}"
        self.result.text = "A TOI DE JOUER."
        for btn in self.number_buttons:
            btn.disabled = False
            btn.background_color = (0.13, 0.09, 0.18, 1)
        self.say("intro")

    def guess(self, number):
        if self.finished:
            return
        self.attempts += 1
        self.attempt_label.text = f"Nombres de parties: {self.attempts} / {self.max_attempts}"

        if number == self.secret:
            self.finish(True)
        elif self.attempts >= self.max_attempts:
            self.finish(False)
        else:
            direction = "Plus grand." if number < self.secret else "Plus petit."
            self.result.text = f"{number} est incorrect. {direction}"


    def finish(self, player_won):
        self.finished = True
        self.games += 1
        if player_won:
            self.player_wins += 1
            self.ego = max(0, self.ego - 22)
            self.result.text = "TU AS GAGNER."
            self.say("win")
        else:
            self.ai_wins += 1
            self.ego = min(100, self.ego + 12)
            self.result.text = f"ABSOLUTE GAGNE. Le nombre était {self.secret}."
            self.say("loss")

        for btn in self.number_buttons:
            btn.disabled = True
        self.stat_labels[0].text = f"{self.player_wins:02d}"
        self.stat_labels[1].text = f"{self.ai_wins:02d}"
        self.stat_labels[2].text = f"{self.games:02d}"
        level = ("ÉBRANLÉ" if self.ego < 25 else "CONFIANT" if self.ego < 60
                 else "ARROGANT" if self.ego < 85 else "ABSOLU")
        self.ego_label.text = f"NIVEAU D'EGO: {self.ego}%  /  {level}"


if __name__ == "__main__":
    AbsoluteApp().run()
