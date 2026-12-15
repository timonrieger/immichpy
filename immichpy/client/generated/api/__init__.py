# flake8: noqa

__all__ = [
    "APIKeysApi",
    "ActivitiesApi",
    "AlbumsApi",
    "AssetFilesApi",
    "AssetsApi",
    "AuthenticationApi",
    "AuthenticationAdminApi",
    "ClusterGroupsApi",
    "ConfigAdminApi",
    "ConfigPublicApi",
    "ConfigUserApi",
    "DatabaseBackupsAdminApi",
    "DeprecatedApi",
    "DownloadApi",
    "DuplicatesApi",
    "FacesApi",
    "JobsApi",
    "LibrariesApi",
    "MaintenanceAdminApi",
    "MapApi",
    "MemoriesApi",
    "NotificationsApi",
    "NotificationsAdminApi",
    "PartnersApi",
    "PasskeysApi",
    "PeopleApi",
    "PluginsApi",
    "QueuesApi",
    "SearchApi",
    "ServerApi",
    "SessionsApi",
    "SharedLinksApi",
    "StacksApi",
    "SyncApi",
    "SystemConfigApi",
    "SystemMetadataApi",
    "TagsApi",
    "TimelineApi",
    "TrashApi",
    "UploadApi",
    "UsersApi",
    "UsersAdminApi",
    "ViewsApi",
    "WorkflowsApi",
]

import typing as _typing

if _typing.TYPE_CHECKING:
    # import apis into api package
    from immichpy.client.generated.api.api_keys_api import APIKeysApi
    from immichpy.client.generated.api.activities_api import ActivitiesApi
    from immichpy.client.generated.api.albums_api import AlbumsApi
    from immichpy.client.generated.api.asset_files_api import AssetFilesApi
    from immichpy.client.generated.api.assets_api import AssetsApi
    from immichpy.client.generated.api.authentication_api import AuthenticationApi
    from immichpy.client.generated.api.authentication_admin_api import (
        AuthenticationAdminApi,
    )
    from immichpy.client.generated.api.cluster_groups_api import ClusterGroupsApi
    from immichpy.client.generated.api.config_admin_api import ConfigAdminApi
    from immichpy.client.generated.api.config_public_api import ConfigPublicApi
    from immichpy.client.generated.api.config_user_api import ConfigUserApi
    from immichpy.client.generated.api.database_backups_admin_api import (
        DatabaseBackupsAdminApi,
    )
    from immichpy.client.generated.api.deprecated_api import DeprecatedApi
    from immichpy.client.generated.api.download_api import DownloadApi
    from immichpy.client.generated.api.duplicates_api import DuplicatesApi
    from immichpy.client.generated.api.faces_api import FacesApi
    from immichpy.client.generated.api.jobs_api import JobsApi
    from immichpy.client.generated.api.libraries_api import LibrariesApi
    from immichpy.client.generated.api.maintenance_admin_api import MaintenanceAdminApi
    from immichpy.client.generated.api.map_api import MapApi
    from immichpy.client.generated.api.memories_api import MemoriesApi
    from immichpy.client.generated.api.notifications_api import NotificationsApi
    from immichpy.client.generated.api.notifications_admin_api import (
        NotificationsAdminApi,
    )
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
    from immichpy.client.generated.api.users_api import UsersApi
    from immichpy.client.generated.api.users_admin_api import UsersAdminApi
    from immichpy.client.generated.api.views_api import ViewsApi
    from immichpy.client.generated.api.workflows_api import WorkflowsApi

else:
    from importlib import import_module

    _exports = {
        "APIKeysApi": ".api_keys_api",
        "ActivitiesApi": ".activities_api",
        "AlbumsApi": ".albums_api",
        "AssetFilesApi": ".asset_files_api",
        "AssetsApi": ".assets_api",
        "AuthenticationApi": ".authentication_api",
        "AuthenticationAdminApi": ".authentication_admin_api",
        "ClusterGroupsApi": ".cluster_groups_api",
        "ConfigAdminApi": ".config_admin_api",
        "ConfigPublicApi": ".config_public_api",
        "ConfigUserApi": ".config_user_api",
        "DatabaseBackupsAdminApi": ".database_backups_admin_api",
        "DeprecatedApi": ".deprecated_api",
        "DownloadApi": ".download_api",
        "DuplicatesApi": ".duplicates_api",
        "FacesApi": ".faces_api",
        "JobsApi": ".jobs_api",
        "LibrariesApi": ".libraries_api",
        "MaintenanceAdminApi": ".maintenance_admin_api",
        "MapApi": ".map_api",
        "MemoriesApi": ".memories_api",
        "NotificationsApi": ".notifications_api",
        "NotificationsAdminApi": ".notifications_admin_api",
        "PartnersApi": ".partners_api",
        "PasskeysApi": ".passkeys_api",
        "PeopleApi": ".people_api",
        "PluginsApi": ".plugins_api",
        "QueuesApi": ".queues_api",
        "SearchApi": ".search_api",
        "ServerApi": ".server_api",
        "SessionsApi": ".sessions_api",
        "SharedLinksApi": ".shared_links_api",
        "StacksApi": ".stacks_api",
        "SyncApi": ".sync_api",
        "SystemConfigApi": ".system_config_api",
        "SystemMetadataApi": ".system_metadata_api",
        "TagsApi": ".tags_api",
        "TimelineApi": ".timeline_api",
        "TrashApi": ".trash_api",
        "UploadApi": ".upload_api",
        "UsersApi": ".users_api",
        "UsersAdminApi": ".users_admin_api",
        "ViewsApi": ".views_api",
        "WorkflowsApi": ".workflows_api",
    }

    def __getattr__(name: str) -> object:
        if (module_name := _exports.get(name)) is None:
            raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
        value = getattr(import_module(module_name, __name__), name)
        globals()[name] = value
        return value

    def __dir__() -> list[str]:
        return sorted(globals().keys() | _exports.keys())
