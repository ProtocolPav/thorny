from typing import Optional

from dataclasses import dataclass
from datetime import date, datetime

from nexuscore import AuthenticatedClient
from nexuscore.models import ProjectIn, ProjectUpdate, StatusEnum, StatusIn

from src import thorny_errors

from nexuscore.api.wiki_pages import get_wiki_page_v1_guilds_me_wiki_slug_get
from nexuscore.api.projects import (
    list_projects_v1_guilds_me_projects_get,
    get_project_v1_guilds_me_projects_project_id_get,
    create_project_v1_guilds_me_projects_post,
    partial_update_project_v1_guilds_me_projects_project_id_patch,
    create_project_status_v1_guilds_me_projects_project_id_status_post
)


@dataclass
class Project:
    project_id: int
    name: str
    description: str
    coordinates: tuple[int, int, int]
    thread_id: int
    started_on: date
    completed_on: date
    dimension: str
    pin_id: Optional[int]
    owner_id: int
    members: list[int]
    status: str
    status_since: datetime
    wiki_slug: str
    cover_image: Optional[str]

    @classmethod
    async def create_new_project(cls, api: AuthenticatedClient, name: str, description: str, coordinates: list[int], owner_id: int, dimension: str):
        data = {'name': name,
                'description': description,
                'coordinates': coordinates,
                'owner_id': owner_id,
                'pin_id': None,
                'dimension': dimension}
        project = await create_project_v1_guilds_me_projects_post.asyncio_detailed(client=api, body=ProjectIn(**data))

        if project.status_code != 201:
            raise thorny_errors.UnexpectedError2('There was an issue creating your project. '
                                                 'Please try again later.')

        project_json: dict = project.parsed.to_dict()
        members = []

        project_json['owner_id'] = project_json['owner']['thorny_id']
        project_json.pop('owner')

        return cls(**project_json, members=[x.user_id for x in members])

    @classmethod
    async def build(cls, api: AuthenticatedClient, project_id: int | str):
        """
        Builds the project from its ID. Also takes the ID as a string, such as from an embed
        footer or a command option. A string that isn't a number is an ID from before projects
        had number IDs, which is now the slug of the project's wiki page.
        """
        if isinstance(project_id, str) and not project_id.strip().isdigit():
            project_id = await cls._id_from_wiki_slug(api, project_id.strip())

        project = await get_project_v1_guilds_me_projects_project_id_get.asyncio_detailed(int(project_id), client=api)

        if project.status_code != 200:
            raise thorny_errors.UnexpectedError2('There was an issue fetching your project. '
                                                 'Most likely, the project ID does not exist')

        project_json = project.parsed.to_dict()
        members = [] # API currently does not expose a members endpoint. Add in later.

        project_json['owner_id'] = project_json['owner']['thorny_id']
        project_json.pop('owner')

        return cls(**project_json, members=[x.user_id for x in members])

    @staticmethod
    async def _id_from_wiki_slug(api: AuthenticatedClient, slug: str) -> int:
        page = await get_wiki_page_v1_guilds_me_wiki_slug_get.asyncio_detailed(slug, client=api)

        if page.status_code != 200 or not page.parsed.project:
            raise thorny_errors.UnexpectedError2('There was an issue fetching your project. '
                                                 'Most likely, the project ID does not exist')

        return page.parsed.project.project_id

    @classmethod
    async def get_all_projects_for_options(cls, api: AuthenticatedClient):
        projects = await list_projects_v1_guilds_me_projects_get.asyncio_detailed(client=api)

        if projects.status_code == 200:
            options = [{'id': str(x.project_id), 'name': x.name} for x in projects.parsed]

            return options

        return None

    async def update(self, api: AuthenticatedClient):
        data = ProjectUpdate(
            name=self.name,
            description=self.description,
            coordinates=list(self.coordinates),
            owner_id=self.owner_id,
            thread_id=self.thread_id,
            completed_on=self.completed_on,
            dimension=self.dimension
        )

        project = await partial_update_project_v1_guilds_me_projects_project_id_patch.asyncio_detailed(self.project_id, body=data, client=api)

        if project.status_code != 200:
            raise thorny_errors.UserUpdateError

    async def set_status(self, api: AuthenticatedClient, status: StatusEnum):
        project = await create_project_status_v1_guilds_me_projects_project_id_status_post.asyncio_detailed(self.project_id, body=StatusIn(status=status), client=api)

        if project.status_code != 201:
            raise thorny_errors.UserUpdateError

        self.status = status
        self.status_since = datetime.now()
