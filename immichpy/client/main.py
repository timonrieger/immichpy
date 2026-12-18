from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING, Final, Self

from aiohttp import ClientSession

from immichpy.client.generated.api_client import ApiClient
from immichpy.client.generated.configuration import Configuration

if TYPE_CHECKING:
    from immichpy.client.generated.api.activities_api import ActivitiesApi
    from immichpy.client.generated.api.albums_api import AlbumsApi
    from immichpy.client.generated.api.api_keys_api import APIKeysApi
    from immichpy.client.generated.api.asset_files_api import AssetFilesApi
    from immichpy.client.generated.api.authentication_admin_api import (
        AuthenticationAdminApi,
    )
    from immichpy.client.generated.api.authentication_api import AuthenticationApi
    from immichpy.client.generated.api.cluster_groups_api import ClusterGroupsApi
    from immichpy.client.generated.api.config_admin_api import ConfigAdminApi
    from immichpy.client.generated.api.config_public_api import ConfigPublicApi
    from immichpy.client.generated.api.config_user_api import ConfigUserApi
    from immichpy.client.generated.api.database_backups_admin_api import (
        DatabaseBackupsAdminApi,
    )
    from immichpy.client.generated.api.deprecated_api import DeprecatedApi
    from immichpy.client.generated.api.duplicates_api import DuplicatesApi
    from immichpy.client.generated.api.faces_api import FacesApi
    from immichpy.client.generated.api.jobs_api import JobsApi
    from immichpy.client.generated.api.libraries_api import LibrariesApi
    from immichpy.client.generated.api.maintenance_admin_api import MaintenanceAdminApi
    from immichpy.client.generated.api.map_api import MapApi
    from immichpy.client.generated.api.memories_api import MemoriesApi
    from immichpy.client.generated.api.notifications_admin_api import (
        NotificationsAdminApi,
    )
    from immichpy.client.generated.api.notifications_api import NotificationsApi
    from immichpy.client.generated.api.partners_api import PartnersApi
    from immichpy.client.generated.api.passkeys_api import PasskeysApi
    from immichpy.client.generated.api.people_api import PeopleApi
    from immichpy.client.generated.api.plugins_api import PluginsApi
    from immichpy.client.generated.api.queues_api import QueuesApi
    from immichpy.client.generated.api.search_api import SearchApi
    from immichpy.client.generated.api.server_api import ServerApi
    from immichpy.client.generated.api.sessions_api import SessionsApi
    from immichpy.client.generated.api.shared_links_api import SharedLinksApi
    from immichpy.client.generated.api.stacks_api import StacksApi
    from immichpy.client.generated.api.sync_api import SyncApi
    from immichpy.client.generated.api.system_config_api import SystemConfigApi
    from immichpy.client.generated.api.system_metadata_api import SystemMetadataApi
    from immichpy.client.generated.api.tags_api import TagsApi
    from immichpy.client.generated.api.timeline_api import TimelineApi
    from immichpy.client.generated.api.trash_api import TrashApi
    from immichpy.client.generated.api.upload_api import UploadApi
    from immichpy.client.generated.api.users_admin_api import UsersAdminApi
    from immichpy.client.generated.api.views_api import ViewsApi
    from immichpy.client.generated.api.workflows_api import WorkflowsApi
    from immichpy.client.wrapper.assets_api_wrapped import AssetsApiWrapped
    from immichpy.client.wrapper.download_api_wrapped import DownloadApiWrapped
    from immichpy.client.wrapper.users_api_wrapped import UsersApiWrapped


def _normalize_base_url(base_url: str) -> str:
    normalized = base_url.strip().rstrip("/")
    if not normalized.endswith("/api"):
        normalized = f"{normalized}/api"
    return normalized


def _build_configuration(
    *,
    api_key: str | None,
    access_token: str | None,
    base_url: str,
) -> Configuration:
    config = Configuration(host=_normalize_base_url(base_url))
    if api_key:
        config.api_key["api_key"] = api_key.strip()
    if access_token:
        config.access_token = access_token.strip()
    return config


class AsyncClient:
    """
    Async client for the Immich API.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        access_token: str | None = None,
        base_url: str,
        http_client: ClientSession | None = None,
    ) -> None:
        """
        :param api_key: The API key to use for authentication.
        :param access_token: The access token to use for authentication.
        :param base_url: The base URL of the Immich server. The `/api` path suffix is appended automatically if absent.
        :param http_client: Inject your own connection session if you want to control networking.
        """
        self._owns_http_client = http_client is None
        self._injected_http_client = http_client
        self._config: Final[Configuration] = _build_configuration(
            api_key=api_key,
            access_token=access_token,
            base_url=base_url,
        )
        self.base_client: Final[ApiClient] = ApiClient(configuration=self._config)
        self.base_client.user_agent = "immichpy"

        # Allow caller to inject a pre-configured aiohttp session.
        if http_client is not None:
            self.base_client.rest_client.pool_manager = http_client

    @cached_property
    def activities(self) -> ActivitiesApi:
        """An activity is a like or a comment made by a user on an asset or album.

        See [ActivitiesApi][immichpy.client.generated.api.activities_api.ActivitiesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/activities) for more information.
        """
        from immichpy.client.generated.api.activities_api import ActivitiesApi

        return ActivitiesApi(self.base_client)

    @cached_property
    def albums(self) -> AlbumsApi:
        """An album is a collection of assets that can be shared with other users or via shared links.

        See [AlbumsApi][immichpy.client.generated.api.albums_api.AlbumsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/albums) for more information.
        """
        from immichpy.client.generated.api.albums_api import AlbumsApi

        return AlbumsApi(self.base_client)

    @cached_property
    def api_keys(self) -> APIKeysApi:
        """An api key can be used to programmatically access the Immich API.

        See [APIKeysApi][immichpy.client.generated.api.api_keys_api.APIKeysApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/api-keys) for more information.
        """
        from immichpy.client.generated.api.api_keys_api import APIKeysApi

        return APIKeysApi(self.base_client)

    @cached_property
    def asset_files(self) -> AssetFilesApi:
        """An asset file is a file associated with an asset, including edited versions, thumbnails, etc.

        See [AssetFilesApi][immichpy.client.generated.api.asset_files_api.AssetFilesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/asset-files) for more information.
        """
        from immichpy.client.generated.api.asset_files_api import AssetFilesApi

        return AssetFilesApi(self.base_client)

    @cached_property
    def assets(self) -> AssetsApiWrapped:
        """An asset is an image or video that has been uploaded to Immich.

        See [AssetsApiWrapped][immichpy.client.wrapper.assets_api_wrapped.AssetsApiWrapped] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/assets) for more information. For chunked uploads of large files, see [Resumable uploads](../resumable-uploads.md).
        """
        from immichpy.client.wrapper.assets_api_wrapped import AssetsApiWrapped

        return AssetsApiWrapped(self.base_client)

    @cached_property
    def auth(self) -> AuthenticationApi:
        """Endpoints related to user authentication, including OAuth.

        See [AuthenticationApi][immichpy.client.generated.api.authentication_api.AuthenticationApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/authentication) for more information.
        """
        from immichpy.client.generated.api.authentication_api import AuthenticationApi

        return AuthenticationApi(self.base_client)

    @cached_property
    def auth_admin(self) -> AuthenticationAdminApi:
        """Administrative endpoints related to authentication.

        See [AuthenticationAdminApi][immichpy.client.generated.api.authentication_admin_api.AuthenticationAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/authentication-(admin)) for more information.
        """
        from immichpy.client.generated.api.authentication_admin_api import (
            AuthenticationAdminApi,
        )

        return AuthenticationAdminApi(self.base_client)

    @cached_property
    def backups(self) -> DatabaseBackupsAdminApi:
        """Manage backups of the Immich database.

        See [DatabaseBackupsAdminApi][immichpy.client.generated.api.database_backups_admin_api.DatabaseBackupsAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/database-backups-(admin)) for more information.
        """
        from immichpy.client.generated.api.database_backups_admin_api import (
            DatabaseBackupsAdminApi,
        )

        return DatabaseBackupsAdminApi(self.base_client)

    @cached_property
    def cluster_groups(self) -> ClusterGroupsApi:
        """A cluster group is a set of users whose faces are clustered together, so that a person can be shared between them.

        See [ClusterGroupsApi][immichpy.client.generated.api.cluster_groups_api.ClusterGroupsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/cluster-groups) for more information.
        """
        from immichpy.client.generated.api.cluster_groups_api import ClusterGroupsApi

        return ClusterGroupsApi(self.base_client)

    @cached_property
    def config_admin(self) -> ConfigAdminApi:
        """Endpoints to view and modify the full system configuration.

        See [ConfigAdminApi][immichpy.client.generated.api.config_admin_api.ConfigAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/config-(admin)) for more information.
        """
        from immichpy.client.generated.api.config_admin_api import ConfigAdminApi

        return ConfigAdminApi(self.base_client)

    @cached_property
    def config_public(self) -> ConfigPublicApi:
        """The system configuration properties that are visible to everyone.

        See [ConfigPublicApi][immichpy.client.generated.api.config_public_api.ConfigPublicApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/config-(public)) for more information.
        """
        from immichpy.client.generated.api.config_public_api import ConfigPublicApi

        return ConfigPublicApi(self.base_client)

    @cached_property
    def config_user(self) -> ConfigUserApi:
        """The system configuration properties that are visible to logged in users.

        See [ConfigUserApi][immichpy.client.generated.api.config_user_api.ConfigUserApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/config-(user)) for more information.
        """
        from immichpy.client.generated.api.config_user_api import ConfigUserApi

        return ConfigUserApi(self.base_client)

    @cached_property
    def deprecated(self) -> DeprecatedApi:
        """Deprecated endpoints that are planned for removal in the next major release.

        See [DeprecatedApi][immichpy.client.generated.api.deprecated_api.DeprecatedApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/deprecated) for more information.
        """
        from immichpy.client.generated.api.deprecated_api import DeprecatedApi

        return DeprecatedApi(self.base_client)

    @cached_property
    def download(self) -> DownloadApiWrapped:
        """Endpoints for downloading assets or collections of assets.

        See [DownloadApiWrapped][immichpy.client.wrapper.download_api_wrapped.DownloadApiWrapped] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/download) for more information.
        """
        from immichpy.client.wrapper.download_api_wrapped import DownloadApiWrapped

        return DownloadApiWrapped(self.base_client)

    @cached_property
    def duplicates(self) -> DuplicatesApi:
        """Endpoints for managing and identifying duplicate assets.

        See [DuplicatesApi][immichpy.client.generated.api.duplicates_api.DuplicatesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/duplicates) for more information.
        """
        from immichpy.client.generated.api.duplicates_api import DuplicatesApi

        return DuplicatesApi(self.base_client)

    @cached_property
    def faces(self) -> FacesApi:
        """A face is a detected human face within an asset, which can be associated with a person. Faces are normally detected via machine learning, but can also be created via manually.

        See [FacesApi][immichpy.client.generated.api.faces_api.FacesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/faces) for more information.
        """
        from immichpy.client.generated.api.faces_api import FacesApi

        return FacesApi(self.base_client)

    @cached_property
    def jobs(self) -> JobsApi:
        """Queues and background jobs are used for processing tasks asynchronously. Queues can be paused and resumed as needed.

        See [JobsApi][immichpy.client.generated.api.jobs_api.JobsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/jobs) for more information.
        """
        from immichpy.client.generated.api.jobs_api import JobsApi

        return JobsApi(self.base_client)

    @cached_property
    def libraries(self) -> LibrariesApi:
        """An external library is made up of input file paths or expressions that are scanned for asset files. Discovered files are automatically imported. Assets much be unique within a library, but can be duplicated across libraries. Each user has a default upload library, and can have one or more external libraries.

        See [LibrariesApi][immichpy.client.generated.api.libraries_api.LibrariesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/libraries) for more information.
        """
        from immichpy.client.generated.api.libraries_api import LibrariesApi

        return LibrariesApi(self.base_client)

    @cached_property
    def maintenance_admin(self) -> MaintenanceAdminApi:
        """Maintenance mode allows you to put Immich in a read-only state to perform various operations.

        See [MaintenanceAdminApi][immichpy.client.generated.api.maintenance_admin_api.MaintenanceAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/maintenance-(admin)) for more information.
        """
        from immichpy.client.generated.api.maintenance_admin_api import (
            MaintenanceAdminApi,
        )

        return MaintenanceAdminApi(self.base_client)

    @cached_property
    def map(self) -> MapApi:
        """Map endpoints include supplemental functionality related to geolocation, such as reverse geocoding and retrieving map markers for assets with geolocation data.

        See [MapApi][immichpy.client.generated.api.map_api.MapApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/map) for more information.
        """
        from immichpy.client.generated.api.map_api import MapApi

        return MapApi(self.base_client)

    @cached_property
    def memories(self) -> MemoriesApi:
        """A memory is a specialized collection of assets with dedicated viewing implementations in the web and mobile clients. A memory includes fields related to visibility and are automatically generated per user via a background job.

        See [MemoriesApi][immichpy.client.generated.api.memories_api.MemoriesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/memories) for more information.
        """
        from immichpy.client.generated.api.memories_api import MemoriesApi

        return MemoriesApi(self.base_client)

    @cached_property
    def notifications(self) -> NotificationsApi:
        """A notification is a specialized message sent to users to inform them of important events. Currently, these notifications are only shown in the Immich web application.

        See [NotificationsApi][immichpy.client.generated.api.notifications_api.NotificationsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/notifications) for more information.
        """
        from immichpy.client.generated.api.notifications_api import NotificationsApi

        return NotificationsApi(self.base_client)

    @cached_property
    def notifications_admin(self) -> NotificationsAdminApi:
        """Notification administrative endpoints.

        See [NotificationsAdminApi][immichpy.client.generated.api.notifications_admin_api.NotificationsAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/notifications-(admin)) for more information.
        """
        from immichpy.client.generated.api.notifications_admin_api import (
            NotificationsAdminApi,
        )

        return NotificationsAdminApi(self.base_client)

    @cached_property
    def partners(self) -> PartnersApi:
        """A partner is a link with another user that allows sharing of assets between two users.

        See [PartnersApi][immichpy.client.generated.api.partners_api.PartnersApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/partners) for more information.
        """
        from immichpy.client.generated.api.partners_api import PartnersApi

        return PartnersApi(self.base_client)

    @cached_property
    def passkeys(self) -> PasskeysApi:
        """A passkey is a WebAuthn credential that can be used to login without a password.

        See [PasskeysApi][immichpy.client.generated.api.passkeys_api.PasskeysApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/passkeys) for more information.
        """
        from immichpy.client.generated.api.passkeys_api import PasskeysApi

        return PasskeysApi(self.base_client)

    @cached_property
    def people(self) -> PeopleApi:
        """A person is a collection of faces, which can be favorited and named. A person can also be merged into another person. People are automatically created via the face recognition job.

        See [PeopleApi][immichpy.client.generated.api.people_api.PeopleApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/people) for more information.
        """
        from immichpy.client.generated.api.people_api import PeopleApi

        return PeopleApi(self.base_client)

    @cached_property
    def plugins(self) -> PluginsApi:
        """A plugin is an installed module that makes filters and actions available for the workflow feature.

        See [PluginsApi][immichpy.client.generated.api.plugins_api.PluginsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/plugins) for more information.
        """
        from immichpy.client.generated.api.plugins_api import PluginsApi

        return PluginsApi(self.base_client)

    @cached_property
    def queues(self) -> QueuesApi:
        """Queues and background jobs are used for processing tasks asynchronously. Queues can be paused and resumed as needed.

        See [QueuesApi][immichpy.client.generated.api.queues_api.QueuesApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/queues) for more information.
        """
        from immichpy.client.generated.api.queues_api import QueuesApi

        return QueuesApi(self.base_client)

    @cached_property
    def search(self) -> SearchApi:
        """Endpoints related to searching assets via text, smart search, optical character recognition (OCR), and other filters like person, album, and other metadata. Search endpoints usually support pagination and sorting.

        See [SearchApi][immichpy.client.generated.api.search_api.SearchApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/search) for more information.
        """
        from immichpy.client.generated.api.search_api import SearchApi

        return SearchApi(self.base_client)

    @cached_property
    def server(self) -> ServerApi:
        """Information about the current server deployment, including version and build information, available features, supported media types, and more.

        See [ServerApi][immichpy.client.generated.api.server_api.ServerApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/server) for more information.
        """
        from immichpy.client.generated.api.server_api import ServerApi

        return ServerApi(self.base_client)

    @cached_property
    def sessions(self) -> SessionsApi:
        """A session represents an authenticated login session for a user. Sessions also appear in the web application as "Authorized devices".

        See [SessionsApi][immichpy.client.generated.api.sessions_api.SessionsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/sessions) for more information.
        """
        from immichpy.client.generated.api.sessions_api import SessionsApi

        return SessionsApi(self.base_client)

    @cached_property
    def shared_links(self) -> SharedLinksApi:
        """A shared link is a public url that provides access to a specific album, asset, or collection of assets. A shared link can be protected with a password, include a specific slug, allow or disallow downloads, and optionally include an expiration date.

        See [SharedLinksApi][immichpy.client.generated.api.shared_links_api.SharedLinksApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/shared-links) for more information.
        """
        from immichpy.client.generated.api.shared_links_api import SharedLinksApi

        return SharedLinksApi(self.base_client)

    @cached_property
    def stacks(self) -> StacksApi:
        """A stack is a group of related assets. One asset is the "primary" asset, and the rest are "child" assets. On the main timeline, stack parents are included by default, while child assets are hidden.

        See [StacksApi][immichpy.client.generated.api.stacks_api.StacksApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/stacks) for more information.
        """
        from immichpy.client.generated.api.stacks_api import StacksApi

        return StacksApi(self.base_client)

    @cached_property
    def sync(self) -> SyncApi:
        """A collection of endpoints for the new mobile synchronization implementation.

        See [SyncApi][immichpy.client.generated.api.sync_api.SyncApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/sync) for more information.
        """
        from immichpy.client.generated.api.sync_api import SyncApi

        return SyncApi(self.base_client)

    @cached_property
    def system_config(self) -> SystemConfigApi:
        """Endpoints to view, modify, and validate the system configuration settings.

        See [SystemConfigApi][immichpy.client.generated.api.system_config_api.SystemConfigApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/system-config) for more information.
        """
        from immichpy.client.generated.api.system_config_api import SystemConfigApi

        return SystemConfigApi(self.base_client)

    @cached_property
    def system_metadata(self) -> SystemMetadataApi:
        """Endpoints to view, modify, and validate the system metadata, which includes information about things like admin onboarding status.

        See [SystemMetadataApi][immichpy.client.generated.api.system_metadata_api.SystemMetadataApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/system-metadata) for more information.
        """
        from immichpy.client.generated.api.system_metadata_api import SystemMetadataApi

        return SystemMetadataApi(self.base_client)

    @cached_property
    def tags(self) -> TagsApi:
        """A tag is a user-defined label that can be applied to assets for organizational purposes. Tags can also be hierarchical, allowing for parent-child relationships between tags.

        See [TagsApi][immichpy.client.generated.api.tags_api.TagsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/tags) for more information.
        """
        from immichpy.client.generated.api.tags_api import TagsApi

        return TagsApi(self.base_client)

    @cached_property
    def timeline(self) -> TimelineApi:
        """Specialized endpoints related to the timeline implementation used in the web application. External applications or tools should not use or rely on these endpoints, as they are subject to change without notice.

        See [TimelineApi][immichpy.client.generated.api.timeline_api.TimelineApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/timeline) for more information.
        """
        from immichpy.client.generated.api.timeline_api import TimelineApi

        return TimelineApi(self.base_client)

    @cached_property
    def trash(self) -> TrashApi:
        """Endpoints for managing the trash can, which includes assets that have been discarded. Items in the trash are automatically deleted after a configured amount of time.

        See [TrashApi][immichpy.client.generated.api.trash_api.TrashApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/trash) for more information.
        """
        from immichpy.client.generated.api.trash_api import TrashApi

        return TrashApi(self.base_client)

    @cached_property
    def upload(self) -> UploadApi:
        """Endpoints for resumable uploads, which transfer an asset over one or more requests and can continue after an interruption.

        See [UploadApi][immichpy.client.generated.api.upload_api.UploadApi] for available methods, [Resumable uploads](../resumable-uploads.md) for the flow and [Immich API Documentation](https://api.immich.app/endpoints/upload) for more information.
        """
        from immichpy.client.generated.api.upload_api import UploadApi

        return UploadApi(self.base_client)

    @cached_property
    def users(self) -> UsersApiWrapped:
        """Endpoints for viewing and updating the current users, including product key information, profile picture data, onboarding progress, and more.

        See [UsersApiWrapped][immichpy.client.wrapper.users_api_wrapped.UsersApiWrapped] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/users) for more information.
        """
        from immichpy.client.wrapper.users_api_wrapped import UsersApiWrapped

        return UsersApiWrapped(self.base_client)

    @cached_property
    def users_admin(self) -> UsersAdminApi:
        """Administrative endpoints for managing users, including creating, updating, deleting, and restoring users. Also includes endpoints for resetting passwords and PIN codes.

        See [UsersAdminApi][immichpy.client.generated.api.users_admin_api.UsersAdminApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/users-(admin)) for more information.
        """
        from immichpy.client.generated.api.users_admin_api import UsersAdminApi

        return UsersAdminApi(self.base_client)

    @cached_property
    def views(self) -> ViewsApi:
        """Endpoints for specialized views, such as the folder view.

        See [ViewsApi][immichpy.client.generated.api.views_api.ViewsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/views) for more information.
        """
        from immichpy.client.generated.api.views_api import ViewsApi

        return ViewsApi(self.base_client)

    @cached_property
    def workflows(self) -> WorkflowsApi:
        """A workflow is a set of actions that run whenever a triggering event occurs. Workflows also can include filters to further limit execution.

        See [WorkflowsApi][immichpy.client.generated.api.workflows_api.WorkflowsApi] for available methods and [Immich API Documentation](https://api.immich.app/endpoints/workflows) for more information.
        """
        from immichpy.client.generated.api.workflows_api import WorkflowsApi

        return WorkflowsApi(self.base_client)

    async def close(self) -> None:
        """Close the client and release resources."""

        rest_client = self.base_client.rest_client
        session = rest_client.pool_manager

        # Always detach so base_client doesn't hold stale refs
        rest_client.pool_manager = None

        # Only close if WE created it
        if self._owns_http_client and session is not None and not session.closed:
            await session.close()

        # Now close higher-level stuff that does NOT own the session
        await self.base_client.close()

    async def __aenter__(self) -> Self:
        """Enter the context manager."""
        if self._injected_http_client is None:
            self._injected_http_client = ClientSession()
        self.base_client.rest_client.pool_manager = self._injected_http_client
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Exit the context manager."""
        await self.close()
