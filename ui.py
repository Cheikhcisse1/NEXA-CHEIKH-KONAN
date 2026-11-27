"""Interface Gradio de NEXA Digital School : thème clair et sobre, profil à gauche, conversation au centre."""
from pathlib import Path
import logging
import os
import gradio as gr

from agent import Agent
from config import PROFILES

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
AVATAR_IMAGE = ASSETS_DIR / "nexa_avatar.png"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("nexa.ui")
agent = Agent()

# Une question type par thématique (exigence D1 : au moins 6 exemples cliquables)
EXAMPLES = [
    ("🎓 Étudiants", "Combien d'étudiants y a-t-il par promotion ?"),
    ("👥 Intervenants", "Quels intervenants ont des contrats qui se terminent bientôt ?"),
    ("🗓️ Planning", "Affiche les prochaines séances du planning."),
    ("📄 Absences", "Quelle est la situation des absences de ETU-0001 ?"),
    ("📊 Notes", "Quelles sont les notes de ETU-0001 et que dit la règle de validation ?"),
    ("🤝 Alternance", "Quelles conventions d'alternance sont en attente ?"),
    ("📨 Demandes", "Combien de demandes administratives sont en cours ?"),
    ("🏫 Salles", "Y a-t-il des conflits de salle ?"),
]

DROITS_PROFIL = {
    "Direction": "Accès à toutes les données de l'école.",
    "Scolarité": "Étudiants, absences, notes, demandes, alternances. Pas de contrats intervenants.",
    "Ressources humaines": "Intervenants, contrats et heures déclarées. Pas de notes ni d'absences.",
    "Planning": "Séances, salles et modules. Pas de données individuelles d'étudiants.",
    "Assistant pédagogique": "Planning et absences. Pas de notes ni de données financières.",
}

# Force le thème clair, même si le navigateur est en mode sombre (évite les textes illisibles).
HEAD = """
<script>
(function () {
  const u = new URL(window.location.href);
  if (u.searchParams.get('__theme') !== 'light') {
    u.searchParams.set('__theme', 'light');
    window.location.replace(u.toString());
  }
})();
</script>
"""

CSS = r"""
:root { --nexa:#5b21b6; --nexa-2:#7c3aed; --ink:#111827; --muted:#6b7280; --line:#e5e7eb; --bg:#f6f7fb; }
body, .gradio-container { background: var(--bg) !important; }
.gradio-container { max-width: 1280px !important; margin: 0 auto !important; padding: 16px 20px !important; }
footer { display: none !important; }

/* En-tête compact */
#topbar { display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap;
          background:#fff; border:1px solid var(--line); border-radius:14px; padding:14px 18px; }
#topbar .brand { display:flex; align-items:center; gap:12px; }
#topbar .logo { width:40px; height:40px; border-radius:10px; display:grid; place-items:center; color:#fff;
                font-weight:800; font-size:18px; background:linear-gradient(135deg,var(--nexa),var(--nexa-2)); }
#topbar .title { font-size:17px; font-weight:700; color:var(--ink); line-height:1.2; }
#topbar .subtitle { font-size:12.5px; color:var(--muted); }
#topbar .badge { font-size:12px; font-weight:600; color:#5b21b6; background:#f3efff; border:1px solid #e4dbff;
                 border-radius:999px; padding:6px 12px; white-space:nowrap; }

/* Barre latérale */
#sidebar { background:#fff; border:1px solid var(--line); border-radius:14px; padding:16px !important; gap:14px; }
.side-title { font-size:12px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:var(--muted); margin:0; }
#droits { font-size:13px; line-height:1.5; color:#374151; background:#f9fafb; border:1px solid var(--line);
          border-radius:10px; padding:10px 12px; }
#droits b { color:var(--nexa); }
.domaines { display:flex; flex-wrap:wrap; gap:6px; }
.domaines span { font-size:12px; color:#374151; background:#f3f4f6; border-radius:8px; padding:5px 9px; }
.avert { font-size:12px; line-height:1.5; color:#6b7280; border-top:1px solid var(--line); padding-top:12px; }

/* Zone de conversation */
#main { background:#fff; border:1px solid var(--line); border-radius:14px; padding:16px !important; gap:12px; }
#chatbot { border:1px solid var(--line) !important; border-radius:12px !important; background:#fcfcfd !important; }
#chatbot .message { font-size:14.5px !important; line-height:1.6 !important; }
#chatbot .message-wrap .bot, #chatbot .message.bot { max-width:100% !important; width:100% !important; }
#chatbot table { font-size:13px !important; width:auto !important; border-collapse:collapse !important; display:block; overflow-x:auto; }
#chatbot th, #chatbot td { white-space:nowrap !important; padding:6px 10px !important; border-bottom:1px solid var(--line) !important; text-align:left !important; }
#chatbot th { background:#f5f3ff !important; color:#4c1d95 !important; font-weight:600 !important; }
#message-box textarea { font-size:14.5px !important; border-radius:10px !important; }
#send-btn { background:linear-gradient(135deg,var(--nexa),var(--nexa-2)) !important; color:#fff !important;
            border:0 !important; border-radius:10px !important; font-weight:600 !important; }
.ex-label { font-size:12px; font-weight:600; color:var(--muted); margin:4px 0 0; }
.ex-btn { font-size:12.5px !important; font-weight:500 !important; color:#374151 !important; background:#fff !important;
          border:1px solid var(--line) !important; border-radius:999px !important; box-shadow:none !important; }
.ex-btn:hover { border-color:#c4b5fd !important; background:#f5f3ff !important; color:var(--nexa) !important; }
#footer-note { color:var(--muted); font-size:11.5px; text-align:center; padding:6px 0 0; line-height:1.6; }
@media (max-width: 860px) { .gradio-container { padding:10px !important; } }
"""


def respond(message, history, profile):
    """Ajoute une réponse à l'historique Gradio, sans exposer de trace technique."""
    history = list(history or [])
    if not message or not message.strip():
        return "", history
    history.append({"role": "user", "content": message.strip()})
    try:
        answer = agent.answer(message.strip(), profile, history)
    except Exception:
        log.exception("Erreur non gérée pendant le traitement d'une demande")
        answer = "Une erreur technique empêche momentanément le traitement. Réessayez dans quelques instants."
    history.append({"role": "assistant", "content": answer})
    return "", history


def clear_conversation():
    return [], ""


def droits_html(profile):
    return f"<div id='droits'><b>{profile}</b><br>{DROITS_PROFIL.get(profile, '')}</div>"


def changer_profil(profile):
    """Changer de profil vide la conversation : aucune donnée d'un profil ne reste visible pour un autre."""
    return droits_html(profile), [], ""


with gr.Blocks(title="NEXA | Assistant administratif") as demo:
    gr.HTML("""
    <header id="topbar">
      <div class="brand">
        <div class="logo">N</div>
        <div>
          <div class="title">NEXA — Assistant administratif</div>
          <div class="subtitle">NEXA Digital School · données de l'école et procédures, avec sources citées</div>
        </div>
      </div>
      <span class="badge">✦ Vous échangez avec une IA · vérifiez les informations importantes</span>
    </header>
    """)

    with gr.Row(equal_height=False):
        with gr.Column(scale=1, min_width=260, elem_id="sidebar"):
            gr.HTML("<p class='side-title'>Profil</p>")
            profile = gr.Dropdown(choices=PROFILES, value="Direction", show_label=False, interactive=True,
                                  container=False)
            droits = gr.HTML(droits_html("Direction"))
            gr.HTML("""
            <p class='side-title'>Domaines couverts</p>
            <div class="domaines">
              <span>Étudiants</span><span>Intervenants</span><span>Planning</span><span>Absences</span>
              <span>Notes</span><span>Alternance</span><span>Demandes</span><span>Salles</span>
            </div>
            """)
            reset = gr.Button("↺ Nouvelle conversation", variant="secondary", size="sm")
            gr.HTML("""
            <div class="avert">Les droits du profil sont appliqués par le serveur. Les courriers sont proposés
            en <b>brouillon à valider par un humain</b> : rien n'est envoyé automatiquement.</div>
            """)

        with gr.Column(scale=3, min_width=360, elem_id="main"):
            chat = gr.Chatbot(
                show_label=False, height=520, elem_id="chatbot",
                buttons=["copy"],
                avatar_images=(None, str(AVATAR_IMAGE) if AVATAR_IMAGE.exists() else None),
                placeholder=("<div style='text-align:center;padding:40px 20px;color:#6b7280'>"
                             "<div style='font-size:22px;font-weight:700;color:#111827;margin-bottom:6px'>Bonjour, je suis NEXA.</div>"
                             "Posez une question en langage naturel, ou choisissez un exemple ci-dessous.</div>"),
            )
            with gr.Row(equal_height=True):
                msg = gr.Textbox(placeholder="Ex. : Quels justificatifs sont en attente pour ETU-0001 ?",
                                 show_label=False, lines=1, max_lines=5, scale=8, container=False,
                                 elem_id="message-box", autofocus=True)
                send = gr.Button("Envoyer", scale=1, min_width=110, elem_id="send-btn")
            gr.HTML("<p class='ex-label'>Exemples par thématique</p>")
            with gr.Row():
                boutons = [gr.Button(label, size="sm", elem_classes="ex-btn", min_width=0) for label, _ in EXAMPLES[:4]]
            with gr.Row():
                boutons += [gr.Button(label, size="sm", elem_classes="ex-btn", min_width=0) for label, _ in EXAMPLES[4:]]

    gr.HTML("""
    <div id="footer-note">NEXA Digital School · Assistant IA interne · Données fictives et pseudonymisées ·
    Vérifiez les informations importantes avant toute décision.</div>
    """)

    msg.submit(respond, [msg, chat, profile], [msg, chat])
    send.click(respond, [msg, chat, profile], [msg, chat])
    reset.click(clear_conversation, outputs=[chat, msg])
    profile.change(changer_profil, inputs=profile, outputs=[droits, chat, msg])
    for bouton, (_, question) in zip(boutons, EXAMPLES):
        bouton.click(lambda q=question: q, outputs=msg)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        show_error=False,
        theme=gr.themes.Soft(primary_hue="violet", secondary_hue="slate", neutral_hue="slate",
                             font=[gr.themes.GoogleFont("Inter"), "system-ui", "sans-serif"]),
        css=CSS,
        head=HEAD,
        allowed_paths=[str(ASSETS_DIR)],
    )
