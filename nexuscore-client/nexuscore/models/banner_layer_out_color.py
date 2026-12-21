from enum import Enum


class BannerLayerOutColor(str, Enum):
    BLACK = "black"
    BLUE = "blue"
    BROWN = "brown"
    CYAN = "cyan"
    GRAY = "gray"
    GREEN = "green"
    LIGHT_BLUE = "light_blue"
    LIGHT_GRAY = "light_gray"
    LIME = "lime"
    MAGENTA = "magenta"
    ORANGE = "orange"
    PINK = "pink"
    PURPLE = "purple"
    RED = "red"
    WHITE = "white"
    YELLOW = "yellow"

    def __str__(self) -> str:
        return str(self.value)
