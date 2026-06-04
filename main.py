import random
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.core.window import Window
from kivy.clock import Clock

Window.softinput_mode = 'resize'

# ----------------------------------------------------
# SCREEN 1: MAIN CHAT INTERFACE
# ----------------------------------------------------
class ChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        with self.canvas.before:
            Color(1, 1, 1, 1) 
            self.rect = Rectangle(source='bg.jpg', size=Window.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)

        main_layout = BoxLayout(orientation='vertical', spacing=5)

        header = BoxLayout(size_hint=(1, 0.1), padding=10)
        with header.canvas.before:
            Color(0.05, 0.05, 0.1, 0.85)
            self.header_rect = Rectangle(size=header.size, pos=header.pos)
        header.bind(size=self._update_header_rect, pos=self._update_header_rect)
        
        title = Label(text="[b][color=00FFFF]LEXICON CORE v1.0[/color][/b]", markup=True, font_size='20sp', halign='left')
        
        dev_btn = Button(
            text="[DEV]", 
            size_hint=(0.2, 1), 
            background_normal='', 
            background_color=(0.7, 0.1, 0.1, 0.9), 
            color=(1,1,1,1),
            bold=True
        )
        dev_btn.bind(on_press=self.go_to_dev)
        
        header.add_widget(title)
        header.add_widget(dev_btn)
        main_layout.add_widget(header)

        self.scroll = ScrollView(size_hint=(1, 0.78))
        
        with self.scroll.canvas.before:
            Color(0, 0, 0, 0.4) 
            self.scroll_bg = Rectangle(pos=self.scroll.pos, size=self.scroll.size)
        self.scroll.bind(pos=self.update_scroll_bg, size=self.update_scroll_bg)

        self.chat_history = Label(
            text="[color=00BFFF]Lexicon:[/color] e e = ( Hello Faisal! Lexicon is online.\n",
            size_hint_y=None,
            markup=True,
            valign='bottom',
            halign='left',
            padding=(15, 15),
            font_name='hindi.ttf' 
        )
        self.chat_history.bind(texture_size=self.chat_history.setter('size'))
        self.scroll.add_widget(self.chat_history)
        main_layout.add_widget(self.scroll)

        input_layout = BoxLayout(size_hint=(1, 0.12), padding=10, spacing=15)
        
        self.user_input = TextInput(
            hint_text="यहाँ टाइप करो...", 
            multiline=False,
            background_normal='', 
            background_active='',
            background_color=(0, 0, 0, 0), 
            foreground_color=(0, 1, 1, 1), 
            hint_text_color=(0, 0.8, 0.8, 0.5),
            cursor_color=(0, 1, 1, 1),
            font_name='hindi.ttf', 
            padding=[15, 12, 15, 12] 
        )
        with self.user_input.canvas.before:
            Color(0.05, 0.1, 0.2, 0.7) 
            self.input_bg = RoundedRectangle(radius=[15])
            Color(0, 1, 1, 0.8) 
            self.input_glow = Line(rounded_rectangle=[0, 0, 0, 0, 15], width=1.2)
        
        self.user_input.bind(pos=self.update_input_graphics, size=self.update_input_graphics)
        self.user_input.bind(on_text_validate=self.send_message)
        input_layout.add_widget(self.user_input)
        
        send_btn = Button(
            text="SEND", 
            size_hint=(0.25, 1), 
            background_normal='',
            background_down='',
            background_color=(0, 0, 0, 0),
            bold=True,
            color=(0, 1, 1, 1)
        )
        with send_btn.canvas.before:
            Color(0, 0.5, 0.8, 0.3) 
            self.btn_bg = RoundedRectangle(radius=[15])
            Color(0, 1, 1, 1) 
            self.btn_glow = Line(rounded_rectangle=[0, 0, 0, 0, 15], width=1.5)
            
        send_btn.bind(pos=self.update_btn_graphics, size=self.update_btn_graphics)
        send_btn.bind(on_press=self.send_message)
        input_layout.add_widget(send_btn)
        
        main_layout.add_widget(input_layout)
        self.add_widget(main_layout)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    def _update_header_rect(self, instance, value):
        self.header_rect.pos = instance.pos
        self.header_rect.size = instance.size
        
    def update_scroll_bg(self, instance, value):
        self.scroll_bg.pos = instance.pos
        self.scroll_bg.size = instance.size

    def update_input_graphics(self, instance, value):
        self.input_bg.pos = instance.pos
        self.input_bg.size = instance.size
        self.input_glow.rounded_rectangle = [instance.x, instance.y, instance.width, instance.height, 15]

    def update_btn_graphics(self, instance, value):
        self.btn_bg.pos = instance.pos
        self.btn_bg.size = instance.size
        self.btn_glow.rounded_rectangle = [instance.x, instance.y, instance.width, instance.height, 15]

    def go_to_dev(self, instance):
        app = App.get_running_app()
        app.dev_screen.dev_input.text = str(app.word_chain)
        self.manager.transition.direction = 'left'
        self.manager.current = 'dev_screen'

    def send_message(self, instance):
        user_text = self.user_input.text.strip()
        if not user_text:
            return
            
        self.chat_history.text += f"\n[color=00FF00]Faisal:[/color] {user_text}"
        self.user_input.text = ""
        
        app = App.get_running_app()
        app.train_brain(user_text)
        
        ai_reply = app.generate_sentence()
        self.chat_history.text += f"\n[color=00BFFF]Lexicon:[/color] {ai_reply}\n"
        self.scroll.scroll_y = 0


# ----------------------------------------------------
# SCREEN 2: SECRET DEV / CODE SCREEN
# ----------------------------------------------------
class DevScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(0.05, 0.05, 0.05, 1) 
            self.rect = Rectangle(size=Window.size, pos=self.pos)
        self.bind(size=self._update_rect, pos=self._update_rect)

        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        header = Label(text="[b][color=FF0000]/// DEVELOPER MODE ///[/color][/b]\nHere you can see Lexicon's Brain", markup=True, size_hint=(1, 0.1), halign="center")
        layout.add_widget(header)

        self.dev_input = TextInput(
            text="",
            background_color=(0.1, 0.1, 0.1, 1),
            foreground_color=(0, 1, 0, 1), 
            size_hint=(1, 0.6), # थोड़ा छोटा किया ताकि नया बटन आ सके
            font_name='hindi.ttf' 
        )
        layout.add_widget(self.dev_input)

        # नया NIGHT SYNC बटन
        sync_btn = Button(
            text="TRIGGER NIGHT SYNC (LEARN FROM OTHER AI)", 
            size_hint=(1, 0.15),
            background_normal='', 
            background_color=(0.5, 0, 0.8, 1), # पर्पल हैकर कलर
            bold=True
        )
        sync_btn.bind(on_press=self.trigger_night_learning)
        layout.add_widget(sync_btn)

        btn_layout = BoxLayout(size_hint=(1, 0.15), spacing=10)
        
        back_btn = Button(text="BACK TO CHAT", background_normal='', background_color=(0.3, 0.3, 0.3, 1))
        back_btn.bind(on_press=self.go_back)
        
        clear_btn = Button(text="WIPE MEMORY", background_normal='', background_color=(0.8, 0.1, 0.1, 1))
        clear_btn.bind(on_press=self.wipe_memory)

        btn_layout.add_widget(back_btn)
        btn_layout.add_widget(clear_btn)
        layout.add_widget(btn_layout)
        self.add_widget(layout)

    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size

    def go_back(self, instance):
        self.manager.transition.direction = 'right'
        self.manager.current = 'chat_screen'

    def wipe_memory(self, instance):
        app = App.get_running_app()
        app.word_chain = {}
        self.dev_input.text = "{}"
        app.chat_screen.chat_history.text += "\n[color=FF0000]SYSTEM: Memory wiped by Developer.[/color]\n"

    def trigger_night_learning(self, instance):
        app = App.get_running_app()
        app.night_learning(manual=True)
        self.dev_input.text = str(app.word_chain) # दिमाग अपडेट करके स्क्रीन पर दिखाओ


# ----------------------------------------------------
# MAIN APP CLASS
# ----------------------------------------------------
class LexiconApp(App):
    def build(self):
        self.word_chain = {}
        
        base_knowledge = "मैं बहुत अच्छा हूँ फैसल। मुझे नई बातें सीखना पसंद है। तुम बताओ तुम कैसे हो? आज हम क्या नया करेंगे? रोबल प्रोजेक्ट का काम कैसा चल रहा है? मुझे तुम्हारे साथ बात करके अच्छा लग रहा है।"
        self.train_brain(base_knowledge)
        
        sm = ScreenManager()
        self.chat_screen = ChatScreen(name='chat_screen')
        self.dev_screen = DevScreen(name='dev_screen')
        sm.add_widget(self.chat_screen)
        sm.add_widget(self.dev_screen)
        
        # हर 60 सेकंड में टाइम चेक करने का लूप
        Clock.schedule_interval(self.check_time_for_learning, 60)
        
        return sm

    def train_brain(self, text):
        words = text.split()
        for i in range(len(words) - 1):
            current_word = words[i]
            next_word = words[i + 1]
            
            if current_word not in self.word_chain:
                self.word_chain[current_word] = []
            self.word_chain[current_word].append(next_word)

    def generate_sentence(self):
        if not self.word_chain:
            return "मुझे अभी और शब्द सीखने हैं!"
            
        current_word = random.choice(list(self.word_chain.keys()))
        sentence = [current_word]
        
        length = random.randint(5, 12)
        for _ in range(length):
            if current_word in self.word_chain:
                next_word = random.choice(self.word_chain[current_word])
                sentence.append(next_word)
                current_word = next_word
            else:
                break
                
        return " ".join(sentence)

    # ----------------------------------------------------
    # ROBAL'S NIGHT LEARNING LOGIC (रात में दूसरे AI से सीखना)
    # ----------------------------------------------------
    def check_time_for_learning(self, dt):
        current_hour = datetime.now().hour
        # अगर रात के 2 बज रहे हैं, तो बैकग्राउंड में सीखना शुरू करो
        if current_hour == 2:
            self.night_learning(manual=False)

    def night_learning(self, manual=False):
        # यह वह एडवांस जानकारी है जो Lexicon/Robal रात में किसी दूसरे AI (Gemini) से डाउनलोड करेगा
        advanced_ai_data = "क्वांटम टनलिंग का इस्तेमाल करके डेटा को तेज़ी से भेजा जा सकता है। स्पेस मिरर थ्योरी ब्रह्मांड को समझने का एक बहुत ही नया नजरिया है। माइंड अपलोडिंग से इंसान की यादों को डिजिटल रूप में सेव किया जा सकता है। 4D तकनीक से हम दुनिया को अलग तरह से महसूस कर सकते हैं।"
        
        self.train_brain(advanced_ai_data)
        
        # चैट स्क्रीन पर एक हैकर-स्टाइल नोटिफिकेशन दिखाओ
        trigger_type = "[MANUAL OVERRIDE]" if manual else "[AUTO NIGHT SYNC]"
        notification = f"\n[color=FF00FF]SYSTEM {trigger_type}: Lexicon has successfully connected to an External AI. Advanced knowledge downloaded![/color]\n"
        self.chat_screen.chat_history.text += notification
        self.chat_screen.scroll.scroll_y = 0

if __name__ == '__main__':
    LexiconApp().run()
