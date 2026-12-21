from enum import Enum


class HallEntryOutTitleKey(str, Enum):
    BLADESONG = "bladesong"
    CARTOGRAPHER = "cartographer"
    DEEPSLATE_WARDEN = "deepslate_warden"
    EMBER_WALKER = "ember_walker"
    FRESH_SPAWN = "fresh_spawn"
    HEARTHKEEPER = "hearthkeeper"
    LANTERN_BEARER = "lantern_bearer"
    QUESTSWORN = "questsworn"
    RESPAWNER = "respawner"
    THORNWRIGHT = "thornwright"
    VOIDTOUCHED = "voidtouched"

    def __str__(self) -> str:
        return str(self.value)
