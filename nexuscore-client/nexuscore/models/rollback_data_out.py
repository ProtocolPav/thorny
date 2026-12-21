from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.bestiary_out import BestiaryOut
    from ..models.building_out import BuildingOut
    from ..models.crew_out import CrewOut
    from ..models.deaths_out import DeathsOut
    from ..models.dimensions_out import DimensionsOut
    from ..models.first_login_out import FirstLoginOut
    from ..models.main_hand_out import MainHandOut
    from ..models.mining_out import MiningOut
    from ..models.playtime_out import PlaytimeOut
    from ..models.projects_out import ProjectsOut
    from ..models.quests_out import QuestsOut
    from ..models.territory_out import TerritoryOut


T = TypeVar("T", bound="RollbackDataOut")


@_attrs_define
class RollbackDataOut:
    """
    Attributes:
        first_login (FirstLoginOut):
        playtime (PlaytimeOut):
        mining (MiningOut):
        building (BuildingOut):
        main_hand (MainHandOut):
        bestiary (BestiaryOut):
        deaths (DeathsOut):
        dimensions (DimensionsOut):
        territory (TerritoryOut):
        quests (QuestsOut):
        crew (CrewOut):
        projects (ProjectsOut):
    """

    first_login: FirstLoginOut
    playtime: PlaytimeOut
    mining: MiningOut
    building: BuildingOut
    main_hand: MainHandOut
    bestiary: BestiaryOut
    deaths: DeathsOut
    dimensions: DimensionsOut
    territory: TerritoryOut
    quests: QuestsOut
    crew: CrewOut
    projects: ProjectsOut
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_login = self.first_login.to_dict()

        playtime = self.playtime.to_dict()

        mining = self.mining.to_dict()

        building = self.building.to_dict()

        main_hand = self.main_hand.to_dict()

        bestiary = self.bestiary.to_dict()

        deaths = self.deaths.to_dict()

        dimensions = self.dimensions.to_dict()

        territory = self.territory.to_dict()

        quests = self.quests.to_dict()

        crew = self.crew.to_dict()

        projects = self.projects.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "first_login": first_login,
                "playtime": playtime,
                "mining": mining,
                "building": building,
                "main_hand": main_hand,
                "bestiary": bestiary,
                "deaths": deaths,
                "dimensions": dimensions,
                "territory": territory,
                "quests": quests,
                "crew": crew,
                "projects": projects,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bestiary_out import BestiaryOut
        from ..models.building_out import BuildingOut
        from ..models.crew_out import CrewOut
        from ..models.deaths_out import DeathsOut
        from ..models.dimensions_out import DimensionsOut
        from ..models.first_login_out import FirstLoginOut
        from ..models.main_hand_out import MainHandOut
        from ..models.mining_out import MiningOut
        from ..models.playtime_out import PlaytimeOut
        from ..models.projects_out import ProjectsOut
        from ..models.quests_out import QuestsOut
        from ..models.territory_out import TerritoryOut

        d = dict(src_dict)
        first_login = FirstLoginOut.from_dict(d.pop("first_login"))

        playtime = PlaytimeOut.from_dict(d.pop("playtime"))

        mining = MiningOut.from_dict(d.pop("mining"))

        building = BuildingOut.from_dict(d.pop("building"))

        main_hand = MainHandOut.from_dict(d.pop("main_hand"))

        bestiary = BestiaryOut.from_dict(d.pop("bestiary"))

        deaths = DeathsOut.from_dict(d.pop("deaths"))

        dimensions = DimensionsOut.from_dict(d.pop("dimensions"))

        territory = TerritoryOut.from_dict(d.pop("territory"))

        quests = QuestsOut.from_dict(d.pop("quests"))

        crew = CrewOut.from_dict(d.pop("crew"))

        projects = ProjectsOut.from_dict(d.pop("projects"))

        rollback_data_out = cls(
            first_login=first_login,
            playtime=playtime,
            mining=mining,
            building=building,
            main_hand=main_hand,
            bestiary=bestiary,
            deaths=deaths,
            dimensions=dimensions,
            territory=territory,
            quests=quests,
            crew=crew,
            projects=projects,
        )

        rollback_data_out.additional_properties = d
        return rollback_data_out

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
