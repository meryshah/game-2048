from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
import random

# اندازه پنجره
Window.size = (400, 500)

# رنگ‌ها بر اساس عدد
COLORS = {
    0: (0.8, 0.8, 0.8, 1),
    2: (0.93, 0.89, 0.85, 1),
    4: (0.93, 0.88, 0.78, 1),
    8: (0.95, 0.69, 0.47, 1),
    16: (0.96, 0.58, 0.39, 1),
    32: (0.96, 0.48, 0.37, 1),
    64: (0.96, 0.36, 0.23, 1),
    128: (0.93, 0.81, 0.45, 1),
    256: (0.93, 0.8, 0.38, 1),
    512: (0.93, 0.78, 0.31, 1),
    1024: (0.93, 0.76, 0.25, 1),
    2048: (0.93, 0.75, 0.19, 1),
}

class Game2048(App):
    def build(self):
        self.grid = [[0]*4 for _ in range(4)]
        self.layout = GridLayout(cols=4, spacing=5, padding=5)
        self.buttons = [[Button(font_size=30, background_normal='', background_color=COLORS[0]) for _ in range(4)] for _ in range(4)]
        for i in range(4):
            for j in range(4):
                self.layout.add_widget(self.buttons[i][j])
        self.add_random()
        self.add_random()
        self.update_ui()
        Window.bind(on_key_down=self.on_key_down)
        return self.layout

    def add_random(self):
        empty = [(i, j) for i in range(4) for j in range(4) if self.grid[i][j]==0]
        if empty:
            i, j = random.choice(empty)
            self.grid[i][j] = 2 if random.random() < 0.9 else 4

    def update_ui(self):
        for i in range(4):
            for j in range(4):
                val = self.grid[i][j]
                self.buttons[i][j].text = str(val) if val != 0 else ''
                self.buttons[i][j].background_color = COLORS.get(val, (0.2,0.2,0.2,1))
                self.buttons[i][j].color = (0, 0, 0, 1)  # متن سیاه

    def on_key_down(self, window, key, *args):
        moves = {273: self.move_up, 274: self.move_down, 275: self.move_right, 276: self.move_left}  # arrows
        if key in moves:
            if moves[key]():
                self.add_random()
                self.update_ui()
                if self.check_game_over():
                    self.game_over()

    # حرکت‌ها و ادغام سلول‌ها
    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0]*(4-len(new_row))
        return new_row

    def merge(self, row):
        for i in range(3):
            if row[i] !=0 and row[i]==row[i+1]:
                row[i]*=2
                row[i+1]=0
        return row

    def move_left(self):
        moved = False
        for i in range(4):
            original = list(self.grid[i])
            self.grid[i] = self.merge(self.compress(self.grid[i]))
            if self.grid[i] != original:
                moved = True
        return moved

    def move_right(self):
        moved = False
        for i in range(4):
            original = list(self.grid[i])
            self.grid[i] = list(reversed(self.merge(self.compress(list(reversed(self.grid[i]))))))
            if self.grid[i] != original:
                moved = True
        return moved

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]

    def move_up(self):
        self.transpose()
        moved = self.move_left()
        self.transpose()
        return moved

    def move_down(self):
        self.transpose()
        moved = self.move_right()
        self.transpose()
        return moved

    def check_game_over(self):
        for i in range(4):
            for j in range(4):
                if self.grid[i][j]==0:
                    return False
                if i<3 and self.grid[i][j]==self.grid[i+1][j]:
                    return False
                if j<3 and self.grid[i][j]==self.grid[i][j+1]:
                    return False
        return True

    # پنجره Game Over زیباتر با دکمه ریست
    def game_over(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        msg = Label(text='you loose 😢', font_size=32, bold=True, color=(1,0,0,1))
        layout.add_widget(msg)
        restart_btn = Button(text='start over', size_hint=(1, 0.5), font_size=24, background_color=(0.2,0.6,1,1))
        popup = Popup(title='Game Over', content=layout, size_hint=(0.6,0.4), auto_dismiss=False)
        restart_btn.bind(on_release=lambda x: self.restart_game(popup))
        layout.add_widget(restart_btn)
        popup.open()

    # ریست بازی
    def restart_game(self, popup):
        self.grid = [[0]*4 for _ in range(4)]
        self.add_random()
        self.add_random()
        self.update_ui()
        popup.dismiss()

if __name__ == '__main__':
    Game2048().run()
