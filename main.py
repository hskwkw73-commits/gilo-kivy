import os
import sys
import time
import traceback
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.core.text import LabelBase


def _asset_path(rel_path):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(base_dir, rel_path)
    return candidate if os.path.exists(candidate) else rel_path


def _write_crash_log(exc_type, exc_value, exc_tb):
    try:
        log_path = _asset_path("crash_log.txt")
        with open(log_path, "a", encoding="utf-8") as f:
            traceback.print_exception(exc_type, exc_value, exc_tb, file=f)
    except Exception:
        pass
    sys.__excepthook__(exc_type, exc_value, exc_tb)


sys.excepthook = _write_crash_log

# تسجيل الخط العربي
font_path = _asset_path("assets/cof.ttf")
try:
    if os.path.exists(font_path):
        LabelBase.register(name="Arabic", fn_regular=font_path)
except Exception as e:
    print("Font error:", e)

try:
    from auth import verify_code
except Exception as e:
    print("Auth import error:", e)

    def verify_code(code):
        return {"valid": False, "message": "Auth module unavailable"}

Window.clearcolor = (0.04, 0.04, 0.06, 1)


class GlassButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        with self.canvas.before:
            Color(1, 1, 1, 0.08)
            self.rect = RoundedRectangle(radius=[25])
            Color(1, 1, 1, 0.35)
            self.line = Line(width=1.5, rounded_rectangle=(0, 0, 0, 0, 25))

    def on_size(self, *a):
        self.rect.pos = self.pos
        self.rect.size = self.size
        self.line.rounded_rectangle = (*self.pos, *self.size, 25)

    def on_pos(self, *a):
        self.rect.pos = self.pos
        self.line.rounded_rectangle = (*self.pos, *self.size, 25)


class TimeLabel(Label):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.font_size = "22sp"
        self.bold = True
        self.color = (0.9, 0.9, 0.9, 1)
        with self.canvas.before:
            Color(1, 1, 1, 0.08)
            self.rect = RoundedRectangle(radius=[12])
            Color(1, 1, 1, 0.35)
            self.line = Line(width=1.5, rounded_rectangle=(0, 0, 0, 0, 12))

    def on_size(self, *a):
        self.rect.pos = self.pos
        self.rect.size = self.size
        self.line.rounded_rectangle = (*self.pos, *self.size, 12)

    def on_pos(self, *a):
        self.rect.pos = self.pos
        self.line.rounded_rectangle = (*self.pos, *self.size, 12)


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.fake_end = time.time() + 3600
        self._build()

    def _build(self):
        root = FloatLayout()

        bg = Image(
            source=_asset_path("assets/saturn.png"),
            allow_stretch=True,
            keep_ratio=False,
            opacity=0.45,
            size_hint=(1, 1),
        )
        root.add_widget(bg)

        layout = BoxLayout(
            orientation="vertical",
            padding=[40, 80, 40, 60],
            spacing=20,
            size_hint=(1, 1),
        )

        self.logo = Label(
            text="GILO VIP",
            font_size="38sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=60,
        )
        layout.add_widget(self.logo)

        sub = Label(
            text="PREMIUM GAME LOADER",
            font_size="12sp",
            color=(1, 1, 1, 0.5),
            size_hint_y=None,
            height=25,
        )
        layout.add_widget(sub)

        layout.add_widget(Widget(size_hint_y=None, height=30))

        self.time_label = TimeLabel(
            size_hint=(None, None),
            size=(210, 52),
            pos_hint={"center_x": 0.5},
        )
        layout.add_widget(self.time_label)

        layout.add_widget(Widget(size_hint_y=None, height=120))

        self.code_input = TextInput(
            hint_text="Enter Code",
            password=True,
            multiline=False,
            size_hint=(1, None),
            height=70,
            font_size="18sp",
            background_color=(1, 1, 1, 0.08),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 1, 1, 1),
        )
        layout.add_widget(self.code_input)

        layout.add_widget(Widget(size_hint_y=None, height=30))

        self.sign_btn = GlassButton(
            text="SIGN IN",
            font_size="18sp",
            size_hint=(None, None),
            size=(280, 60),
            pos_hint={"center_x": 0.5},
        )
        self.sign_btn.bind(on_press=self._on_sign_in)
        layout.add_widget(self.sign_btn)

        self.status = Label(
            text="",
            font_size="13sp",
            color=(1, 0.4, 0.4, 1),
            size_hint_y=None,
            height=25,
        )
        layout.add_widget(self.status)

        layout.add_widget(Widget())

        footer = Label(
            text="© GILO VIP 2027",
            font_size="11sp",
            color=(1, 1, 1, 0.3),
            size_hint_y=None,
            height=20,
        )
        layout.add_widget(footer)

        root.add_widget(layout)
        self.add_widget(root)

        Clock.schedule_interval(self._update_time, 1)

    def _update_time(self, dt):
        remaining = max(0, int(self.fake_end - time.time()))
        h, r = divmod(remaining, 3600)
        m, s = divmod(r, 60)
        self.time_label.text = f"{h:02d}:{m:02d}:{s:02d}"

    def _on_sign_in(self, instance):
        code = self.code_input.text.strip()
        if not code:
            self.status.text = "Please enter your code"
            return

        self.status.color = (1, 1, 1, 0.7)
        self.status.text = "Verifying..."
        Clock.schedule_once(lambda dt: self._do_verify(code), 0.1)

    def _do_verify(self, code):
        try:
            result = verify_code(code)
        except Exception as e:
            self.status.color = (1, 0.4, 0.4, 1)
            self.status.text = str(e)
            return

        if result.get("valid"):
            main_screen = self.manager.get_screen("main")
            main_screen.start_timer(result["expires_at"])
            self.manager.current = "main"
        else:
            self.status.color = (1, 0.4, 0.4, 1)
            self.status.text = result.get("message", "Invalid code")


class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.end_time = time.time() + 3600
        self.mod_enabled = False
        self._build()

    def _build(self):
        root = FloatLayout()

        bg = Image(
            source=_asset_path("assets/saturn.png"),
            allow_stretch=True,
            keep_ratio=False,
            opacity=0.45,
            size_hint=(1, 1),
        )
        root.add_widget(bg)

        layout = BoxLayout(
            orientation="vertical",
            padding=[30, 60, 30, 60],
            spacing=15,
            size_hint=(1, 1),
        )

        top = BoxLayout(size_hint_y=None, height=60, spacing=10)
        self.time_label = TimeLabel(
            size_hint=(None, 1),
            width=210,
            pos_hint={"center_x": 0.5},
        )
        top.add_widget(self.time_label)

        set_btn = GlassButton(
            text="SET",
            font_size="12sp",
            size_hint=(None, 1),
            width=60,
        )
        top.add_widget(set_btn)
        layout.add_widget(top)

        self.mod_btn = Button(
            text="",
            size_hint=(None, None),
            size=(210, 52),
            pos_hint={"center_x": 0.5},
            background_normal="",
            background_color=(1, 0.2, 0.4, 1),
        )
        self.mod_btn.bind(on_press=self._on_toggle_mod)
        layout.add_widget(self.mod_btn)

        mod_label = Label(
            text="Activate Mod",
            font_size="16sp",
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=25,
        )
        layout.add_widget(mod_label)

        layout.add_widget(Widget(size_hint_y=None, height=20))

        card = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15,
            size_hint=(1, None),
            height=380,
        )
        with card.canvas.before:
            Color(1, 1, 1, 0.06)
            card.rect = RoundedRectangle(radius=[22])
            Color(1, 1, 1, 0.35)
            card.line = Line(width=1.5, rounded_rectangle=(0, 0, 0, 0, 22))

        def _card_resize(instance, *a):
            card.rect.pos = instance.pos
            card.rect.size = instance.size
            card.line.rounded_rectangle = (*instance.pos, *instance.size, 22)

        card.bind(pos=_card_resize, size=_card_resize)

        pubg_box = BoxLayout(size_hint_y=None, height=100, spacing=15)

        try:
            icon = Image(
                source=_asset_path("assets/pubg_icon.png"),
                size_hint=(None, 1),
                width=100,
            )
            pubg_box.add_widget(icon)
        except Exception:
            pass

        info = BoxLayout(orientation="vertical")
        info.add_widget(Label(
            text="PUBG MOBILE",
            font_size="22sp",
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=35,
        ))
        info.add_widget(Label(
            text="Global",
            font_size="14sp",
            color=(1, 1, 1, 0.7),
            size_hint_y=None,
            height=25,
        ))
        pubg_box.add_widget(info)
        card.add_widget(pubg_box)

        start_btn = GlassButton(
            text="START GAME",
            font_size="15sp",
            size_hint=(1, None),
            height=55,
        )
        start_btn.bind(on_press=self._on_start_game)
        card.add_widget(start_btn)

        update_btn = GlassButton(
            text="UPDATE FILES",
            font_size="15sp",
            size_hint=(1, None),
            height=55,
        )
        update_btn.bind(on_press=self._on_update_files)
        card.add_widget(update_btn)

        layout.add_widget(card)

        layout.add_widget(Widget())

        back_btn = GlassButton(
            text="BACK TO LOGIN",
            font_size="12sp",
            size_hint=(None, None),
            size=(180, 40),
            pos_hint={"center_x": 0.5},
        )
        back_btn.bind(on_press=self._on_back)
        layout.add_widget(back_btn)

        root.add_widget(layout)
        self.add_widget(root)

        Clock.schedule_interval(self._update_time, 1)

    def _update_time(self, dt):
        remaining = max(0, int(self.end_time - time.time()))
        h, r = divmod(remaining, 3600)
        m, s = divmod(r, 60)
        self.time_label.text = f"{h:02d}:{m:02d}:{s:02d}"

    def start_timer(self, expires_at):
        self.end_time = expires_at

    def _on_toggle_mod(self, instance):
        self.mod_enabled = not self.mod_enabled
        if self.mod_enabled:
            self.mod_btn.background_color = (0, 1, 0.55, 0.85)
        else:
            self.mod_btn.background_color = (1, 0.2, 0.4, 0.85)

    def _on_start_game(self, instance):
        try:
            from jnius import autoclass
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Intent = autoclass("android.content.Intent")
            pm = PythonActivity.mActivity.getPackageManager()
            intent = pm.getLaunchIntentForPackage("com.tencent.ig")
            if intent:
                PythonActivity.mActivity.startActivity(intent)
        except Exception as e:
            print("start_game error:", e)

    def _on_update_files(self, instance):
        pass

    def _on_back(self, instance):
        self.manager.current = "login"


class GiloApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(MainScreen(name="main"))
        return sm


if __name__ == "__main__":
    GiloApp().run()
