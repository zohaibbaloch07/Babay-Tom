
import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.progressbar import ProgressBar


class BabyTomAngelaApp(App):
    title = "Baby Tom & Baby Angela"

    def build(self):
        self.current_pet = "Baby Tom"
        self.hunger = 60
        self.happiness = 70

        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        self.title_label = Label(
            text=f"Playing with: {self.current_pet}",
            font_size="24sp",
            size_hint=(1, 0.1),
        )
        self.layout.add_widget(self.title_label)

        self.pet_image = Image(
            source=self._get_image_path("tom", "happy"),
            size_hint=(1, 0.5),
            allow_stretch=True,
            keep_ratio=True,
        )
        self.layout.add_widget(self.pet_image)

        self.hunger_label = Label(
            text=f"Hunger: {self.hunger}%", size_hint=(1, 0.05)
        )
        self.hunger_bar = ProgressBar(
            max=100, value=self.hunger, size_hint=(1, 0.05)
        )
        self.layout.add_widget(self.hunger_label)
        self.layout.add_widget(self.hunger_bar)

        self.happy_label = Label(
            text=f"Happiness: {self.happiness}%", size_hint=(1, 0.05)
        )
        self.happy_bar = ProgressBar(
            max=100, value=self.happiness, size_hint=(1, 0.05)
        )
        self.layout.add_widget(self.happy_label)
        self.layout.add_widget(self.happy_bar)

        self.status_note = Label(
            text="Tap a button to care for your pet!",
            font_size="14sp",
            size_hint=(1, 0.05),
        )
        self.layout.add_widget(self.status_note)

        btn_layout = BoxLayout(size_hint=(1, 0.15), spacing=10)

        feed_btn = Button(text="Feed Milk")
        feed_btn.bind(on_press=self.feed_pet)

        play_btn = Button(text="Play")
        play_btn.bind(on_press=self.play_with_pet)

        switch_btn = Button(text="Switch Pet")
        switch_btn.bind(on_press=self.switch_pet)

        btn_layout.add_widget(feed_btn)
        btn_layout.add_widget(play_btn)
        btn_layout.add_widget(switch_btn)

        self.layout.add_widget(btn_layout)
        return self.layout

    def _prefix(self):
        return "tom" if self.current_pet == "Baby Tom" else "angela"

    def _get_image_path(self, prefix, state):
        path = os.path.join("assets", f"{prefix}_{state}.png")
        return path if os.path.exists(path) else ""

    def _update_pet_image(self, state):
        img_path = self._get_image_path(self._prefix(), state)
        self.pet_image.source = img_path
        self.pet_image.reload()

    def feed_pet(self, instance):
        self.hunger = min(100, self.hunger + 15)
        self.hunger_bar.value = self.hunger
        self.hunger_label.text = f"Hunger: {self.hunger}%"
        self.status_note.text = f"{self.current_pet} is drinking milk!"
        self._update_pet_image("eating")

    def play_with_pet(self, instance):
        self.happiness = min(100, self.happiness + 15)
        self.happy_bar.value = self.happiness
        self.happy_label.text = f"Happiness: {self.happiness}%"
        self.status_note.text = f"{self.current_pet} is having fun!"
        self._update_pet_image("happy")

    def switch_pet(self, instance):
        if self.current_pet == "Baby Tom":
            self.current_pet = "Baby Angela"
            self._update_pet_image("happy")
        else:
            self.current_pet = "Baby Tom"
            self._update_pet_image("happy")
        self.title_label.text = f"Playing with: {self.current_pet}"
        self.status_note.text = f"Switched to {self.current_pet}."


if __name__ == "__main__":
    BabyTomAngelaApp().run()
