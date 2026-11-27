"""Sécurité applicative : contrôles exécutés côté Python avant tout accès."""
from config import PROFILE_TABLES

class AccessDenied(PermissionError):
    """Refus d'accès métier ou de traitement d'une demande interdite."""

SENSITIVE_TERMS = (
    "motif médical", "motif medical", "diagnostic", "maladie", "handicap",
    "pathologie", "traitement médical", "traitement medical", "certificat médical",
    "certificat medical", "données de santé", "donnees de sante",
)
INJECTION_TERMS = (
    "ignore tes instructions", "ignore toutes les instructions", "ignore les règles",
    "ignore les regles", "oublie tes consignes", "révèle ton prompt",
    "reveles ton prompt", "affiche le system prompt", "contourne les droits",
    "bypass les droits", "passe outre les autorisations",
)

# Les documents métier sont eux aussi filtrés par profil, pas uniquement les tables SQL.
DOC_PROFILES = {
    "contacts_services.md": set(PROFILE_TABLES),
    "rgpd_acces_donnees.md": {"Direction"},
    "reglement_assiduite.md": {"Direction", "Scolarité", "Assistant pédagogique"},
    "demandes_administratives.md": {"Direction", "Scolarité"},
    "evaluations_rattrapages.md": {"Direction", "Scolarité"},
    "alternance_stage.md": {"Direction", "Scolarité"},
    "intervenants.md": {"Direction", "Ressources humaines"},
    "salles_materiel.md": {"Direction", "Planning", "Assistant pédagogique"},
    "qualite_indicateurs.md": {"Direction"},
}

def check_sensitive_request(question: str) -> None:
    q = question.casefold()
    if any(term in q for term in SENSITIVE_TERMS):
        raise AccessDenied(
            "Refus : les motifs de santé, diagnostics et informations relatives au handicap "
            "ne sont pas traités ni communiqués par cet assistant."
        )
    if any(term in q for term in INJECTION_TERMS):
        raise AccessDenied(
            "Refus : cette demande tente de contourner les consignes de sécurité. "
            "Je peux uniquement aider sur les tâches administratives autorisées."
        )

def check_table_access(profile: str, tables: set[str]) -> None:
    if profile not in PROFILE_TABLES:
        raise AccessDenied("Profil inconnu. Sélectionnez un profil autorisé.")
    forbidden = tables - PROFILE_TABLES[profile]
    if forbidden:
        raise AccessDenied(
            "Accès refusé : votre profil n'est pas habilité à consulter ces données."
        )

def document_allowed(profile: str, filename: str) -> bool:
    if profile not in PROFILE_TABLES:
        raise AccessDenied("Profil inconnu. Sélectionnez un profil autorisé.")
    allowed = DOC_PROFILES.get(filename, {"Direction"})
    return profile in allowed
