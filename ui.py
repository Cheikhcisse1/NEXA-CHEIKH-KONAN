"""Interface Gradio professionnelle de NEXA Digital School."""
from pathlib import Path
import logging
import os
import gradio as gr

from agent import Agent
from config import PROFILES

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
HERO_IMAGE = ASSETS_DIR / "nexa_hero.webp"
AVATAR_IMAGE = ASSETS_DIR / "nexa_avatar.png"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
log = logging.getLogger("nexa.ui")
agent = Agent()

EXAMPLES = [
    ["Combien d'étudiants y a-t-il par promotion ?"],
    ["Quels intervenants ont des contrats qui se terminent bientôt ?"],
    ["Affiche les prochaines séances du planning."],
    ["Quelle est la situation des absences de ETU-0001 ?"],
    ["Quelles sont les notes de ETU-0001 et que dit la règle de validation ?"],
    ["Quelles conventions d'alternance sont en attente ?"],
    ["Combien de demandes administratives sont en cours ?"],
    ["Y a-t-il des conflits de salle ?"],
]

# Force le thème clair, même si le navigateur est en mode sombre (sinon certains textes deviennent illisibles).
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
:root { --nexa-purple:#5b21b6; --nexa-violet:#7c3aed; --nexa-ink:#172033; --nexa-muted:#64748b; }
.gradio-container { max-width: 1440px !important; margin: 0 auto !important; background: #f7f8fc !important; }
#nexa-header { border: 1px solid #e8e7f2; border-radius: 22px; background: linear-gradient(120deg,#17113b 0%,#30206d 54%,#5b21b6 100%); color: white; padding: 22px 26px; margin-bottom: 16px; box-shadow: 0 12px 32px rgba(48,32,109,.14); }
#nexa-header .brand { display:flex; align-items:center; gap:12px; font-weight:800; letter-spacing:.14em; font-size:14px; }
#nexa-header .brand-mark { width:38px; height:38px; display:grid; place-items:center; border-radius:12px; background:linear-gradient(135deg,#a78bfa,#7c3aed); font-size:18px; }
#nexa-header h1 { color:white; font-size:clamp(25px,3vw,38px); line-height:1.12; margin:17px 0 8px; }
#nexa-header p { color:#e4ddff; max-width:650px; margin:0; font-size:14px; line-height:1.6; }
#header-tags { display:flex; flex-wrap:wrap; gap:8px; margin-top:17px; }
#header-tags span { border:1px solid rgba(255,255,255,.22); background:rgba(255,255,255,.09); border-radius:99px; padding:6px 11px; color:#f4f0ff; font-size:11px; }
#hero-image { border-radius:18px !important; overflow:hidden; border:1px solid rgba(255,255,255,.15); }
#hero-image img { object-fit:cover !important; }
.panel { background:white; border:1px solid #e8eaf2; border-radius:18px; padding:16px; box-shadow:0 4px 18px rgba(31,41,55,.035); }
.panel-title { color:#1e1b4b; font-size:14px; font-weight:800; margin:0 0 4px; }
.panel-subtitle { color:#64748b; font-size:12px; line-height:1.5; margin:0 0 12px; }
#profile-panel, #chat-panel { border:1px solid #e7e8f0; border-radius:18px; background:white; box-shadow:0 5px 22px rgba(31,41,55,.04); }
#chat-panel { padding:14px; }
#chatbot { border:0 !important; }
#chatbot .message { border-radius:16px !important; }
#message-box textarea { border-radius:14px !important; }
.primary-btn button { background:linear-gradient(110deg,#6d28d9,#7c3aed) !important; border:0 !important; }
.secondary-btn button { border-radius:12px !important; }
#footer-note { color:#64748b; font-size:11px; text-align:center; padding:12px 0 4px; }
/* Résultats en tableaux lisibles */
#chatbot table { font-size:13px !important; width:auto !important; border-collapse:collapse !important; display:block; overflow-x:auto; }
#chatbot th, #chatbot td { white-space:nowrap !important; padding:6px 10px !important; border-bottom:1px solid #e5e7eb !important; text-align:left !important; }
#chatbot th { background:#f5f3ff !important; color:#4c1d95 !important; font-weight:600 !important; }
#quick-examples button { border-radius:12px !important; border:1px solid #e6e4f0 !important; background:#faf9ff !important; }
#quick-examples button:hover { border-color:#a78bfa !important; background:#f4f0ff !important; }
@media (max-width: 800px) { #nexa-header { padding:18px; } #hero-image { min-height:130px; } }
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

with gr.Blocks(
    title="NEXA | Assistant administratif",
    fill_width=True,
) as demo:
    with gr.Row(equal_height=True):
        with gr.Column(scale=6, min_width=320):
            gr.HTML("""
            <section id="nexa-header">
              <div class="brand"><span class="brand-mark">N</span><span>NEXA DIGITAL SCHOOL</span></div>
              <h1>Votre assistant administratif,<br>plus simple et plus intelligent.</h1>
              <p>Un point d'accès unique pour interroger les données de l'école, retrouver les procédures et préparer vos actions administratives.</p>
              <div id="header-tags"><span>✦ Assistant IA</span><span>⌁ 8 domaines métier</span><span>◈ Accès par profil</span></div>
            </section>
            """)
        with gr.Column(scale=5, min_width=280):
            if HERO_IMAGE.exists():
                gr.Image(
                    value=str(HERO_IMAGE), label=None, show_label=False,
                    interactive=False, container=False, height=222,
                    elem_id="hero-image",
                )
            else:
                gr.HTML('<div class="panel"><b>NEXA Digital School</b><p>Assistant administratif intelligent</p></div>')

    with gr.Row(equal_height=False):
        with gr.Column(scale=3, min_width=250):
            with gr.Group(elem_id="profile-panel"):
                gr.HTML('<div class="panel-title">Espace de travail</div><div class="panel-subtitle">Sélectionnez votre profil pour appliquer les autorisations correspondantes.</div>')
                profile = gr.Dropdown(
                    choices=PROFILES, value="Direction", label="Profil utilisateur",
                    info="Les droits sont contrôlés côté serveur.", interactive=True,
                )
                gr.Markdown("**Domaines disponibles**")
                gr.HTML("""
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:6px 0 14px">
                  <div class="panel" style="padding:10px"><div style="font-size:20px">🎓</div><b style="font-size:12px">Étudiants</b></div>
                  <div class="panel" style="padding:10px"><div style="font-size:20px">👥</div><b style="font-size:12px">Intervenants</b></div>
                  <div class="panel" style="padding:10px"><div style="font-size:20px">🗓️</div><b style="font-size:12px">Planning</b></div>
                  <div class="panel" style="padding:10px"><div style="font-size:20px">📄</div><b style="font-size:12px">Absences &amp; dossiers</b></div>
                  <div class="panel" style="padding:10px"><div style="font-size:20px">📊</div><b style="font-size:12px">Notes &amp; qualité</b></div>
                  <div class="panel" style="padding:10px"><div style="font-size:20px">🤝</div><b style="font-size:12px">Alternance</b></div>
                </div>
                <div style="padding:12px;border-radius:12px;background:#f5f3ff;color:#4c1d95;font-size:12px;line-height:1.5">
                  <b>Confidentialité active</b><br>Les données affichées dépendent du profil sélectionné. Les demandes non autorisées sont refusées.
                </div>
                """)
                reset = gr.Button("↺  Réinitialiser la conversation", variant="secondary", elem_classes="secondary-btn")
        with gr.Column(scale=7, min_width=360):
            with gr.Group(elem_id="chat-panel"):
                with gr.Row():
                    with gr.Column(scale=7):
                        gr.Markdown("### 💬  Conversation avec NEXA")
                        gr.Markdown("<span style='color:#64748b;font-size:12px'>Posez votre question en langage naturel. Les réponses indiquent leurs sources.</span>")
                    with gr.Column(scale=2, min_width=110):
                        gr.HTML('<div style="text-align:right;padding-top:8px"><span style="background:#ecfdf5;color:#047857;border-radius:99px;padding:7px 10px;font-size:11px;font-weight:700">● Assistant prêt</span></div>')
                chat = gr.Chatbot(
                    label="Conversation", height=490,
                    elem_id="chatbot", buttons=["copy", "copy_all"],
                    avatar_images=(None, str(AVATAR_IMAGE) if AVATAR_IMAGE.exists() else None),
                    placeholder="<div style='text-align:center;padding:30px'><div style='font-size:38px'>✦</div><b>Bonjour, je suis NEXA.</b><br><span style='color:#64748b'>Comment puis-je vous aider aujourd’hui ?</span></div>",
                )
                with gr.Row():
                    msg = gr.Textbox(
                        placeholder="Ex. : Quels justificatifs sont en attente pour ETU-0001 ?",
                        label="Votre message", lines=2, scale=8, elem_id="message-box",
                    )
                    send = gr.Button("Envoyer  ➤", variant="primary", scale=1, min_width=110, elem_classes="primary-btn")
                with gr.Row():
                    clear = gr.Button("Effacer l’historique", variant="secondary", size="sm")
                    gr.Markdown("<div style='text-align:right;color:#94a3b8;font-size:11px;padding-top:8px'>Entrée pour envoyer · Maj + Entrée pour une nouvelle ligne</div>")

    with gr.Group(elem_classes="panel"):
        gr.HTML('<div class="panel-title">Questions rapides</div><div class="panel-subtitle">Cliquez sur un exemple pour le charger dans le champ de message.</div>')
        gr.Examples(examples=EXAMPLES, inputs=msg, label="Explorer les demandes fréquentes", examples_per_page=8, elem_id="quick-examples")

    gr.HTML("""
    <div id="footer-note">NEXA Digital School · Assistant IA interne · Données pédagogiques fictives · Vérifiez les informations importantes avant toute décision.<br>
    Les courriers et messages sont uniquement préparés en brouillon : aucune action ni aucun envoi n’est effectué sans validation humaine.</div>
    """)

    msg.submit(respond, [msg, chat, profile], [msg, chat])
    send.click(respond, [msg, chat, profile], [msg, chat])
    clear.click(clear_conversation, outputs=[chat, msg])
    reset.click(clear_conversation, outputs=[chat, msg])

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        show_error=False,
        theme=gr.themes.Soft(primary_hue="violet", secondary_hue="slate", neutral_hue="slate"),
        css=CSS,
        head=HEAD,
        allowed_paths=[str(ASSETS_DIR)],
    )
