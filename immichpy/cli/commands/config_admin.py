"""Generated CLI commands for Config (admin) tag (auto-generated, do not edit)."""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Literal

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested
from immichpy.client.generated.models import (
    AdminConfigDto,
    AudioCodec,
    Colorspace,
    CQMode,
    HlsVideoResolution,
    ImageEffort,
    ImageFormat,
    LogLevel,
    OAuthTokenEndpointAuthMethod,
    ReleaseChannel,
    StorageTemplatePreviewDto,
    ToneMapping,
    TranscodeHWAccel,
    TranscodePolicy,
    VideoCodec,
    VideoContainer,
)

app = typer.Typer(
    help="""Endpoints to view and modify the full system configuration.\n\n[link=https://api.immich.app/endpoints/config-admin]Immich API documentation[/link]"""
)


@app.command("get-admin-config", deprecated=False, rich_help_panel="API commands")
def get_admin_config(
    ctx: typer.Context,
) -> None:
    """Get the admin configuration

    [link=https://api.immich.app/endpoints/config-admin/getAdminConfig]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.config_admin.get_admin_config, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "get-admin-config-defaults", deprecated=False, rich_help_panel="API commands"
)
def get_admin_config_defaults(
    ctx: typer.Context,
) -> None:
    """Get the system configuration defaults

    [link=https://api.immich.app/endpoints/config-admin/getAdminConfigDefaults]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.config_admin.get_admin_config_defaults, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "get-admin-config-fields", deprecated=False, rich_help_panel="API commands"
)
def get_admin_config_fields(
    ctx: typer.Context,
) -> None:
    """Get the admin configuration fields

    [link=https://api.immich.app/endpoints/config-admin/getAdminConfigFields]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.config_admin.get_admin_config_fields, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "get-admin-storage-template-options",
    deprecated=False,
    rich_help_panel="API commands",
)
def get_admin_storage_template_options(
    ctx: typer.Context,
) -> None:
    """Get storage template options

    [link=https://api.immich.app/endpoints/config-admin/getAdminStorageTemplateOptions]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.config_admin.get_admin_storage_template_options, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "preview-storage-template", deprecated=False, rich_help_panel="API commands"
)
def preview_storage_template(
    ctx: typer.Context,
    template: str = typer.Option(..., "--template", help=r"""Storage template"""),
) -> None:
    """Preview a storage template

    [link=https://api.immich.app/endpoints/config-admin/previewStorageTemplate]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["template"], template)
    storage_template_preview_dto = StorageTemplatePreviewDto.model_validate(json_data)
    kwargs["storage_template_preview_dto"] = storage_template_preview_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.config_admin.preview_storage_template, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


class UpdateAdminConfigUnset(StrEnum):
    OAUTH_DEFAULT_STORAGE_QUOTA = "oauth-default-storage-quota"
    PASSKEY_DOMAIN = "passkey-domain"
    UPLOAD_MAX_APPEND_SIZE = "upload-max-append-size"
    UPLOAD_MAX_SIZE = "upload-max-size"
    UPLOAD_MIN_APPEND_SIZE = "upload-min-append-size"


@app.command("update-admin-config", deprecated=False, rich_help_panel="API commands")
def update_admin_config(
    ctx: typer.Context,
    backup_database_cron_expression: str = typer.Option(
        ..., "--backup-database-cron-expression", help=r"""Cron expression"""
    ),
    backup_database_enabled: bool = typer.Option(
        ..., "--backup-database-enabled", help=r"""Enabled"""
    ),
    backup_database_keep_last_amount: int = typer.Option(
        ...,
        "--backup-database-keep-last-amount",
        help=r"""Keep last amount""",
        min=1,
        max=9007199254740991,
    ),
    ffmpeg_accel: TranscodeHWAccel = typer.Option(
        ..., "--ffmpeg-accel", help=r"""Transcode hardware acceleration"""
    ),
    ffmpeg_accel_decode: bool = typer.Option(
        ..., "--ffmpeg-accel-decode", help=r"""Accelerated decode"""
    ),
    ffmpeg_accepted_audio_codecs: list[AudioCodec] = typer.Option(
        ..., "--ffmpeg-accepted-audio-codecs", help=r"""Accepted audio codecs"""
    ),
    ffmpeg_accepted_containers: list[VideoContainer] = typer.Option(
        ..., "--ffmpeg-accepted-containers", help=r"""Accepted containers"""
    ),
    ffmpeg_accepted_video_codecs: list[VideoCodec] = typer.Option(
        ..., "--ffmpeg-accepted-video-codecs", help=r"""Accepted video codecs"""
    ),
    ffmpeg_bframes: int = typer.Option(
        ..., "--ffmpeg-bframes", help=r"""B-frames""", min=-1, max=16
    ),
    ffmpeg_cq_mode: CQMode = typer.Option(..., "--ffmpeg-cq-mode", help=r"""CQ mode"""),
    ffmpeg_crf: int = typer.Option(..., "--ffmpeg-crf", help=r"""CRF""", min=0, max=51),
    ffmpeg_gop_size: int = typer.Option(
        ..., "--ffmpeg-gop-size", help=r"""GOP size""", min=0, max=9007199254740991
    ),
    ffmpeg_max_bitrate: str = typer.Option(
        ..., "--ffmpeg-max-bitrate", help=r"""Max bitrate"""
    ),
    ffmpeg_preferred_hw_device: str = typer.Option(
        ..., "--ffmpeg-preferred-hw-device", help=r"""Preferred hardware device"""
    ),
    ffmpeg_preset: str = typer.Option(..., "--ffmpeg-preset", help=r"""Preset"""),
    ffmpeg_realtime_enabled: bool = typer.Option(
        ...,
        "--ffmpeg-realtime-enabled",
        help=r"""Enable real-time HLS transcoding (alpha)""",
    ),
    ffmpeg_realtime_resolutions: list[HlsVideoResolution] = typer.Option(
        ...,
        "--ffmpeg-realtime-resolutions",
        help=r"""Resolutions to use for real-time HLS transcoding""",
    ),
    ffmpeg_realtime_video_codecs: list[VideoCodec] = typer.Option(
        ...,
        "--ffmpeg-realtime-video-codecs",
        help=r"""Video codecs to use for real-time HLS transcoding""",
    ),
    ffmpeg_refs: int = typer.Option(
        ..., "--ffmpeg-refs", help=r"""References""", min=0, max=6
    ),
    ffmpeg_target_audio_codec: AudioCodec = typer.Option(
        ..., "--ffmpeg-target-audio-codec", help=r"""Target audio codec"""
    ),
    ffmpeg_target_resolution: str = typer.Option(
        ..., "--ffmpeg-target-resolution", help=r"""Target resolution"""
    ),
    ffmpeg_target_video_codec: VideoCodec = typer.Option(
        ..., "--ffmpeg-target-video-codec", help=r"""Target video codec"""
    ),
    ffmpeg_temporal_aq: bool = typer.Option(
        ..., "--ffmpeg-temporal-aq", help=r"""Temporal AQ"""
    ),
    ffmpeg_threads: int = typer.Option(
        ..., "--ffmpeg-threads", help=r"""Threads""", min=0, max=9007199254740991
    ),
    ffmpeg_tonemap: ToneMapping = typer.Option(
        ..., "--ffmpeg-tonemap", help=r"""Tone mapping"""
    ),
    ffmpeg_transcode: TranscodePolicy = typer.Option(
        ..., "--ffmpeg-transcode", help=r"""Transcode policy"""
    ),
    ffmpeg_two_pass: bool = typer.Option(
        ..., "--ffmpeg-two-pass", help=r"""Two pass"""
    ),
    image_colorspace: Colorspace = typer.Option(
        ..., "--image-colorspace", help=r"""Colorspace"""
    ),
    image_extract_embedded: bool = typer.Option(
        ..., "--image-extract-embedded", help=r"""Extract embedded"""
    ),
    image_fullsize_effort: ImageEffort = typer.Option(
        ..., "--image-fullsize-effort", help=r"""Image effort"""
    ),
    image_fullsize_enabled: bool = typer.Option(
        ..., "--image-fullsize-enabled", help=r"""Enabled"""
    ),
    image_fullsize_format: ImageFormat = typer.Option(
        ..., "--image-fullsize-format", help=r"""Image format"""
    ),
    image_fullsize_progressive: Literal["true", "false"] | None = typer.Option(
        None, "--image-fullsize-progressive", help=r"""Progressive"""
    ),
    image_fullsize_quality: int = typer.Option(
        ..., "--image-fullsize-quality", help=r"""Quality""", min=1, max=100
    ),
    image_preview_effort: ImageEffort = typer.Option(
        ..., "--image-preview-effort", help=r"""Image effort"""
    ),
    image_preview_format: ImageFormat = typer.Option(
        ..., "--image-preview-format", help=r"""Image format"""
    ),
    image_preview_progressive: Literal["true", "false"] | None = typer.Option(
        None, "--image-preview-progressive", help=r"""Progressive"""
    ),
    image_preview_quality: int = typer.Option(
        ..., "--image-preview-quality", help=r"""Quality""", min=1, max=100
    ),
    image_preview_size: int = typer.Option(
        ..., "--image-preview-size", help=r"""Size""", min=1, max=9007199254740991
    ),
    image_thumbnail_effort: ImageEffort = typer.Option(
        ..., "--image-thumbnail-effort", help=r"""Image effort"""
    ),
    image_thumbnail_format: ImageFormat = typer.Option(
        ..., "--image-thumbnail-format", help=r"""Image format"""
    ),
    image_thumbnail_progressive: Literal["true", "false"] | None = typer.Option(
        None, "--image-thumbnail-progressive", help=r"""Progressive"""
    ),
    image_thumbnail_quality: int = typer.Option(
        ..., "--image-thumbnail-quality", help=r"""Quality""", min=1, max=100
    ),
    image_thumbnail_size: int = typer.Option(
        ..., "--image-thumbnail-size", help=r"""Size""", min=1, max=9007199254740991
    ),
    integrity_checks_checksum_files_cron_expression: str = typer.Option(
        ...,
        "--integrity-checks-checksum-files-cron-expression",
        help=r"""Cron expression for when the integrity check should run""",
    ),
    integrity_checks_checksum_files_enabled: bool = typer.Option(
        ..., "--integrity-checks-checksum-files-enabled", help=r"""Enabled"""
    ),
    integrity_checks_checksum_files_percentage_limit: float = typer.Option(
        ...,
        "--integrity-checks-checksum-files-percentage-limit",
        help=r"""Percentage limit of the integrity checksum job""",
        min=0,
        max=1,
    ),
    integrity_checks_checksum_files_time_limit: int = typer.Option(
        ...,
        "--integrity-checks-checksum-files-time-limit",
        help=r"""How long the integrity checksum job may run for""",
        min=0,
        max=9007199254740991,
    ),
    integrity_checks_missing_files_cron_expression: str = typer.Option(
        ...,
        "--integrity-checks-missing-files-cron-expression",
        help=r"""Cron expression for when the integrity check should run""",
    ),
    integrity_checks_missing_files_enabled: bool = typer.Option(
        ..., "--integrity-checks-missing-files-enabled", help=r"""Enabled"""
    ),
    integrity_checks_untracked_files_cron_expression: str = typer.Option(
        ...,
        "--integrity-checks-untracked-files-cron-expression",
        help=r"""Cron expression for when the integrity check should run""",
    ),
    integrity_checks_untracked_files_enabled: bool = typer.Option(
        ..., "--integrity-checks-untracked-files-enabled", help=r"""Enabled"""
    ),
    job_background_task_concurrency: int = typer.Option(
        ...,
        "--job-background-task-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_editor_concurrency: int = typer.Option(
        ...,
        "--job-editor-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_face_detection_concurrency: int = typer.Option(
        ...,
        "--job-face-detection-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_integrity_check_concurrency: int = typer.Option(
        ...,
        "--job-integrity-check-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_library_concurrency: int = typer.Option(
        ...,
        "--job-library-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_metadata_extraction_concurrency: int = typer.Option(
        ...,
        "--job-metadata-extraction-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_migration_concurrency: int = typer.Option(
        ...,
        "--job-migration-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_notifications_concurrency: int = typer.Option(
        ...,
        "--job-notifications-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_ocr_concurrency: int = typer.Option(
        ...,
        "--job-ocr-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_search_concurrency: int = typer.Option(
        ...,
        "--job-search-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_sidecar_concurrency: int = typer.Option(
        ...,
        "--job-sidecar-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_smart_search_concurrency: int = typer.Option(
        ...,
        "--job-smart-search-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_thumbnail_generation_concurrency: int = typer.Option(
        ...,
        "--job-thumbnail-generation-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_video_conversion_concurrency: int = typer.Option(
        ...,
        "--job-video-conversion-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    job_workflow_concurrency: int = typer.Option(
        ...,
        "--job-workflow-concurrency",
        help=r"""Concurrency""",
        min=1,
        max=9007199254740991,
    ),
    library_scan_cron_expression: str = typer.Option(
        ..., "--library-scan-cron-expression", help=r"""Cron expression"""
    ),
    library_scan_enabled: bool = typer.Option(
        ..., "--library-scan-enabled", help=r"""Enabled"""
    ),
    library_watch_enabled: bool = typer.Option(
        ..., "--library-watch-enabled", help=r"""Enabled"""
    ),
    logging_enabled: bool = typer.Option(..., "--logging-enabled", help=r"""Enabled"""),
    logging_level: LogLevel = typer.Option(
        ..., "--logging-level", help=r"""Log level"""
    ),
    machine_learning_availability_checks_enabled: bool = typer.Option(
        ..., "--machine-learning-availability-checks-enabled", help=r"""Enabled"""
    ),
    machine_learning_availability_checks_interval: int = typer.Option(
        ...,
        "--machine-learning-availability-checks-interval",
        help=r"""""",
        min=-9007199254740991,
        max=9007199254740991,
    ),
    machine_learning_availability_checks_timeout: int = typer.Option(
        ...,
        "--machine-learning-availability-checks-timeout",
        help=r"""""",
        min=-9007199254740991,
        max=9007199254740991,
    ),
    machine_learning_clip_enabled: bool = typer.Option(
        ..., "--machine-learning-clip-enabled", help=r"""Whether the task is enabled"""
    ),
    machine_learning_clip_model_name: str = typer.Option(
        ..., "--machine-learning-clip-model-name", help=r"""Name of the model to use"""
    ),
    machine_learning_duplicate_detection_enabled: bool = typer.Option(
        ...,
        "--machine-learning-duplicate-detection-enabled",
        help=r"""Whether the task is enabled""",
    ),
    machine_learning_duplicate_detection_max_distance: float = typer.Option(
        ...,
        "--machine-learning-duplicate-detection-max-distance",
        help=r"""Maximum distance threshold for duplicate detection""",
        min=0.001,
        max=0.1,
    ),
    machine_learning_enabled: bool = typer.Option(
        ..., "--machine-learning-enabled", help=r"""Enabled"""
    ),
    machine_learning_facial_recognition_enabled: bool = typer.Option(
        ...,
        "--machine-learning-facial-recognition-enabled",
        help=r"""Whether the task is enabled""",
    ),
    machine_learning_facial_recognition_max_distance: float = typer.Option(
        ...,
        "--machine-learning-facial-recognition-max-distance",
        help=r"""Maximum distance threshold for face recognition""",
        min=0.1,
        max=2,
    ),
    machine_learning_facial_recognition_min_faces: int = typer.Option(
        ...,
        "--machine-learning-facial-recognition-min-faces",
        help=r"""Minimum number of faces required for recognition""",
        min=1,
        max=9007199254740991,
    ),
    machine_learning_facial_recognition_min_score: float = typer.Option(
        ...,
        "--machine-learning-facial-recognition-min-score",
        help=r"""Minimum confidence score for face detection""",
        min=0.1,
        max=1,
    ),
    machine_learning_facial_recognition_model_name: str = typer.Option(
        ...,
        "--machine-learning-facial-recognition-model-name",
        help=r"""Name of the model to use""",
    ),
    machine_learning_ocr_enabled: bool = typer.Option(
        ..., "--machine-learning-ocr-enabled", help=r"""Whether the task is enabled"""
    ),
    machine_learning_ocr_max_resolution: int = typer.Option(
        ...,
        "--machine-learning-ocr-max-resolution",
        help=r"""Maximum resolution for OCR processing""",
        min=1,
        max=9007199254740991,
    ),
    machine_learning_ocr_min_detection_score: float = typer.Option(
        ...,
        "--machine-learning-ocr-min-detection-score",
        help=r"""Minimum confidence score for text detection""",
        min=0.1,
        max=1,
    ),
    machine_learning_ocr_min_recognition_score: float = typer.Option(
        ...,
        "--machine-learning-ocr-min-recognition-score",
        help=r"""Minimum confidence score for text recognition""",
        min=0.1,
        max=1,
    ),
    machine_learning_ocr_model_name: str = typer.Option(
        ..., "--machine-learning-ocr-model-name", help=r"""Name of the model to use"""
    ),
    machine_learning_urls: list[str] = typer.Option(
        ..., "--machine-learning-urls", help=r"""ML service URLs"""
    ),
    map_dark_style: str = typer.Option(
        ..., "--map-dark-style", help=r"""Dark map style URL"""
    ),
    map_enabled: bool = typer.Option(..., "--map-enabled", help=r"""Enabled"""),
    map_light_style: str = typer.Option(
        ..., "--map-light-style", help=r"""Light map style URL"""
    ),
    metadata_faces_import_: bool = typer.Option(
        ..., "--metadata-faces-import", help=r"""Import"""
    ),
    new_version_check_channel: ReleaseChannel = typer.Option(
        ..., "--new-version-check-channel", help=r"""Release channel"""
    ),
    new_version_check_enabled: bool = typer.Option(
        ..., "--new-version-check-enabled", help=r"""Enabled"""
    ),
    nightly_tasks_cluster_new_faces: bool = typer.Option(
        ..., "--nightly-tasks-cluster-new-faces", help=r"""Cluster new faces"""
    ),
    nightly_tasks_database_cleanup: bool = typer.Option(
        ..., "--nightly-tasks-database-cleanup", help=r"""Database cleanup"""
    ),
    nightly_tasks_generate_memories: bool = typer.Option(
        ..., "--nightly-tasks-generate-memories", help=r"""Generate memories"""
    ),
    nightly_tasks_missing_thumbnails: bool = typer.Option(
        ..., "--nightly-tasks-missing-thumbnails", help=r"""Missing thumbnails"""
    ),
    nightly_tasks_remove_stale_uploads: bool = typer.Option(
        ..., "--nightly-tasks-remove-stale-uploads", help=r"""Remove stale uploads"""
    ),
    nightly_tasks_start_time: str = typer.Option(
        ..., "--nightly-tasks-start-time", help=r"""Start time (HH:MM)"""
    ),
    nightly_tasks_sync_quota_usage: bool = typer.Option(
        ..., "--nightly-tasks-sync-quota-usage", help=r"""Sync quota usage"""
    ),
    notifications_apprise_config_id: str = typer.Option(
        ...,
        "--notifications-apprise-config-id",
        help=r"""Apprise configuration ID the username and password belong to""",
    ),
    notifications_apprise_enabled: bool = typer.Option(
        ...,
        "--notifications-apprise-enabled",
        help=r"""Whether Apprise notifications are enabled""",
    ),
    notifications_apprise_password: str = typer.Option(
        ..., "--notifications-apprise-password", help=r"""Apprise API password"""
    ),
    notifications_apprise_timeout: int = typer.Option(
        ...,
        "--notifications-apprise-timeout",
        help=r"""Request timeout in seconds""",
        min=1,
        max=300,
    ),
    notifications_apprise_url: str = typer.Option(
        ..., "--notifications-apprise-url", help=r"""Apprise API server URL"""
    ),
    notifications_apprise_username: str = typer.Option(
        ..., "--notifications-apprise-username", help=r"""Apprise API username"""
    ),
    notifications_smtp_enabled: bool = typer.Option(
        ...,
        "--notifications-smtp-enabled",
        help=r"""Whether SMTP email notifications are enabled""",
    ),
    notifications_smtp_from_: str = typer.Option(
        ..., "--notifications-smtp-from", help=r"""Email address to send from"""
    ),
    notifications_smtp_reply_to: str = typer.Option(
        ..., "--notifications-smtp-reply-to", help=r"""Email address for replies"""
    ),
    notifications_smtp_transport_host: str = typer.Option(
        ..., "--notifications-smtp-transport-host", help=r"""SMTP server hostname"""
    ),
    notifications_smtp_transport_ignore_cert: bool = typer.Option(
        ...,
        "--notifications-smtp-transport-ignore-cert",
        help=r"""Whether to ignore SSL certificate errors""",
    ),
    notifications_smtp_transport_password: str = typer.Option(
        ..., "--notifications-smtp-transport-password", help=r"""SMTP password"""
    ),
    notifications_smtp_transport_port: int = typer.Option(
        ...,
        "--notifications-smtp-transport-port",
        help=r"""SMTP server port""",
        min=0,
        max=65535,
    ),
    notifications_smtp_transport_secure: bool = typer.Option(
        ...,
        "--notifications-smtp-transport-secure",
        help=r"""Whether to use secure connection (TLS/SSL)""",
    ),
    notifications_smtp_transport_username: str = typer.Option(
        ..., "--notifications-smtp-transport-username", help=r"""SMTP username"""
    ),
    oauth_account_management_url: str | None = typer.Option(
        None, "--oauth-account-management-url", help=r"""Account management URL"""
    ),
    oauth_allow_insecure_requests: bool = typer.Option(
        ..., "--oauth-allow-insecure-requests", help=r"""Allow insecure requests"""
    ),
    oauth_auto_launch: bool = typer.Option(
        ..., "--oauth-auto-launch", help=r"""Auto launch"""
    ),
    oauth_auto_register: bool = typer.Option(
        ..., "--oauth-auto-register", help=r"""Auto register"""
    ),
    oauth_button_text: str = typer.Option(
        ..., "--oauth-button-text", help=r"""Button text"""
    ),
    oauth_client_id: str = typer.Option(
        ..., "--oauth-client-id", help=r"""Client ID"""
    ),
    oauth_client_secret: str = typer.Option(
        ..., "--oauth-client-secret", help=r"""Client secret"""
    ),
    oauth_default_storage_quota: int = typer.Option(
        ...,
        "--oauth-default-storage-quota",
        help=r"""Default storage quota""",
        min=0,
        max=9007199254740991,
    ),
    oauth_enabled: bool = typer.Option(..., "--oauth-enabled", help=r"""Enabled"""),
    oauth_end_session_endpoint: str = typer.Option(
        ..., "--oauth-end-session-endpoint", help=r"""End session endpoint"""
    ),
    oauth_issuer_url: str = typer.Option(
        ..., "--oauth-issuer-url", help=r"""Issuer URL"""
    ),
    oauth_mobile_override_enabled: bool = typer.Option(
        ..., "--oauth-mobile-override-enabled", help=r"""Mobile override enabled"""
    ),
    oauth_mobile_redirect_uri: str = typer.Option(
        ...,
        "--oauth-mobile-redirect-uri",
        help=r"""Mobile redirect URI (set to empty string to disable)""",
    ),
    oauth_profile_signing_algorithm: str = typer.Option(
        ..., "--oauth-profile-signing-algorithm", help=r"""Profile signing algorithm"""
    ),
    oauth_prompt: str = typer.Option(
        ...,
        "--oauth-prompt",
        help=r"""OAuth prompt parameter (e.g. select_account, login, consent)""",
    ),
    oauth_role_claim: str = typer.Option(
        ..., "--oauth-role-claim", help=r"""Role claim"""
    ),
    oauth_scope: str = typer.Option(..., "--oauth-scope", help=r"""Scope"""),
    oauth_signing_algorithm: str = typer.Option(
        ..., "--oauth-signing-algorithm", help=r"""Signing algorithm"""
    ),
    oauth_storage_label_claim: str = typer.Option(
        ..., "--oauth-storage-label-claim", help=r"""Storage label claim"""
    ),
    oauth_storage_quota_claim: str = typer.Option(
        ..., "--oauth-storage-quota-claim", help=r"""Storage quota claim"""
    ),
    oauth_timeout: int = typer.Option(
        ..., "--oauth-timeout", help=r"""Timeout""", min=1, max=9007199254740991
    ),
    oauth_token_endpoint_auth_method: OAuthTokenEndpointAuthMethod = typer.Option(
        ...,
        "--oauth-token-endpoint-auth-method",
        help=r"""OAuth token endpoint auth method""",
    ),
    passkey_additional_domains: list[str] = typer.Option(
        ..., "--passkey-additional-domains", help=r"""Additional domains"""
    ),
    passkey_domain: str = typer.Option(
        ..., "--passkey-domain", help=r"""Passkey domain"""
    ),
    passkey_enabled: bool = typer.Option(..., "--passkey-enabled", help=r"""Enabled"""),
    password_login_enabled: bool = typer.Option(
        ..., "--password-login-enabled", help=r"""Enabled"""
    ),
    reverse_geocoding_enabled: bool = typer.Option(
        ..., "--reverse-geocoding-enabled", help=r"""Enabled"""
    ),
    server_external_domain: str = typer.Option(
        ..., "--server-external-domain", help=r"""External domain"""
    ),
    server_login_page_message: str = typer.Option(
        ..., "--server-login-page-message", help=r"""Login page message"""
    ),
    server_public_users: bool = typer.Option(
        ..., "--server-public-users", help=r"""Public users"""
    ),
    storage_template_enabled: bool = typer.Option(
        ..., "--storage-template-enabled", help=r"""Enabled"""
    ),
    storage_template_hash_verification_enabled: bool = typer.Option(
        ...,
        "--storage-template-hash-verification-enabled",
        help=r"""Hash verification enabled""",
    ),
    storage_template_template: str = typer.Option(
        ..., "--storage-template-template", help=r"""Template"""
    ),
    templates_email_album_invite_template: str = typer.Option(
        ...,
        "--templates-email-album-invite-template",
        help=r"""Album invite template""",
    ),
    templates_email_album_update_template: str = typer.Option(
        ...,
        "--templates-email-album-update-template",
        help=r"""Album update template""",
    ),
    templates_email_welcome_template: str = typer.Option(
        ..., "--templates-email-welcome-template", help=r"""Welcome template"""
    ),
    theme_custom_css: str = typer.Option(
        ..., "--theme-custom-css", help=r"""Custom CSS for theming"""
    ),
    trash_days: int = typer.Option(
        ..., "--trash-days", help=r"""Days""", min=0, max=9007199254740991
    ),
    trash_enabled: bool = typer.Option(..., "--trash-enabled", help=r"""Enabled"""),
    upload_max_age: int = typer.Option(
        ...,
        "--upload-max-age",
        help=r"""Lifetime of an incomplete upload in seconds""",
        min=1,
        max=9007199254740991,
    ),
    upload_max_append_size: int = typer.Option(
        ...,
        "--upload-max-append-size",
        help=r"""Maximum content size of a single upload request in bytes""",
        min=1,
        max=9007199254740991,
    ),
    upload_max_size: int = typer.Option(
        ...,
        "--upload-max-size",
        help=r"""Maximum upload size in bytes""",
        min=1,
        max=9007199254740991,
    ),
    upload_min_append_size: int = typer.Option(
        ...,
        "--upload-min-append-size",
        help=r"""Minimum content size of a single upload request in bytes""",
        min=0,
        max=9007199254740991,
    ),
    upload_min_size: int = typer.Option(
        ...,
        "--upload-min-size",
        help=r"""Minimum size in bytes of an upload that is not sent in one request""",
        min=1,
        max=9007199254740991,
    ),
    user_delete_delay: int = typer.Option(
        ...,
        "--user-delete-delay",
        help=r"""Delete delay""",
        min=1,
        max=9007199254740991,
    ),
    unset: list[UpdateAdminConfigUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update the system configuration

    [link=https://api.immich.app/endpoints/config-admin/updateAdminConfig]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(
        json_data,
        ["backup", "database", "cronExpression"],
        backup_database_cron_expression,
    )
    set_nested(json_data, ["backup", "database", "enabled"], backup_database_enabled)
    set_nested(
        json_data,
        ["backup", "database", "keepLastAmount"],
        backup_database_keep_last_amount,
    )
    set_nested(json_data, ["ffmpeg", "accel"], ffmpeg_accel)
    set_nested(json_data, ["ffmpeg", "accelDecode"], ffmpeg_accel_decode)
    set_nested(
        json_data, ["ffmpeg", "acceptedAudioCodecs"], ffmpeg_accepted_audio_codecs
    )
    set_nested(json_data, ["ffmpeg", "acceptedContainers"], ffmpeg_accepted_containers)
    set_nested(
        json_data, ["ffmpeg", "acceptedVideoCodecs"], ffmpeg_accepted_video_codecs
    )
    set_nested(json_data, ["ffmpeg", "bframes"], ffmpeg_bframes)
    set_nested(json_data, ["ffmpeg", "cqMode"], ffmpeg_cq_mode)
    set_nested(json_data, ["ffmpeg", "crf"], ffmpeg_crf)
    set_nested(json_data, ["ffmpeg", "gopSize"], ffmpeg_gop_size)
    set_nested(json_data, ["ffmpeg", "maxBitrate"], ffmpeg_max_bitrate)
    set_nested(json_data, ["ffmpeg", "preferredHwDevice"], ffmpeg_preferred_hw_device)
    set_nested(json_data, ["ffmpeg", "preset"], ffmpeg_preset)
    set_nested(json_data, ["ffmpeg", "realtime", "enabled"], ffmpeg_realtime_enabled)
    set_nested(
        json_data, ["ffmpeg", "realtime", "resolutions"], ffmpeg_realtime_resolutions
    )
    set_nested(
        json_data, ["ffmpeg", "realtime", "videoCodecs"], ffmpeg_realtime_video_codecs
    )
    set_nested(json_data, ["ffmpeg", "refs"], ffmpeg_refs)
    set_nested(json_data, ["ffmpeg", "targetAudioCodec"], ffmpeg_target_audio_codec)
    set_nested(json_data, ["ffmpeg", "targetResolution"], ffmpeg_target_resolution)
    set_nested(json_data, ["ffmpeg", "targetVideoCodec"], ffmpeg_target_video_codec)
    set_nested(json_data, ["ffmpeg", "temporalAQ"], ffmpeg_temporal_aq)
    set_nested(json_data, ["ffmpeg", "threads"], ffmpeg_threads)
    set_nested(json_data, ["ffmpeg", "tonemap"], ffmpeg_tonemap)
    set_nested(json_data, ["ffmpeg", "transcode"], ffmpeg_transcode)
    set_nested(json_data, ["ffmpeg", "twoPass"], ffmpeg_two_pass)
    set_nested(json_data, ["image", "colorspace"], image_colorspace)
    set_nested(json_data, ["image", "extractEmbedded"], image_extract_embedded)
    set_nested(json_data, ["image", "fullsize", "effort"], image_fullsize_effort)
    set_nested(json_data, ["image", "fullsize", "enabled"], image_fullsize_enabled)
    set_nested(json_data, ["image", "fullsize", "format"], image_fullsize_format)
    if image_fullsize_progressive is not None:
        set_nested(
            json_data,
            ["image", "fullsize", "progressive"],
            image_fullsize_progressive.lower() == "true",
        )
    set_nested(json_data, ["image", "fullsize", "quality"], image_fullsize_quality)
    set_nested(json_data, ["image", "preview", "effort"], image_preview_effort)
    set_nested(json_data, ["image", "preview", "format"], image_preview_format)
    if image_preview_progressive is not None:
        set_nested(
            json_data,
            ["image", "preview", "progressive"],
            image_preview_progressive.lower() == "true",
        )
    set_nested(json_data, ["image", "preview", "quality"], image_preview_quality)
    set_nested(json_data, ["image", "preview", "size"], image_preview_size)
    set_nested(json_data, ["image", "thumbnail", "effort"], image_thumbnail_effort)
    set_nested(json_data, ["image", "thumbnail", "format"], image_thumbnail_format)
    if image_thumbnail_progressive is not None:
        set_nested(
            json_data,
            ["image", "thumbnail", "progressive"],
            image_thumbnail_progressive.lower() == "true",
        )
    set_nested(json_data, ["image", "thumbnail", "quality"], image_thumbnail_quality)
    set_nested(json_data, ["image", "thumbnail", "size"], image_thumbnail_size)
    set_nested(
        json_data,
        ["integrityChecks", "checksumFiles", "cronExpression"],
        integrity_checks_checksum_files_cron_expression,
    )
    set_nested(
        json_data,
        ["integrityChecks", "checksumFiles", "enabled"],
        integrity_checks_checksum_files_enabled,
    )
    set_nested(
        json_data,
        ["integrityChecks", "checksumFiles", "percentageLimit"],
        integrity_checks_checksum_files_percentage_limit,
    )
    set_nested(
        json_data,
        ["integrityChecks", "checksumFiles", "timeLimit"],
        integrity_checks_checksum_files_time_limit,
    )
    set_nested(
        json_data,
        ["integrityChecks", "missingFiles", "cronExpression"],
        integrity_checks_missing_files_cron_expression,
    )
    set_nested(
        json_data,
        ["integrityChecks", "missingFiles", "enabled"],
        integrity_checks_missing_files_enabled,
    )
    set_nested(
        json_data,
        ["integrityChecks", "untrackedFiles", "cronExpression"],
        integrity_checks_untracked_files_cron_expression,
    )
    set_nested(
        json_data,
        ["integrityChecks", "untrackedFiles", "enabled"],
        integrity_checks_untracked_files_enabled,
    )
    set_nested(
        json_data,
        ["job", "backgroundTask", "concurrency"],
        job_background_task_concurrency,
    )
    set_nested(json_data, ["job", "editor", "concurrency"], job_editor_concurrency)
    set_nested(
        json_data,
        ["job", "faceDetection", "concurrency"],
        job_face_detection_concurrency,
    )
    set_nested(
        json_data,
        ["job", "integrityCheck", "concurrency"],
        job_integrity_check_concurrency,
    )
    set_nested(json_data, ["job", "library", "concurrency"], job_library_concurrency)
    set_nested(
        json_data,
        ["job", "metadataExtraction", "concurrency"],
        job_metadata_extraction_concurrency,
    )
    set_nested(
        json_data, ["job", "migration", "concurrency"], job_migration_concurrency
    )
    set_nested(
        json_data,
        ["job", "notifications", "concurrency"],
        job_notifications_concurrency,
    )
    set_nested(json_data, ["job", "ocr", "concurrency"], job_ocr_concurrency)
    set_nested(json_data, ["job", "search", "concurrency"], job_search_concurrency)
    set_nested(json_data, ["job", "sidecar", "concurrency"], job_sidecar_concurrency)
    set_nested(
        json_data, ["job", "smartSearch", "concurrency"], job_smart_search_concurrency
    )
    set_nested(
        json_data,
        ["job", "thumbnailGeneration", "concurrency"],
        job_thumbnail_generation_concurrency,
    )
    set_nested(
        json_data,
        ["job", "videoConversion", "concurrency"],
        job_video_conversion_concurrency,
    )
    set_nested(json_data, ["job", "workflow", "concurrency"], job_workflow_concurrency)
    set_nested(
        json_data, ["library", "scan", "cronExpression"], library_scan_cron_expression
    )
    set_nested(json_data, ["library", "scan", "enabled"], library_scan_enabled)
    set_nested(json_data, ["library", "watch", "enabled"], library_watch_enabled)
    set_nested(json_data, ["logging", "enabled"], logging_enabled)
    set_nested(json_data, ["logging", "level"], logging_level)
    set_nested(
        json_data,
        ["machineLearning", "availabilityChecks", "enabled"],
        machine_learning_availability_checks_enabled,
    )
    set_nested(
        json_data,
        ["machineLearning", "availabilityChecks", "interval"],
        machine_learning_availability_checks_interval,
    )
    set_nested(
        json_data,
        ["machineLearning", "availabilityChecks", "timeout"],
        machine_learning_availability_checks_timeout,
    )
    set_nested(
        json_data, ["machineLearning", "clip", "enabled"], machine_learning_clip_enabled
    )
    set_nested(
        json_data,
        ["machineLearning", "clip", "modelName"],
        machine_learning_clip_model_name,
    )
    set_nested(
        json_data,
        ["machineLearning", "duplicateDetection", "enabled"],
        machine_learning_duplicate_detection_enabled,
    )
    set_nested(
        json_data,
        ["machineLearning", "duplicateDetection", "maxDistance"],
        machine_learning_duplicate_detection_max_distance,
    )
    set_nested(json_data, ["machineLearning", "enabled"], machine_learning_enabled)
    set_nested(
        json_data,
        ["machineLearning", "facialRecognition", "enabled"],
        machine_learning_facial_recognition_enabled,
    )
    set_nested(
        json_data,
        ["machineLearning", "facialRecognition", "maxDistance"],
        machine_learning_facial_recognition_max_distance,
    )
    set_nested(
        json_data,
        ["machineLearning", "facialRecognition", "minFaces"],
        machine_learning_facial_recognition_min_faces,
    )
    set_nested(
        json_data,
        ["machineLearning", "facialRecognition", "minScore"],
        machine_learning_facial_recognition_min_score,
    )
    set_nested(
        json_data,
        ["machineLearning", "facialRecognition", "modelName"],
        machine_learning_facial_recognition_model_name,
    )
    set_nested(
        json_data, ["machineLearning", "ocr", "enabled"], machine_learning_ocr_enabled
    )
    set_nested(
        json_data,
        ["machineLearning", "ocr", "maxResolution"],
        machine_learning_ocr_max_resolution,
    )
    set_nested(
        json_data,
        ["machineLearning", "ocr", "minDetectionScore"],
        machine_learning_ocr_min_detection_score,
    )
    set_nested(
        json_data,
        ["machineLearning", "ocr", "minRecognitionScore"],
        machine_learning_ocr_min_recognition_score,
    )
    set_nested(
        json_data,
        ["machineLearning", "ocr", "modelName"],
        machine_learning_ocr_model_name,
    )
    set_nested(json_data, ["machineLearning", "urls"], machine_learning_urls)
    set_nested(json_data, ["map", "darkStyle"], map_dark_style)
    set_nested(json_data, ["map", "enabled"], map_enabled)
    set_nested(json_data, ["map", "lightStyle"], map_light_style)
    set_nested(json_data, ["metadata", "faces", "import"], metadata_faces_import_)
    set_nested(json_data, ["newVersionCheck", "channel"], new_version_check_channel)
    set_nested(json_data, ["newVersionCheck", "enabled"], new_version_check_enabled)
    set_nested(
        json_data, ["nightlyTasks", "clusterNewFaces"], nightly_tasks_cluster_new_faces
    )
    set_nested(
        json_data, ["nightlyTasks", "databaseCleanup"], nightly_tasks_database_cleanup
    )
    set_nested(
        json_data, ["nightlyTasks", "generateMemories"], nightly_tasks_generate_memories
    )
    set_nested(
        json_data,
        ["nightlyTasks", "missingThumbnails"],
        nightly_tasks_missing_thumbnails,
    )
    set_nested(
        json_data,
        ["nightlyTasks", "removeStaleUploads"],
        nightly_tasks_remove_stale_uploads,
    )
    set_nested(json_data, ["nightlyTasks", "startTime"], nightly_tasks_start_time)
    set_nested(
        json_data, ["nightlyTasks", "syncQuotaUsage"], nightly_tasks_sync_quota_usage
    )
    set_nested(
        json_data,
        ["notifications", "apprise", "configId"],
        notifications_apprise_config_id,
    )
    set_nested(
        json_data,
        ["notifications", "apprise", "enabled"],
        notifications_apprise_enabled,
    )
    set_nested(
        json_data,
        ["notifications", "apprise", "password"],
        notifications_apprise_password,
    )
    set_nested(
        json_data,
        ["notifications", "apprise", "timeout"],
        notifications_apprise_timeout,
    )
    set_nested(
        json_data, ["notifications", "apprise", "url"], notifications_apprise_url
    )
    set_nested(
        json_data,
        ["notifications", "apprise", "username"],
        notifications_apprise_username,
    )
    set_nested(
        json_data, ["notifications", "smtp", "enabled"], notifications_smtp_enabled
    )
    set_nested(json_data, ["notifications", "smtp", "from"], notifications_smtp_from_)
    set_nested(
        json_data, ["notifications", "smtp", "replyTo"], notifications_smtp_reply_to
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "host"],
        notifications_smtp_transport_host,
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "ignoreCert"],
        notifications_smtp_transport_ignore_cert,
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "password"],
        notifications_smtp_transport_password,
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "port"],
        notifications_smtp_transport_port,
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "secure"],
        notifications_smtp_transport_secure,
    )
    set_nested(
        json_data,
        ["notifications", "smtp", "transport", "username"],
        notifications_smtp_transport_username,
    )
    if oauth_account_management_url is not None:
        set_nested(
            json_data, ["oauth", "accountManagementUrl"], oauth_account_management_url
        )
    set_nested(
        json_data, ["oauth", "allowInsecureRequests"], oauth_allow_insecure_requests
    )
    set_nested(json_data, ["oauth", "autoLaunch"], oauth_auto_launch)
    set_nested(json_data, ["oauth", "autoRegister"], oauth_auto_register)
    set_nested(json_data, ["oauth", "buttonText"], oauth_button_text)
    set_nested(json_data, ["oauth", "clientId"], oauth_client_id)
    set_nested(json_data, ["oauth", "clientSecret"], oauth_client_secret)
    set_nested(json_data, ["oauth", "defaultStorageQuota"], oauth_default_storage_quota)
    set_nested(json_data, ["oauth", "enabled"], oauth_enabled)
    set_nested(json_data, ["oauth", "endSessionEndpoint"], oauth_end_session_endpoint)
    set_nested(json_data, ["oauth", "issuerUrl"], oauth_issuer_url)
    set_nested(
        json_data, ["oauth", "mobileOverrideEnabled"], oauth_mobile_override_enabled
    )
    set_nested(json_data, ["oauth", "mobileRedirectUri"], oauth_mobile_redirect_uri)
    set_nested(
        json_data, ["oauth", "profileSigningAlgorithm"], oauth_profile_signing_algorithm
    )
    set_nested(json_data, ["oauth", "prompt"], oauth_prompt)
    set_nested(json_data, ["oauth", "roleClaim"], oauth_role_claim)
    set_nested(json_data, ["oauth", "scope"], oauth_scope)
    set_nested(json_data, ["oauth", "signingAlgorithm"], oauth_signing_algorithm)
    set_nested(json_data, ["oauth", "storageLabelClaim"], oauth_storage_label_claim)
    set_nested(json_data, ["oauth", "storageQuotaClaim"], oauth_storage_quota_claim)
    set_nested(json_data, ["oauth", "timeout"], oauth_timeout)
    set_nested(
        json_data,
        ["oauth", "tokenEndpointAuthMethod"],
        oauth_token_endpoint_auth_method,
    )
    set_nested(json_data, ["passkey", "additionalDomains"], passkey_additional_domains)
    set_nested(json_data, ["passkey", "domain"], passkey_domain)
    set_nested(json_data, ["passkey", "enabled"], passkey_enabled)
    set_nested(json_data, ["passwordLogin", "enabled"], password_login_enabled)
    set_nested(json_data, ["reverseGeocoding", "enabled"], reverse_geocoding_enabled)
    set_nested(json_data, ["server", "externalDomain"], server_external_domain)
    set_nested(json_data, ["server", "loginPageMessage"], server_login_page_message)
    set_nested(json_data, ["server", "publicUsers"], server_public_users)
    set_nested(json_data, ["storageTemplate", "enabled"], storage_template_enabled)
    set_nested(
        json_data,
        ["storageTemplate", "hashVerificationEnabled"],
        storage_template_hash_verification_enabled,
    )
    set_nested(json_data, ["storageTemplate", "template"], storage_template_template)
    set_nested(
        json_data,
        ["templates", "email", "albumInviteTemplate"],
        templates_email_album_invite_template,
    )
    set_nested(
        json_data,
        ["templates", "email", "albumUpdateTemplate"],
        templates_email_album_update_template,
    )
    set_nested(
        json_data,
        ["templates", "email", "welcomeTemplate"],
        templates_email_welcome_template,
    )
    set_nested(json_data, ["theme", "customCss"], theme_custom_css)
    set_nested(json_data, ["trash", "days"], trash_days)
    set_nested(json_data, ["trash", "enabled"], trash_enabled)
    set_nested(json_data, ["upload", "maxAge"], upload_max_age)
    set_nested(json_data, ["upload", "maxAppendSize"], upload_max_append_size)
    set_nested(json_data, ["upload", "maxSize"], upload_max_size)
    set_nested(json_data, ["upload", "minAppendSize"], upload_min_append_size)
    set_nested(json_data, ["upload", "minSize"], upload_min_size)
    set_nested(json_data, ["user", "deleteDelay"], user_delete_delay)
    for field in unset:
        set_nested(
            json_data,
            {
                "oauth-default-storage-quota": ["oauth", "defaultStorageQuota"],
                "passkey-domain": ["passkey", "domain"],
                "upload-max-append-size": ["upload", "maxAppendSize"],
                "upload-max-size": ["upload", "maxSize"],
                "upload-min-append-size": ["upload", "minAppendSize"],
            }[field.value],
            None,
        )
    admin_config_dto = AdminConfigDto.model_validate(json_data)
    kwargs["admin_config_dto"] = admin_config_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.config_admin.update_admin_config, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
