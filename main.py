import os
from kivy.app import App
from kivy.core.audio import SoundLoader
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.progressbar import ProgressBar


class BabyTomAngelaApp(App):
    title = "Baby Tom & Baby Angela"

    def build(self):
        self.current_pet = "Baby Tom"
        self.hunger = 60
        self.happiness = 70
        self.energy = 65
        self.sound = None

        self.layout = BoxLayout(orientation="vertical", padding=15, spacing=10)

        # Title
        self.title_label = Label(
            text=f"Playing with: {self.current_pet}",
            font_size="22sp",
            size_hint=(1, 0.08),
        )
        self.layout.add_widget(self.title_label)

        # Pet Image
        self.pet_image = Image(
            source=self._get_image_path("tom", "happy"),
            size_hint=(1, 0.36),
            allow_stretch=True,
            keep_ratio=True,
        )
        self.layout.add_widget(self.pet_image)

        # Hunger Bar
        self.hunger_label = Label(
            text=f"Hunger: {self.hunger}%", size_hint=(1, 0.04)
        )
        self.hunger_bar = ProgressBar(
            max=100, value=self.hunger, size_hint=(1, 0.04)
        )
        self.layout.add_widget(self.hunger_label)
        self.layout.add_widget(self.hunger_bar)

        # Happiness Bar
        self.happy_label = Label(
            text=f"Happiness: {self.happiness}%", size_hint=(1, 0.04)
        )
        self.happy_bar = ProgressBar(
            max=100, value=self.happiness, size_hint=(1, 0.04)
        )
        self.layout.add_widget(self.happy_label)
        self.layout.add_widget(self.happy_bar)

        # Energy / Sleep Bar
        self.energy_label = Label(
            text=f"Energy: {self.energy}%", size_hint=(1, 0.04)
        )
        self.energy_bar = ProgressBar(
            max=100, value=self.energy, size_hint=(1, 0.04)
        )
        self.layout.add_widget(self.energy_label)
        self.layout.add_widget(self.energy_bar)

        # Status Note
        self.status_note = Label(
            text="Tap a button to care for your pet!",
            font_size="14sp",
            size_hint=(1, 0.05),
        )
        self.layout.add_widget(self.status_note)

        # Action Buttons
        btn_layout = BoxLayout(size_hint=(1, 0.14), spacing=8)

        feed_btn = Button(text="Feed")
        feed_btn.bind(on_press=self.feed_pet)

        play_btn = Button(text="Play")
        play_btn.bind(on_press=self.play_with_pet)

        sleep_btn = Button(text="Sleep")
        sleep_btn.bind(on_press=self.sleep_pet)

        switch_btn = Button(text="Switch")
        switch_btn.bind(on_press=self.switch_pet)

        btn_layout.add_widget(feed_btn)
        btn_layout.add_widget(play_btn)
        btn_layout.add_widget(sleep_btn)
        btn_layout.add_widget(switch_btn)

        self.layout.add_widget(btn_layout)
        return self.layout

    def _prefix(self):
        return "tom" if self.current_pet == "Baby Tom" else "angela"

    def _get_image_path(self, prefix, state):
        path = os.path.join("assets", f"{prefix}_{state}.png")
        if os.path.exists(path):
            return path
        fallback = os.path.join("assets", f"{prefix}_happy.png")
        return fallback if os.path.exists(fallback) else ""

    def _update_pet_image(self, state):
        img_path = self._get_image_path(self._prefix(), state)
        self.pet_image.source = img_path
        self.pet_image.reload()

    def _play_sound(self, filename):
        sound_path = os.path.join("assets", filename)
        if not os.path.exists(sound_path):
            return
        if self.sound:
            self.sound.stop()
            self.sound.unload()
        self.sound = SoundLoader.load(sound_path)
        if self.sound:
            self.sound.play()

    def feed_pet(self, instance):
        self.hunger = min(100, self.hunger + 15)
        self.energy = max(0, self.energy - 5)
        self.hunger_bar.value = self.hunger
        self.hunger_label.text = f"Hunger: {self.hunger}%"
        self.energy_bar.value = self.energy
        self.energy_label.text = f"Energy: {self.energy}%"
        self.status_note.text = f"{self.current_pet} is eating!"
        self._update_pet_image("eating")
        self._play_sound("milk.mp3")

    def play_with_pet(self, instance):
        self.happiness = min(100, self.happiness + 15)
        self.energy = max(0, self.energy - 10)
        self.happy_bar.value = self.happiness
        self.happy_label.text = f"Happiness: {self.happiness}%"
        self.energy_bar.value = self.energy
        self.energy_label.text = f"Energy: {self.energy}%"
        self.status_note.text = f"{self.current_pet} is having fun!"
        self._update_pet_image("happy")
        self._play_sound("play.mp3")

    def sleep_pet(self, instance):
        self.energy = min(100, self.energy + 25)
        self.hunger = max(0, self.hunger - 5)
        self.energy_bar.value = self.energy
        self.energy_label.text = f"Energy: {self.energy}%"
        self.hunger_bar.value = self.hunger
        self.hunger_label.text = f"Hunger: {self.hunger}%"
        self.status_note.text = f"{self.current_pet} is sleeping..."
        self._update_pet_image("sleeping")
        self._play_sound("sleep.mp3")

    def switch_pet(self, instance):
        if self.current_pet == "Baby Tom":
            self.current_pet = "Baby Angela"
        else:
            self.current_pet = "Baby Tom"
        self._update_pet_image("happy")
        self.title_label.text = f"Playing with: {self.current_pet}"
        self.status_note.text = f"Switched to {self.current_pet}."


if __name__ == "__main__":
    BabyTomAngelaApp().run()
