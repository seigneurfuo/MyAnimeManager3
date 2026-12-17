from utils import get_paths

app_name = "MyAnimeManager 3"
app_version = "DEV"
app_description = "Un gestionnaire de séries multiplateforme écrit en Python3 et Qt5"
app_name_and_version = f"{app_name} - {app_version}"
release_url = "https://api.github.com/repos/seigneurfuo/MyAnimeManager3/releases/latest"
bugtracker_url = "https://github.com/seigneurfuo/MyAnimeManager3/issues/new"

anime_offline_database_releases_url = "https://api.github.com/repos/manami-project/anime-offline-database/releases/latest"
anime_offline_database_json_url = "https://github.com/manami-project/anime-offline-database/releases/download/{version}/anime-offline-database-minified.json"

# Paths
APPLICATION_DATA_PATH, PROFILES_PATH, IS_PORTABLE = get_paths()

DEFAULT_CONFIG_DATA = {
    "application_stylesheet": None,
    "fusion_theme": True,
    "backups_limit": 10,
    "updates_check": True,
    "friends_enabled": False,
    "custom_data_enabled": False,
    "anime_titles_autocomplete": False,
    "planning_to_watched_alternative_order": False,
    "order_by_alternative_order": False
}

SEASONS_STATES = [
    {"name": "Indéfinie", "icon": "question.png"},
    {"name": "A voir", "icon": "clock.png"},
    {"name": "En cours", "icon": "film.png"},
    {"name": "Terminée", "icon": "tick.png"},
    {"name": "Abandonné", "icon": "cross.png"},
    {"name": "En pause", "icon": "control-pause.png"},
]

RATING_LEVELS = [
    {"name": "Pas d'appréciation", "value": None, "icon": ""},
    {"name": "J'aime", "value": 1, "icon": "thumb-up.png"},
    {"name": "J'aime pas", "value": -1, "icon": "thumb-down.png"}
]

# Mapping des types entre les données du json et les données
# https://github.com/manami-project/anime-offline-database/blob/master/schemas/anime-offline-database.jsonl.schema.json#L38
ANIMES_OFFLINE_DATABASE_TYPES_MAPPER = {
    "TV": 1,
    "MOVIE": 2,
    "OVA": 3,
    "ONA": 3,
    "SPECIAL": 4,
    "UNKNOWN": 1
}

AIRING_COLOR = "#2A8558"
