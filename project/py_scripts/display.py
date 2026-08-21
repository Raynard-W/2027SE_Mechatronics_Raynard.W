from PiicoDev_SSD1306 import create_PiicoDev_SSD1306


class StateDisplay:
    def __init__(self):
        self.oled = create_PiicoDev_SSD1306()

    def show(self, state_text):
        self.oled.fill(0)
        self.oled.text(state_text, 0, 25)
        self.oled.show()
