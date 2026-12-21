from enum import Enum


class BannerLayerOutSlot(str, Enum):
    ACCENT = "accent"
    BEND = "bend"
    BORDURE = "bordure"
    CHARGE = "charge"
    CHIEF = "chief"
    FIELD = "field"

    def __str__(self) -> str:
        return str(self.value)
