"""Configuration centrale du prototype NEXA."""
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "nexa.db"
DOCS_DIR = BASE_DIR / "docs"
DATE_REFERENCE = "2026-12-07"  # Date figée explicitement dans le kit pédagogique.
MAX_ROWS = 20
MAX_AGENT_TURNS = 5
PROFILES = ["Direction", "Scolarité", "Ressources humaines", "Planning", "Assistant pédagogique"]
PROFILE_TABLES = {
    "Direction": {"promotions", "etudiants", "intervenants", "modules", "salles", "seances", "absences", "notes", "entreprises", "alternances", "demandes", "declarations_heures"},
    "Scolarité": {"promotions", "etudiants", "absences", "notes", "alternances", "entreprises", "demandes"},
    "Ressources humaines": {"intervenants", "declarations_heures"},
    "Planning": {"seances", "salles", "modules"},
    "Assistant pédagogique": {"seances", "salles", "modules", "absences"},
}
