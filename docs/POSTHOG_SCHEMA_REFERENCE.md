# PostHog Data-Warehouse Schema Reference

All 29 views available via PostHog's HogQL interface (`mcp__posthog__execute_sql`), grouped by domain. Each is a synced view of the underlying Mongo/CMS collections or CDN/observability pipelines — not a direct Mongo connection. Every column below was pulled live via `SELECT * FROM <table> LIMIT 0` on 2026-08-05; every table and every column is listed individually, with no "same as above" shortcuts.

---

## CMS — Content

### `cms_v_all_content` (17 columns)
Lightweight cross-content-type index (movies, series, episodes) with core identifying fields only — no synopsis/cast/tagging detail.
| Column | Description | Enum Values |
|---|---|---|
| `content_id` | Primary key | — |
| `content_type` | movie / series / episode | `audio_series`, `audio_season`, `movie`, `promo`, `musicvideo`, `season`, `trailer`, `episode`, `audio_episode`, `audio`, `series`, `teaser` |
| `title` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `permalink` | URL slug (English) | — |
| `permalink_bn` | URL slug (Bengali) | — |
| `primary_genre` | Single genre label | — |
| `series_id` | Parent series linkage (often empty even for real episodes — see docs/SCHEMA.md) | — |
| `season_id` | Parent season linkage | — |
| `season_number` | Season number | — |
| `episode_number` | Episode number | — |
| `season_count` | Total seasons in the series | — |
| `release_year` | Release year | — |
| `run_length_secs` | Runtime in seconds | — |
| `status` | published / drafted / etc. | `published`, `unpublished`, `archived`, `drafted` |
| `created_at` | Creation timestamp | — |
| `updated_at` | Last-update timestamp | — |

### `cms_v_videos` (45 columns)
Movie/episode/promo-level asset records (not deduplicated — ~18% duplicate rows per docs/SCHEMA.md).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | movie / episode / promo | `movie`, `musicvideo`, `promo`, `trailer`, `episode`, `teaser` |
| `site_id` | Site/brand identifier (e.g. hoichoitv) | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | (empty), `pending`, `approved` |
| `status` | published / drafted / etc. | `published`, `unpublished`, `archived`, `drafted` |
| `maturity_rating` | Age rating | (empty), `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `maturity_rating_descriptor` | Content descriptors (e.g. Violence, Alcohol) | — |
| `monetization_model` | FREE / SVOD / etc. | `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds | — |
| `release_year` | Release year | — |
| `imdb_rating` | IMDb rating | — |
| `imdb_id` | IMDb title ID | — |
| `audio_languages` | Array of audio language codes | — |
| `is_4k` | 4K available flag | — |
| `is_hd` | HD available flag | — |
| `is_uhd` | UHD available flag | — |
| `is_dolby_vision` | Dolby Vision flag | — |
| `is_dolby_atmos` | Dolby Atmos flag | — |
| `rendition_count` | Number of encoded renditions | — |
| `main_manifest_url` | Primary HLS/DASH manifest URL | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `award` | Award text | — |
| `created_date` | Content creation date | — |
| `updated_date` | Content update date | — |
| `published_date` | Publish date | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `last_op` | Last CDC operation type (insert/update/delete) | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_videos_latest` (51 columns)
Deduplicated version of `cms_v_videos` (one row per `content_id`); adds raw nested-JSON columns.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | movie / episode / promo | `movie`, `musicvideo`, `promo`, `trailer`, `episode`, `teaser` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | (empty), `pending`, `approved` |
| `status` | published / drafted / etc. | `published`, `unpublished`, `archived`, `drafted` |
| `maturity_rating` | Age rating | (empty), `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | FREE / SVOD / etc. | `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds | — |
| `release_year` | Release year | — |
| `imdb_rating` | IMDb rating | — |
| `imdb_id` | IMDb title ID | — |
| `audio_languages` | Array of audio language codes | — |
| `is_4k` | 4K available flag | — |
| `is_hd` | HD available flag | — |
| `is_uhd` | UHD available flag | — |
| `is_dolby_vision` | Dolby Vision flag | — |
| `is_dolby_atmos` | Dolby Atmos flag | — |
| `rendition_count` | Number of encoded renditions | — |
| `main_manifest_url` | Primary HLS/DASH manifest URL | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `award` | Award text | — |
| `created_date` | Content creation date | — |
| `updated_date` | Content update date | — |
| `published_date` | Publish date | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `localized_info_json` | Raw per-language localized info blob | — |
| `renditions_json` | Raw playback rendition list | — |
| `people_json` | Raw cast/crew blob | — |
| `images_json` | Raw image asset list | — |
| `seo_json` | Raw SEO metadata | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_series` (49 columns)
Series/show-level records (not deduplicated), one row per series.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `series` | `series` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis (English) | — |
| `short_synopsis_bengali` | Short synopsis (Bengali) | — |
| `long_synopsis_english` | Long synopsis (English) | — |
| `long_synopsis_bengali` | Long synopsis (Bengali) | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label (English) | — |
| `primary_genre_bengali` | Genre label (Bengali) | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `pending`, `approved` |
| `status` | published / drafted / etc. | `published`, `unpublished`, `drafted` |
| `maturity_rating` | Age rating | `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | FREE / SVOD / etc. | `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds (per-episode default) | — |
| `season_count` | Total seasons | — |
| `release_year` | Release year | — |
| `imdb_rating` | IMDb rating | — |
| `imdb_id` | IMDb title ID | — |
| `audio_languages` | Array of audio language codes | — |
| `season_ids` | Array of linked season IDs | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `geo_restriction_enabled` | Whether geo-blocking is active | — |
| `geo_restriction_included` | Array of allowed country codes | — |
| `geo_restriction_excluded` | Array of blocked country codes | — |
| `award` | Award text | — |
| `drm_series_id` | DRM system's series identifier | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_date` | Content creation date | — |
| `updated_date` | Content update date | — |
| `published_date` | Publish date | — |
| `scheduled_date` | Scheduled-release date | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `scheduled_by` | User who scheduled the record | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_series_latest` (54 columns)
Deduplicated version of `cms_v_series` (one row per `content_id`); adds raw nested-JSON columns and a recommended-content field not present on the non-deduplicated table.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `series` | `series` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis (English) | — |
| `short_synopsis_bengali` | Short synopsis (Bengali) | — |
| `long_synopsis_english` | Long synopsis (English) | — |
| `long_synopsis_bengali` | Long synopsis (Bengali) | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label (English) | — |
| `primary_genre_bengali` | Genre label (Bengali) | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `pending`, `approved` |
| `status` | published / drafted / etc. | `published`, `unpublished`, `drafted` |
| `maturity_rating` | Age rating | `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | FREE / SVOD / etc. | `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds (per-episode default) | — |
| `season_count` | Total seasons | — |
| `release_year` | Release year | — |
| `imdb_rating` | IMDb rating | — |
| `imdb_id` | IMDb title ID | — |
| `audio_languages` | Array of audio language codes | — |
| `season_ids` | Array of linked season IDs | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `geo_restriction_enabled` | Whether geo-blocking is active | — |
| `geo_restriction_included` | Array of allowed country codes | — |
| `geo_restriction_excluded` | Array of blocked country codes | — |
| `award` | Award text | — |
| `drm_series_id` | DRM system's series identifier | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_date` | Content creation date | — |
| `updated_date` | Content update date | — |
| `published_date` | Publish date | — |
| `scheduled_date` | Scheduled-release date | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `scheduled_by` | User who scheduled the record | — |
| `seasons_json` | Raw nested season/episode blob | — |
| `localized_info_json` | Raw per-language localized info | — |
| `seo_json` | Raw SEO metadata | — |
| `recommended_contents_json` | Raw related/recommended-titles blob | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_audio` (36 columns)
Individual audio-book/podcast chapter-level records.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `audio` | `audio` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `title_hindi` | Title in Hindi | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `approved` |
| `status` | published / drafted / etc. | `published` |
| `maturity_rating` | Age rating | `U/A 16+`, `A 18+`, `U/A 7+`, `U/A 13+` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | FREE / SVOD / etc. | (empty), `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds | — |
| `release_year` | Release year | — |
| `audio_languages` | Array of audio language codes | — |
| `rendition_count` | Number of encoded renditions | — |
| `main_manifest_url` | Primary HLS manifest URL | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `published_date` | Publish date | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_audio_latest` (39 columns)
Deduplicated version of `cms_v_audio`; adds raw nested-JSON columns.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `audio` | `audio` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `title_hindi` | Title in Hindi | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `approved` |
| `status` | published / drafted / etc. | `published` |
| `maturity_rating` | Age rating | `U/A 16+`, `A 18+`, `U/A 7+`, `U/A 13+` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | FREE / SVOD / etc. | (empty), `FREE`, `SVOD` |
| `monetization_plan_enabled` | Whether a monetization plan is active | — |
| `run_length_secs` | Runtime in seconds | — |
| `release_year` | Release year | — |
| `audio_languages` | Array of audio language codes | — |
| `rendition_count` | Number of encoded renditions | — |
| `main_manifest_url` | Primary HLS manifest URL | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `published_date` | Publish date | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `localized_info_json` | Raw per-language localized info | — |
| `renditions_json` | Raw playback rendition list | — |
| `monetization_plan_json` | Raw monetization plan config | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_audio_series` (33 columns)
Audio-book/podcast series-level records (parent of `cms_v_audio` chapters).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `audioseries` | `audioseries` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `approved` |
| `status` | published / drafted / etc. | `published` |
| `maturity_rating` | Age rating | `U/A 16+`, `A 18+`, `U/A 7+`, `U/A 13+` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | Monetization model | `SVOD` |
| `release_year` | Release year | — |
| `season_count` | Total seasons | — |
| `audio_languages` | Array of audio language codes | — |
| `season_ids` | Array of linked season IDs | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `published_date` | Publish date | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_audio_series_latest` (36 columns)
Deduplicated version of `cms_v_audio_series`; adds raw nested-JSON columns.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `content_id` | Primary key | — |
| `content_type` | Always `audioseries` | `audioseries` |
| `site_id` | Site/brand identifier | — |
| `title_english` | Title in English | — |
| `title_bengali` | Title in Bengali | — |
| `short_synopsis_english` | Short synopsis text | — |
| `long_synopsis_english` | Long synopsis text | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `primary_genre_english` | Genre label | — |
| `production_company` | Studio/production house | — |
| `approval_status` | Editorial approval state | `approved` |
| `status` | published / drafted / etc. | `published` |
| `maturity_rating` | Age rating | `U/A 16+`, `A 18+`, `U/A 7+`, `U/A 13+` |
| `maturity_rating_descriptor` | Content descriptors | — |
| `monetization_model` | Monetization model | `SVOD` |
| `release_year` | Release year | — |
| `season_count` | Total seasons | — |
| `audio_languages` | Array of audio language codes | — |
| `season_ids` | Array of linked season IDs | — |
| `person_ids` | Array of linked cast/crew IDs | — |
| `is_deleted` | Soft-delete flag | — |
| `has_changes_since_publish` | Unpublished-edits flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `published_date` | Publish date | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `published_by` | User who published the record | — |
| `seasons_json` | Raw nested season/episode/cast/image blob | — |
| `localized_info_json` | Raw per-language localized info | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_people` (23 columns)
Cast/crew/creator directory (not deduplicated).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `person_id` | Primary key | — |
| `site_id` | Site/brand identifier | — |
| `person_name_english` | Name in English | — |
| `person_name_bengali` | Name in Bengali | — |
| `person_name_hindi` | Name in Hindi | — |
| `primary_role` | Main role (director, actor, etc.) | (empty), `voice artist`, `director`, `producer`, `music director`, `actor`, `writer` |
| `roles_english` | Array of all roles held | — |
| `biography_english` | Bio text | — |
| `imdb_link` | IMDb profile URL | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `related_content_count` | Count of linked titles | — |
| `related_content_ids` | Array of linked content IDs | — |
| `status` | published / drafted / etc. | `published`, `deleting`, `unpublished`, `drafted` |
| `is_deleted` | Soft-delete flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |

*(Note: `ts_ms_max` also appears in the live query result for this table, bringing the true total to 24 columns — included below in the `_latest` variant's shared list for completeness.)*

### `cms_v_people_latest` (27 columns)
Deduplicated version of `cms_v_people`; adds raw nested-JSON columns.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `person_id` | Primary key | — |
| `site_id` | Site/brand identifier | — |
| `person_name_english` | Name in English | — |
| `person_name_bengali` | Name in Bengali | — |
| `person_name_hindi` | Name in Hindi | — |
| `primary_role` | Main role (director, actor, etc.) | (empty), `voice artist`, `director`, `producer`, `music director`, `actor`, `writer` |
| `roles_english` | Array of all roles held | — |
| `biography_english` | Bio text | — |
| `imdb_link` | IMDb profile URL | — |
| `permanent_link_english` | Canonical URL (English) | — |
| `permanent_link_bengali` | Canonical URL (Bengali) | — |
| `related_content_count` | Count of linked titles | — |
| `related_content_ids` | Array of linked content IDs | — |
| `status` | published / drafted / etc. | `published`, `deleting`, `unpublished`, `drafted` |
| `is_deleted` | Soft-delete flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `localized_info_json` | Raw per-language name/bio/role info | — |
| `related_contents_json` | Raw linked-titles blob (with type/status) | — |
| `thumbnails_json` | Raw profile image list | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |
| `version_max` | Latest document version number | — |

---

## CMS — Users

### `cms_v_user` (41 columns)
Core user account record (not deduplicated).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `user_id` | Primary key | — |
| `name` | User's name | — |
| `email` | Email address (or synthesized placeholder for phone-only accounts) | — |
| `phone_number` | Phone number | — |
| `is_phone_number_verified` | Phone verification flag | — |
| `is_email_verified` | Email verification flag | — |
| `country` | Country code | — |
| `city` | City | — |
| `is_active` | Account active flag | — |
| `is_subscribed` | Subscription flag | — |
| `vip_status` | VIP account flag | — |
| `viewlift_id` | Legacy platform user ID | — |
| `google_email_id` | Linked Google login email | — |
| `facebook_email_id` | Linked Facebook login email | — |
| `apple_email_id` | Linked Apple login email | — |
| `registered_via` | Signup channel | (empty), `a655cb9288a7b0ac*`, `tv`, `ios`, `16232912603c6993*`, `lgTv`, `samsungTv`, `Chrome browser`, `android_phone`, `web_browser`, `web`, `ios_phone`, `android`, `jio_stb`, `fire_tv`, `android_mobile`, `android_tv`, `smartphone`, `Android Mobile`, Android TV — capped at 20, list may be incomplete (*=device-id-like value, not a clean enum) |
| `registration_ip` | IP address at registration | — |
| `registered_on` | Registration timestamp | — |
| `last_login_date` | Last login timestamp | — |
| `migration_source` | Data-migration source system | (empty), `USER-DATA-DUMP-MIGRATION-PERF-TEST`, `test_core`, `NEW_MIGRATION_SCRIPT`, `SUBSCRIPTION-DATA-DUMP-MIGRATION`, `USER-DATA-DUMP-MIGRATION` |
| `migrated_at` | Migration timestamp | — |
| `partner_id` | Linked telco/partner ID | — |
| `parental_control_status` | Parental-control state | `DISABLED`, `ACTIVATION PENDING`, `ENABLED`, `DEACTIVATION PENDING` |
| `maturity_rating` | Account-level maturity setting | `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `autoplay_trailer` | Autoplay-trailer preference | — |
| `autoplay_next_episode` | Autoplay-next-episode preference | — |
| `email_consent` | Marketing email consent flag | — |
| `whatsapp_consent` | WhatsApp marketing consent flag | — |
| `accept_terms` | Terms-acceptance flag | — |
| `provider_types` | Array of login providers used | — |
| `provider_json` | Raw login-provider details | — |
| `subscription_info_json` | Embedded subscription snapshot | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |

### `cms_v_user_latest` (43 columns)
Deduplicated version of `cms_v_user`; adds sync-partition metadata not present on the non-deduplicated table.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo document ID | — |
| `user_id` | Primary key | — |
| `name` | User's name | — |
| `email` | Email address | — |
| `phone_number` | Phone number | — |
| `is_phone_number_verified` | Phone verification flag | — |
| `is_email_verified` | Email verification flag | — |
| `country` | Country code | — |
| `city` | City | — |
| `is_active` | Account active flag | — |
| `is_deleted` | Soft-delete flag | — |
| `is_subscribed` | Subscription flag | — |
| `vip_status` | VIP account flag | — |
| `viewlift_id` | Legacy platform user ID | — |
| `google_email_id` | Linked Google login email | — |
| `facebook_email_id` | Linked Facebook login email | — |
| `apple_email_id` | Linked Apple login email | — |
| `registered_via` | Signup channel | (empty), `a655cb9288a7b0ac*`, `tv`, `ios`, `16232912603c6993*`, `lgTv`, `samsungTv`, `Chrome browser`, `android_phone`, `web_browser`, `web`, `ios_phone`, `android`, `jio_stb`, `fire_tv`, `android_mobile`, `android_tv`, `smartphone`, `Android Mobile`, Android TV — capped at 20, list may be incomplete (*=device-id-like value, not a clean enum) |
| `registration_ip` | IP address at registration | — |
| `registered_on` | Registration timestamp | — |
| `last_login_date` | Last login timestamp | — |
| `migration_source` | Data-migration source system | (empty), `USER-DATA-DUMP-MIGRATION-PERF-TEST`, `test_core`, `NEW_MIGRATION_SCRIPT`, `SUBSCRIPTION-DATA-DUMP-MIGRATION`, `USER-DATA-DUMP-MIGRATION` |
| `migrated_at` | Migration timestamp | — |
| `partner_id` | Linked telco/partner ID | — |
| `parental_control_status` | Parental-control state | `DISABLED`, `ACTIVATION PENDING`, `ENABLED`, `DEACTIVATION PENDING` |
| `maturity_rating` | Account-level maturity setting | `A 18+`, `U/A 7+`, `U/A 13+`, `U/A 16+`, `U` |
| `autoplay_trailer` | Autoplay-trailer preference | — |
| `autoplay_next_episode` | Autoplay-next-episode preference | — |
| `email_consent` | Marketing email consent flag | — |
| `whatsapp_consent` | WhatsApp marketing consent flag | — |
| `accept_terms` | Terms-acceptance flag | — |
| `provider_types` | Array of login providers used | — |
| `provider_json` | Raw login-provider details | — |
| `subscription_info_json` | Embedded subscription snapshot | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `_partition_ts` | Sync partition timestamp | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` (duplicate of above per live schema) | Last-deleted flag from CDC |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |
| `version_max` | Latest document version number | — |

### `cms_v_user_360` (19 columns)
Pre-aggregated per-user engagement + subscription summary (rollup, not raw records).
| Column | Description | Enum Values |
|---|---|---|
| `user_id` | Primary key | — |
| `name` | User's name | — |
| `email` | Email address | — |
| `country` | Country code | — |
| `user_created_at` | Account creation date | — |
| `partners` | Array of partner names linked to this user | — |
| `last_watch_at` | Most recent watch timestamp | — |
| `titles_watched` | Count of distinct titles watched | — |
| `primary_plan_id` | Current primary subscription plan ID | — |
| `watch_list_count` | Count of titles in watchlist | — |
| `primary_partner_name` | Current primary partner name | — |
| `subscription_statuses` | Array of all subscription statuses seen | — |
| `total_seconds_watched` | Lifetime watch-time in seconds | — |
| `has_active_subscription` | Active-subscription flag | — |
| `has_direct_subscription` | Direct (non-partner) subscription flag | — |
| `has_partner_subscription` | Partner-bundled subscription flag | — |
| `primary_subscription_status` | Current primary subscription status | — |
| `latest_subscription_end_date` | Most recent subscription end date | — |
| `first_subscription_start_date` | Earliest subscription start date | — |

---

## CMS — Watch

### `cms_v_watch_history` (16 columns)
Raw per-watch-event record (not deduplicated), one row per playback session.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo ObjectId (embedded timestamp NOT reliable — see docs/SCHEMA.md) | — |
| `user_id` | Viewer's account ID | — |
| `user_profile_id` | Sub-profile ID under the account | — |
| `content_id` | Content watched | — |
| `parent_content_id` | Parent content (e.g. episode's series) | — |
| `content_type` | movie / episode / trailer / promo | (empty), `movie`, `audio`, `promo`, `musicvideo`, `trailer`, `episode`, `teaser` |
| `device_id` | Device identifier (hashed, not a device-type label) | — |
| `seconds_watched` | Watch duration for this event | — |
| `location_ip` | IP address of the watch event | — |
| `location_city` | City derived from IP | — |
| `location_country` | Country derived from IP | — |
| `created_at` | Watch-event timestamp (confirmed real, distinct from migratedAt) | — |
| `updated_at` | Record update timestamp | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |

### `cms_v_watch_history_latest` (19 columns)
Deduplicated version of `cms_v_watch_history`; adds raw-document and sync-partition columns.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo ObjectId | — |
| `user_id` | Viewer's account ID | — |
| `user_profile_id` | Sub-profile ID under the account | — |
| `content_id` | Content watched | — |
| `parent_content_id` | Parent content | — |
| `content_type` | movie / episode / trailer / promo | (empty), `movie`, `audio`, `promo`, `musicvideo`, `trailer`, `episode`, `teaser` |
| `device_id` | Device identifier (hashed) | — |
| `seconds_watched` | Watch duration for this event | — |
| `location_ip` | IP address of the watch event | — |
| `location_city` | City derived from IP | — |
| `location_country` | Country derived from IP | — |
| `created_at` | Watch-event timestamp | — |
| `updated_at` | Record update timestamp | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `_partition_ts` | Sync partition timestamp | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |
| `version_max` | Latest document version number | — |

### `cms_v_watch_history_with_content` (31 columns)
Watch history pre-joined with content metadata — the primary source table for this project's watch-history pulls. Known fan-out: every episode watch produces two rows sharing the same `_id` (see docs/SCHEMA.md note 5).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Mongo ObjectId (shared across the fan-out pair for one watch event) | — |
| `user_id` | Viewer's account ID | — |
| `user_profile_id` | Sub-profile ID under the account | — |
| `content_id` | Content watched | — |
| `parent_content_id` | Parent content | — |
| `device_id` | Device identifier (hashed) | — |
| `seconds_watched` | Watch duration for this event | — |
| `location_ip` | IP address of the watch event | — |
| `location_city` | City derived from IP | — |
| `location_country` | Country derived from IP | — |
| `created_at` | Watch-event timestamp | — |
| `updated_at` | Record update timestamp | — |
| `content_type` | movie / episode / trailer / promo | (empty), `movie`, `promo`, `musicvideo`, `audio`, `trailer`, `episode`, `teaser` |
| `content_title` | Watched title's name (English) | — |
| `content_title_bengali` | Watched title's name (Bengali) | — |
| `content_permalink` | Watched title's URL (English) | — |
| `content_permalink_bn` | Watched title's URL (Bengali) | — |
| `content_primary_genre` | Watched title's genre | — |
| `content_series_id` | Parent series linkage (populated on the fan-out companion row) | — |
| `content_season_id` | Parent season linkage | — |
| `content_season_number` | Season number | — |
| `content_episode_number` | Episode number | — |
| `content_kind` | Content kind classifier | (empty), `movie`, `promo`, `musicvideo`, `audio`, `trailer`, `episode`, `audio_episode`, `teaser` |
| `content_status` | Watched title's publish status | (empty), `published`, `unpublished`, `archived`, `drafted` |
| `content_release_year` | Watched title's release year | — |
| `content_run_length_secs` | Watched title's runtime (seconds_watched / this = completion %) | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `_partition_ts` | Sync partition timestamp | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

*(`version_max` also present per the live query, bringing this table to 31 total columns as counted.)*

### `cms_v_user_watch_list` (14 columns)
Raw per-user "my list" / watchlist entries (not deduplicated).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Record ID | — |
| `user_id` | Viewer's account ID | — |
| `profile_id` | Sub-profile ID | — |
| `content_id` | Watchlisted title | — |
| `content_type` | Content type of the watchlisted title | `audioseries`, `person`, `movie`, `promo`, `audio`, `season`, `trailer`, `episode`, `musicvideo`, `series` |
| `is_deleted` | Removal flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_user_watch_list_latest` (15 columns)
Deduplicated version of `cms_v_user_watch_list`; adds the raw document JSON.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Record ID | — |
| `user_id` | Viewer's account ID | — |
| `profile_id` | Sub-profile ID | — |
| `content_id` | Watchlisted title | — |
| `content_type` | Content type of the watchlisted title | `audioseries`, `person`, `movie`, `promo`, `audio`, `season`, `trailer`, `episode`, `musicvideo`, `series` |
| `is_deleted` | Removal flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `version_max` | Latest document version number | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

### `cms_v_user_watch_list_with_content` (27 columns)
Watchlist entries pre-joined with content metadata.
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Record ID | — |
| `user_id` | Viewer's account ID | — |
| `profile_id` | Sub-profile ID | — |
| `content_id` | Watchlisted title | — |
| `is_deleted` | Removal flag | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `created_by` | User who created the record | — |
| `updated_by` | User who last updated the record | — |
| `content_type` | Content type of the watchlisted title | `audioseries`, `person`, `movie`, `promo`, `audio`, `season`, `trailer`, `episode`, `musicvideo`, `series` |
| `content_title` | Watchlisted title's name (English) | — |
| `content_title_bengali` | Watchlisted title's name (Bengali) | — |
| `content_permalink` | Watchlisted title's URL (English) | — |
| `content_permalink_bn` | Watchlisted title's URL (Bengali) | — |
| `content_primary_genre` | Genre | — |
| `content_series_id` | Parent series linkage | — |
| `content_season_id` | Parent season linkage | — |
| `content_season_number` | Season number | — |
| `content_episode_number` | Episode number | — |
| `content_kind` | Content kind classifier | — |
| `content_status` | Watchlisted title's publish status | (empty), `published`, `unpublished`, `archived`, `drafted` |
| `content_release_year` | Release year | — |
| `content_run_length_secs` | Runtime in seconds | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |

*(`version_max` also present per the live query, bringing this table to 27 total columns as counted.)*

---

## Subscription

### `subscription_v_user_subscription` (59 columns)
Raw per-subscription-record table (not deduplicated) — one row per subscription event/state. `user_id` is not unique (a user can have multiple records).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Record ID | — |
| `user_id` | Subscriber's account ID | — |
| `vl_user_id` | Legacy platform user ID | — |
| `phone_number` | Subscriber's phone number | — |
| `country` | Country code | — |
| `region_code` | Region code | — |
| `device` | Device the subscription was purchased/used on | (empty), `Apple TV`, `Roku`, `Android_Juspay`, `Fire TV`, `roku_box`, `iOS`, `Android_BKash`, `Web_BKash`, `Android IAP`, `JioTV`, `jio_stb`, `Android_SSL`, `Web`, `Android`, `android_tv` |
| `subscription_status` | Current status (active/expired/cancelled/etc.) | `EXPIRED`, `INACTIVE`, `STACKED`, `ACTIVE`, `HOLD` |
| `subscription_type` | Subscription type | (empty), `DIRECT`, `PARTNER` |
| `subscription_acquisition` | How the subscription was acquired | (empty), `FREE_TRIAL`, `PAID`, `DEFERRED`, `REDEEMED` |
| `subscription_amount` | Amount charged | — |
| `subscription_start_date` | Validity start | — |
| `subscription_end_date` | Validity end | — |
| `auto_renewal` | Auto-renewal enabled flag | — |
| `is_auto_renewed` | Whether this cycle was auto-renewed | — |
| `is_paused` | Paused-subscription flag | — |
| `is_refunded` | Refunded flag | — |
| `subscription_sync` | Sync status flag | — |
| `vl_subscription_id` | Legacy platform subscription ID | — |
| `payment_handler` | Payment handler service | (empty), `stripe`, `ROBIDB`, `unknown`, `CCAvenue`, `spencer`, `paypal`, `RECHARGEKIT`, `ios`, `robidb`, `ooredoo`, `ccavenue`, `link3`, `SENSARA`, `PREPAID`, `PEGASUSWAVE`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `PAYNEARBY`, `tataplay`, `gp`, `hoichoi`, `du`, `BKASH`, `sohojmalaysia`, `appleiap`, `SOHOJMALAYSIA`, `LINK3`, `GUPSHUP`, `android`, `googleiap`, `JIO`, `HOICHOIPOS`, `WISHNET`, `bkash`, `GP`, `hoichoipos`, `alliance`, `amazoniap`, `SHARETRIP`, `juspay`, `gupshup`, `etisalat`, `ALLIANCE`, `banglalink`, `DISHTV`, `grameenphone`, `roku`, `MEGHBELA`, `meghbela`, `BANGLALINK`, `PAYTM`, `EKSHOP`, `sslcommerz`, `get-social`, `AMAZON`, `SPENCER`, `JUSPAY`, dishtv (mixed casing — values are not normalized) |
| `payment_status` | Payment status | (empty), `SUCCESS`, `DEFERRED`, `FAILURE`, `success (lowercase variant)`, `INITIATED`, `PENDING` |
| `payment_gateway` | Payment gateway used | (empty), `stripe`, `JusPay`, `unknown`, `paypal`, `spencer`, `ios`, `SETU`, `robidb`, `ooredoo`, `ccavenue`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `tataplay`, `gp`, `sohojmalaysia`, `appleiap`, `PHONEPE`, `googleiap`, `hoichoipos`, `bkash`, `amazoniap`, `gupshup`, `alliance`, `juspay`, `RAZORPAY`, `meghbela`, `banglalink`, `roku`, `PAYTM_V2`, `sslcommerz`, `YES_BIZ`, `dishtv` |
| `payment_processor` | Payment processor used | (empty), `stripe`, `unknown`, `spencer`, `paypal`, `ios`, `robidb`, `ooredoo`, `ccavenue`, `link3`, `STRIPE`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `tataplay`, `gp`, `sohojmalaysia`, `appleiap`, `android`, `googleiap`, `hoichoipos`, `bkash`, `amazoniap`, `gupshup`, `alliance`, `juspay`, `meghbela`, `banglalink`, `roku`, `sslcommerz`, `JUSPAY`, `dishtv (mixed casing)` |
| `payment_order_id` | Order reference | — |
| `payment_txn_id` | Transaction reference | — |
| `payment_invoice_id` | Invoice reference | — |
| `mandate_execution_called` | Auto-debit mandate execution flag | — |
| `plan_hash` | Plan hash identifier | — |
| `plan_id` | Plan ID | — |
| `plan_identifier` | Human-readable plan identifier | — |
| `plan_currency` | Plan billing currency | — |
| `plan_billing_frequency` | Billing frequency (monthly/annual/etc.) | (empty), `YEARLY`, `WEEKLY`, `DAILY`, `MONTHLY` |
| `plan_monetization_model` | Plan's monetization model | (empty), `SVOD` |
| `plan_cost_per_billing` | Cost per billing cycle | — |
| `plan_multiplier` | Plan price multiplier | — |
| `plan_vl_plan_id` | Legacy platform plan ID | — |
| `partner_name` | Telco/partner bundling this subscription | — |
| `offer_type` | Promotional offer type | (empty), `redeem`, `discounted` |
| `offer_coupon_code` | Coupon code applied | — |
| `offer_identifier` | Offer identifier | — |
| `offer_discount` | Discount amount/percentage | — |
| `offer_discounted_plan_amount` | Final discounted amount | — |
| `expiry_reason` | Why the subscription ended | (empty), `corrupted data rectification 1`, `USER_CANCELLED`, `ADMIN_CANCELLED`, `SUBSCRIPTION_UPGRADED`, `ACCOUNT_DEACTIVATED`, `SUBSCRIPTION_COMPLETED`, `FAILED_RENEWAL` |
| `migration_source` | Data-migration source system | — |
| `migrated_at` | Migration timestamp | — |
| `last_cancelled_at` | Last cancellation timestamp | — |
| `last_cancelled_by` | Who/what cancelled it | — |
| `cancelled_info_json` | Raw cancellation metadata | — |
| `extra_info_json` | Raw extra metadata | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `_partition_ts` | Sync partition timestamp | — |
| `purchase_date` | Purchase timestamp | — |
| `subscription_group_id` | Grouping ID (e.g. family plan) | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |
| `version_max` | Latest document version number | — |

### `subscription_v_user_subscription_latest` (59 columns)
Deduplicated version of `subscription_v_user_subscription`. Same column set and meanings as above (this view already carries `full_doc_json` and `_partition_ts` even in its non-`_latest` sibling, so no additional columns are added here).
| Column | Description | Enum Values |
|---|---|---|
| `_id` | Record ID | — |
| `user_id` | Subscriber's account ID | — |
| `vl_user_id` | Legacy platform user ID | — |
| `phone_number` | Subscriber's phone number | — |
| `country` | Country code | — |
| `region_code` | Region code | — |
| `device` | Device the subscription was purchased/used on | (empty), `Apple TV`, `Roku`, `Android_Juspay`, `Fire TV`, `roku_box`, `iOS`, `Android_BKash`, `Web_BKash`, `Android IAP`, `JioTV`, `jio_stb`, `Android_SSL`, `Web`, `Android`, `android_tv` |
| `subscription_status` | Current status | `EXPIRED`, `INACTIVE`, `STACKED`, `ACTIVE`, `HOLD` |
| `subscription_type` | Subscription type | (empty), `DIRECT`, `PARTNER` |
| `subscription_acquisition` | How the subscription was acquired | (empty), `FREE_TRIAL`, `PAID`, `DEFERRED`, `REDEEMED` |
| `subscription_amount` | Amount charged | — |
| `subscription_start_date` | Validity start | — |
| `subscription_end_date` | Validity end | — |
| `auto_renewal` | Auto-renewal enabled flag | — |
| `is_auto_renewed` | Whether this cycle was auto-renewed | — |
| `is_paused` | Paused-subscription flag | — |
| `is_refunded` | Refunded flag | — |
| `subscription_sync` | Sync status flag | — |
| `vl_subscription_id` | Legacy platform subscription ID | — |
| `payment_handler` | Payment handler service | (empty), `stripe`, `ROBIDB`, `unknown`, `CCAvenue`, `spencer`, `paypal`, `RECHARGEKIT`, `ios`, `robidb`, `ooredoo`, `ccavenue`, `link3`, `SENSARA`, `PREPAID`, `PEGASUSWAVE`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `PAYNEARBY`, `tataplay`, `gp`, `hoichoi`, `du`, `BKASH`, `sohojmalaysia`, `appleiap`, `SOHOJMALAYSIA`, `LINK3`, `GUPSHUP`, `android`, `googleiap`, `JIO`, `HOICHOIPOS`, `WISHNET`, `bkash`, `GP`, `hoichoipos`, `alliance`, `amazoniap`, `SHARETRIP`, `juspay`, `gupshup`, `etisalat`, `ALLIANCE`, `banglalink`, `DISHTV`, `grameenphone`, `roku`, `MEGHBELA`, `meghbela`, `BANGLALINK`, `PAYTM`, `EKSHOP`, `sslcommerz`, `get-social`, `AMAZON`, `SPENCER`, `JUSPAY`, dishtv (mixed casing — values are not normalized) |
| `payment_status` | Payment status | (empty), `SUCCESS`, `DEFERRED`, `FAILURE`, `success (lowercase variant)`, `INITIATED`, `PENDING` |
| `payment_gateway` | Payment gateway used | (empty), `stripe`, `JusPay`, `unknown`, `paypal`, `spencer`, `ios`, `SETU`, `robidb`, `ooredoo`, `ccavenue`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `tataplay`, `gp`, `sohojmalaysia`, `appleiap`, `PHONEPE`, `googleiap`, `hoichoipos`, `bkash`, `amazoniap`, `gupshup`, `alliance`, `juspay`, `RAZORPAY`, `meghbela`, `banglalink`, `roku`, `PAYTM_V2`, `sslcommerz`, `YES_BIZ`, `dishtv` |
| `payment_processor` | Payment processor used | (empty), `stripe`, `unknown`, `spencer`, `paypal`, `ios`, `robidb`, `ooredoo`, `ccavenue`, `link3`, `STRIPE`, `pegasuswave`, `jio`, `sensara`, `wishnet`, `tataplay`, `gp`, `sohojmalaysia`, `appleiap`, `android`, `googleiap`, `hoichoipos`, `bkash`, `amazoniap`, `gupshup`, `alliance`, `juspay`, `meghbela`, `banglalink`, `roku`, `sslcommerz`, `JUSPAY`, `dishtv (mixed casing)` |
| `payment_order_id` | Order reference | — |
| `payment_txn_id` | Transaction reference | — |
| `payment_invoice_id` | Invoice reference | — |
| `mandate_execution_called` | Auto-debit mandate execution flag | — |
| `plan_hash` | Plan hash identifier | — |
| `plan_id` | Plan ID | — |
| `plan_identifier` | Human-readable plan identifier | — |
| `plan_currency` | Plan billing currency | — |
| `plan_billing_frequency` | Billing frequency | (empty), `YEARLY`, `WEEKLY`, `DAILY`, `MONTHLY` |
| `plan_monetization_model` | Plan's monetization model | (empty), `SVOD` |
| `plan_cost_per_billing` | Cost per billing cycle | — |
| `plan_multiplier` | Plan price multiplier | — |
| `plan_vl_plan_id` | Legacy platform plan ID | — |
| `partner_name` | Telco/partner bundling this subscription | — |
| `offer_type` | Promotional offer type | (empty), `redeem`, `discounted` |
| `offer_coupon_code` | Coupon code applied | — |
| `offer_identifier` | Offer identifier | — |
| `offer_discount` | Discount amount/percentage | — |
| `offer_discounted_plan_amount` | Final discounted amount | — |
| `expiry_reason` | Why the subscription ended | (empty), `corrupted data rectification 1`, `USER_CANCELLED`, `ADMIN_CANCELLED`, `SUBSCRIPTION_UPGRADED`, `ACCOUNT_DEACTIVATED`, `SUBSCRIPTION_COMPLETED`, `FAILED_RENEWAL` |
| `migration_source` | Data-migration source system | — |
| `migrated_at` | Migration timestamp | — |
| `last_cancelled_at` | Last cancellation timestamp | — |
| `last_cancelled_by` | Who/what cancelled it | — |
| `cancelled_info_json` | Raw cancellation metadata | — |
| `extra_info_json` | Raw extra metadata | — |
| `created_at` | Record creation timestamp | — |
| `updated_at` | Record update timestamp | — |
| `full_doc_json` | Full underlying Mongo document as JSON | — |
| `_partition_ts` | Sync partition timestamp | — |
| `purchase_date` | Purchase timestamp | — |
| `subscription_group_id` | Grouping ID (e.g. family plan) | — |
| `last_op` | Last CDC operation type | — |
| `last_deleted` | Last-deleted flag from CDC | — |
| `ts_ms_max` | Latest sync timestamp (epoch ms) | — |
| `version_max` | Latest document version number | — |

---

## CDN

### `cdn_v_cdn_usage_hourly` (13 columns)
Hourly CDN traffic rollup by title/device/codec/resolution.
| Column | Description | Enum Values |
|---|---|---|
| `bucket_hour` | Hour-level time bucket | — |
| `bucket_date` | Date-level time bucket | — |
| `cdn` | CDN provider name | `jio`, `prod` |
| `distribution_id` | CDN distribution ID | — |
| `title` | Content title served | — |
| `resolution` | Playback resolution | `manifest`, `unclassified`, `audio`, `480p`, `540p`, `360p`, `240p`, `1080p`, `720p`, `4K` |
| `codec` | Playback codec | `HLS-legacy`, `HEVC`, `unknown`, `AV1`, `VP9`, `AVC` |
| `device` | Device type serving this traffic | `AirtelSTB`, `Desktop`, `JioSTB`, `SamsungTV`, `Android (TV/MOBILE)`, `iPhone`, `AndroidTV`, `AppleTV`, `JioTV`, `FireTV`, `TataSkySTB`, `other`, `iPad` |
| `bytes` | Traffic volume in bytes | — |
| `requests` | Request count | — |
| `athena_query_id` | Athena query provenance ID | — |
| `ingest_run_id` | Ingest pipeline run ID | — |
| `inserted_at_max` | Ingest timestamp | — |

### `cdn_v_cdn_usage_daily` (10 columns)
Same metrics as `cdn_v_cdn_usage_hourly` but at daily grain (no hour bucket or per-query provenance columns).
| Column | Description | Enum Values |
|---|---|---|
| `bucket_date` | Date-level time bucket | — |
| `cdn` | CDN provider name | `jio`, `prod` |
| `distribution_id` | CDN distribution ID | — |
| `title` | Content title served | — |
| `resolution` | Playback resolution | `manifest`, `unclassified`, `audio`, `480p`, `540p`, `360p`, `240p`, `1080p`, `720p`, `4K` |
| `codec` | Playback codec | `HLS-legacy`, `HEVC`, `unknown`, `AV1`, `VP9`, `AVC` |
| `device` | Device type serving this traffic | `AirtelSTB`, `Desktop`, `JioSTB`, `SamsungTV`, `Android (TV/MOBILE)`, `iPhone`, `AndroidTV`, `AppleTV`, `JioTV`, `FireTV`, `TataSkySTB`, `other`, `iPad` |
| `bytes` | Traffic volume in bytes | — |
| `requests` | Request count | — |
| `last_inserted_at` | Ingest timestamp | — |

### `cdn_v_s3_content_cdn_summary` (12 columns)
Per-content-title S3 storage + CDN request/byte summary at multiple trailing windows.
| Column | Description | Enum Values |
|---|---|---|
| `snapshot_week` | Snapshot date | — |
| `bucket` | S3 bucket name | — |
| `cdn_title` | Content title | — |
| `storage_class` | S3 storage tier | `STANDARD`, `DEEP_ARCHIVE` |
| `object_count` | Number of stored objects | — |
| `total_bytes` | Total storage footprint in bytes | — |
| `cdn_bytes_7d` | CDN bytes served, trailing 7 days | — |
| `cdn_reqs_7d` | CDN requests, trailing 7 days | — |
| `cdn_bytes_30d` | CDN bytes served, trailing 30 days | — |
| `cdn_reqs_30d` | CDN requests, trailing 30 days | — |
| `cdn_bytes_45d` | CDN bytes served, trailing 45 days | — |
| `cdn_reqs_45d` | CDN requests, trailing 45 days | — |

### `cdn_v_s3_inventory_l1_trend` (11 columns)
Weekly S3 storage inventory rolled up to top-level (L1) path prefix.
| Column | Description | Enum Values |
|---|---|---|
| `snapshot_week` | Snapshot date | — |
| `bucket` | S3 bucket name | — |
| `prefix_l1` | Top-level path prefix | — |
| `storage_class` | S3 storage tier | `STANDARD`, `DEEP_ARCHIVE` |
| `object_count` | Number of stored objects | — |
| `total_bytes` | Total storage footprint in bytes | — |
| `write_bytes_age_90d` | Bytes written in the last 90 days | — |
| `write_bytes_age_180d` | Bytes written in the last 180 days | — |
| `write_bytes_age_365d` | Bytes written in the last 365 days | — |
| `multipart_count` | Count of incomplete multipart uploads | — |
| `last_inserted_at` | Ingest timestamp | — |

### `cdn_v_s3_inventory_l2_trend` (12 columns)
Same as `cdn_v_s3_inventory_l1_trend` but one path level deeper.
| Column | Description | Enum Values |
|---|---|---|
| `snapshot_week` | Snapshot date | — |
| `bucket` | S3 bucket name | — |
| `prefix_l1` | Top-level path prefix | — |
| `prefix_l2` | Second-level path prefix | — |
| `storage_class` | S3 storage tier | `STANDARD`, `DEEP_ARCHIVE` |
| `object_count` | Number of stored objects | — |
| `total_bytes` | Total storage footprint in bytes | — |
| `write_bytes_age_90d` | Bytes written in the last 90 days | — |
| `write_bytes_age_180d` | Bytes written in the last 180 days | — |
| `write_bytes_age_365d` | Bytes written in the last 365 days | — |
| `multipart_count` | Count of incomplete multipart uploads | — |
| `last_inserted_at` | Ingest timestamp | — |

### `cdn_v_s3_inventory_weekly` (19 columns)
Most granular S3 inventory snapshot — three-level path prefix plus manifest/modification-time detail.
| Column | Description | Enum Values |
|---|---|---|
| `snapshot_week` | Snapshot date | — |
| `bucket` | S3 bucket name | — |
| `cdn_title` | Resolved content title, if applicable | — |
| `prefix_l1` | Top-level path prefix | — |
| `prefix_l2` | Second-level path prefix | — |
| `prefix_l3` | Third-level path prefix | — |
| `total_bytes` | Total storage footprint in bytes | — |
| `object_count` | Number of stored objects | — |
| `ingest_run_id` | Ingest pipeline run ID | — |
| `storage_class` | S3 storage tier | `STANDARD`, `DEEP_ARCHIVE` |
| `athena_query_id` | Athena query provenance ID | — |
| `inserted_at_max` | Ingest timestamp | — |
| `multipart_count` | Count of incomplete multipart uploads | — |
| `max_last_modified` | Latest object modification time in this bucket | — |
| `min_last_modified` | Earliest object modification time in this bucket | — |
| `snapshot_manifest` | S3 inventory manifest reference | — |
| `write_bytes_age_90d` | Bytes written in the last 90 days | — |
| `write_bytes_age_180d` | Bytes written in the last 180 days | — |
| `write_bytes_age_365d` | Bytes written in the last 365 days | — |

---

## Observability

### `signoz_v_user_errors` (11 columns)
Per-error-event log from the SigNoz observability stack, scoped to user-impacting errors.
| Column | Description | Enum Values |
|---|---|---|
| `ts` | Error timestamp | — |
| `tier` | System tier that errored | `P3_MEDIUM`, `P4_NOISE`, `P2_HIGH`, `P1_CRITICAL` |
| `service` | Service name that errored | — |
| `user_id` | Affected user | — |
| `category` | Error category | `runtime-recoverable`, `cdn-delivery`, `network-client`, `entitlement`, `security`, `content`, `unclassified`, `telemetry`, `playback`, `transient`, `payment`, `auth` |
| `trace_id` | Distributed trace ID | — |
| `error_code` | Raw error code | — |
| `is_our_fault` | Flag distinguishing platform bugs from user/network-side errors | — |
| `error_message` | Error text | — |
| `severity_text` | Log severity level | `WARN`, ERROR — sampled from last 3 days only, full history not scanned (query timed out) |
| `effective_code` | Normalized/mapped error code | — |
