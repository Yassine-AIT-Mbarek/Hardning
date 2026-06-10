import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    # Initialisation
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Couleurs du thème
    BG_COLOR = RGBColor(11, 19, 43)        # Bleu nuit profond (Slate 950)
    CARD_COLOR = RGBColor(28, 37, 65)      # Bleu ardoise (Slate 900)
    TEXT_MAIN = RGBColor(255, 255, 255)    # Blanc
    TEXT_MUTED = RGBColor(141, 153, 174)   # Gris argenté (Slate 300)
    ACCENT_CYAN = RGBColor(0, 180, 216)    # Cyan électrique
    ACCENT_GREEN = RGBColor(112, 224, 0)   # Vert néon (Ansible/Solution)
    ACCENT_RED = RGBColor(239, 35, 60)      # Rouge alerte (Problématique)

    blank_layout = prs.slide_layouts[6] # Layout vide

    # Helper pour le fond sombre
    def apply_background(slide):
        bg = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
        )
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    # Helper pour créer une diapositive standard avec en-tête
    def add_standard_slide(title_text):
        slide = prs.slides.add_slide(blank_layout)
        apply_background(slide)
        
        # Titre
        txBox = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.8))
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_top = 0
        tf.margin_bottom = 0
        tf.margin_left = 0
        tf.margin_right = 0
        
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Trebuchet MS'
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = TEXT_MAIN
        
        # Ligne de séparation sous le titre
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.733), Inches(0.04)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = ACCENT_CYAN
        line.line.fill.background()
        
        return slide

    # Helper pour ajouter du texte stylisé dans un text_frame
    def add_bullet(tf, text, level=0, color=TEXT_MUTED, size=18, bold=False, before_space=12):
        p = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
        p.text = text
        p.level = level
        p.space_before = Pt(before_space)
        p.font.name = 'Calibri'
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.bold = bold
        return p

    # Helper pour ajouter des notes orateur
    def add_speaker_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        text_frame = notes_slide.notes_text_frame
        text_frame.text = notes_text

    # Helper pour créer une boîte de diagramme stylisée
    def add_diagram_box(slide, left, top, width, height, border_color, fill_color, text_title, text_body, title_color=TEXT_MAIN, title_size=12, body_size=10):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.fill.solid()
        box.fill.fore_color.rgb = fill_color
        box.line.color.rgb = border_color
        box.line.width = Pt(1.5)
        
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.12)
        tf.margin_right = Inches(0.12)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.12)
        
        p = tf.paragraphs[0]
        p.text = text_title
        p.font.name = 'Calibri'
        p.font.size = Pt(title_size)
        p.font.bold = True
        p.font.color.rgb = title_color
        p.alignment = PP_ALIGN.CENTER
        
        if text_body:
            p2 = tf.add_paragraph()
            p2.text = text_body
            p2.font.name = 'Calibri'
            p2.font.size = Pt(body_size)
            p2.font.color.rgb = TEXT_MUTED
            p2.space_before = Pt(5)
            p2.alignment = PP_ALIGN.CENTER
            
        return box

    # Helper pour créer une ligne de liaison dans un diagramme
    def add_diagram_line(slide, left, top, width, height, color=ACCENT_CYAN):
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        line.fill.solid()
        line.fill.fore_color.rgb = color
        line.line.fill.background()
        return line

    # ----------------------------------------------------
    # SLIDE 1 : Titre principal
    # ----------------------------------------------------
    slide1 = prs.slides.add_slide(blank_layout)
    apply_background(slide1)
    
    # Un grand rectangle décoratif à gauche
    dec_bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.4), prs.slide_height)
    dec_bar.fill.solid()
    dec_bar.fill.fore_color.rgb = ACCENT_CYAN
    dec_bar.line.fill.background()

    # Titre Principal
    title_box = slide1.shapes.add_textbox(Inches(1.2), Inches(2.2), Inches(11.0), Inches(2.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "Automatisation du Durcissement de Sécurité avec Ansible"
    p.font.name = 'Trebuchet MS'
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = TEXT_MAIN
    
    # Sous-titre
    p2 = tf.add_paragraph()
    p2.text = "Projet de Fin d'Études (PFE) : Sécurisation d'Infrastructure Web et Base de Données (CIS Benchmarks)"
    p2.font.name = 'Calibri'
    p2.font.size = Pt(20)
    p2.font.color.rgb = ACCENT_CYAN
    p2.space_before = Pt(15)

    # Détails complémentaires
    p3 = tf.add_paragraph()
    p3.text = "Durcissement automatisé d'Ubuntu 24.04 LTS, PostgreSQL & Apache"
    p3.font.name = 'Calibri'
    p3.font.size = Pt(16)
    p3.font.color.rgb = TEXT_MUTED
    p3.space_before = Pt(40)
    
    add_speaker_notes(slide1, 
        "Bonjour à tous et bienvenue dans cette présentation de notre Projet de Fin d'Études (PFE).\n\n"
        "Le sujet porte sur l'automatisation du durcissement (hardening) de sécurité d'une infrastructure informatique.\n"
        "Nous nous focaliserons aujourd'hui sur l'implémentation Ansible qui nous a permis de sécuriser de bout en bout "
        "nos serveurs de base de données PostgreSQL et nos serveurs web Apache, selon les exigences du standard international CIS "
        "pour Ubuntu 24.04 LTS.\n\n"
        "Nous allons voir comment Ansible permet de passer d'un guide théorique complexe à une réalité opérationnelle automatisée, "
        "fiable et documentée."
    )

    # ----------------------------------------------------
    # SLIDE 2 : Contexte du Projet
    # ----------------------------------------------------
    slide2 = add_standard_slide("Contexte du Projet")
    
    # Colonne Gauche (Texte)
    col1 = slide2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf2 = col1.text_frame
    tf2.word_wrap = True
    
    add_bullet(tf2, "Cadre d'étude et Enjeux", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf2, "Projet de Fin d'Études (PFE) axé sur la sécurité défensive (hardening) et l'automatisation des infrastructures système.", level=1)
    
    add_bullet(tf2, "Périmètre de l'Infrastructure", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf2, "Sécurisation d'une architecture applicative classique à deux niveaux (serveur Web d'un côté, serveur de base de données PostgreSQL de l'autre), protégée par un pare-feu réseau.", level=1)
    
    add_bullet(tf2, "Référentiel de Sécurité : CIS Benchmarks", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf2, "Alignement strict sur les recommandations du Center for Internet Security (CIS) pour Ubuntu 24.04 LTS, reconnues mondialement comme le standard de durcissement d'OS.", level=1)

    # Colonne Droite (Image de Contexte / Design Card)
    card2 = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card2.fill.solid()
    card2.fill.fore_color.rgb = CARD_COLOR
    card2.line.color.rgb = ACCENT_CYAN
    card2.line.width = Pt(1.5)
    
    tf_c2 = card2.text_frame
    tf_c2.word_wrap = True
    tf_c2.margin_left = Inches(0.4)
    tf_c2.margin_top = Inches(0.4)
    
    add_bullet(tf_c2, "STANDARDS CIS BENCHMARKS", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
    add_bullet(tf_c2, "Les CIS Benchmarks fournissent des directives de configuration consensuelles et orientées vers la pratique pour sécuriser les systèmes.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_c2, "Dans ce projet, nous appliquons ces règles pour réduire drastiquement la surface d'attaque sur nos serveurs de production.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    
    # Petit badge de conformité
    badge2 = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(4.8), Inches(4.2), Inches(0.9))
    badge2.fill.solid()
    badge2.fill.fore_color.rgb = BG_COLOR
    badge2.line.color.rgb = ACCENT_CYAN
    badge2.line.width = Pt(1)
    badge2.text_frame.text = "RÉFÉRENTIEL CIBLE :\nCIS Ubuntu Linux 24.04 LTS v1.0.0"
    badge2.text_frame.paragraphs[0].font.size = Pt(12)
    badge2.text_frame.paragraphs[0].font.name = 'Calibri'
    badge2.text_frame.paragraphs[0].font.bold = True
    badge2.text_frame.paragraphs[0].font.color.rgb = TEXT_MAIN
    badge2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    add_speaker_notes(slide2,
        "Pour commencer, définissons le contexte de notre projet.\n\n"
        "Ce Projet de Fin d'Études porte sur la sécurité système défensive, aussi appelée 'durcissement' ou 'hardening'. "
        "Nous travaillons sur une infrastructure représentative des besoins des entreprises : un serveur Web exposé "
        "au public (Apache) et un serveur de base de données interne contenant les données critiques (PostgreSQL).\n\n"
        "Pour sécuriser cette infrastructure, nous avons choisi de nous baser sur le CIS Benchmark d'Ubuntu 24.04 LTS. "
        "Ce guide rassemble des centaines de règles validées par des experts mondiaux pour verrouiller un système d'exploitation, "
        "allant de la gestion des droits de fichiers au paramétrage réseau et à l'authentification."
    )

    # ----------------------------------------------------
    # SLIDE 3 : La Problématique
    # ----------------------------------------------------
    slide3 = add_standard_slide("La Problématique de Sécurité")
    
    # Colonne Gauche (Texte)
    col1 = slide3.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf3 = col1.text_frame
    tf3.word_wrap = True
    
    add_bullet(tf3, "Le Défi de la Configuration Manuelle", level=0, color=ACCENT_RED, size=22, bold=True, before_space=0)
    
    add_bullet(tf3, "⚠️ Une complexité ingérable :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf3, "Chaque guide CIS contient des centaines de pages et de commandes. L'application manuelle prend des heures par serveur et est extrêmement fastidieuse.", level=1, size=14)
    
    add_bullet(tf3, "❌ Le risque permanent d'erreur humaine :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf3, "Un administrateur peut oublier de fermer un port, laisser un service par défaut activé, ou mal configurer les permissions d'un fichier sensible (ex: clés SSH).", level=1, size=14)
    
    add_bullet(tf3, "🔄 La dérive de configuration (Config Drift) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf3, "Au fil du temps, des interventions manuelles non documentées modifient les serveurs, créant un écart entre l'état de sécurité théorique et l'état réel.", level=1, size=14)

    # Colonne Droite (Carte Problématique)
    card3 = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card3.fill.solid()
    card3.fill.fore_color.rgb = CARD_COLOR
    card3.line.color.rgb = ACCENT_RED
    card3.line.width = Pt(1.5)
    
    tf_c3 = card3.text_frame
    tf_c3.word_wrap = True
    tf_c3.margin_left = Inches(0.4)
    tf_c3.margin_top = Inches(0.4)
    
    add_bullet(tf_c3, "LE CONSTAT DE DÉPART", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
    add_bullet(tf_c3, "• Manque d'outils visuels de centralisation et de suivi de la conformité pour les décideurs.", level=0, color=TEXT_MUTED, size=16, before_space=20)
    add_bullet(tf_c3, "• Difficulté à auditer instantanément le niveau de sécurité réel de plusieurs serveurs.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_c3, "• Temps d'administration très élevé pour corriger les failles manuellement.", level=0, color=TEXT_MUTED, size=16, before_space=15)

    add_speaker_notes(slide3,
        "Pourquoi le durcissement manuel pose-t-il problème ? C'est ce que nous abordons dans notre problématique.\n\n"
        "Le premier défi est la complexité. Le document CIS officiel fait des centaines de pages. Essayer d'appliquer "
        "chaque règle manuellement sur chaque machine est non seulement extrêmement long, mais c'est aussi une source majeure d'erreurs humaines. "
        "Un port mal fermé ou un droit d'écriture oublié peut suffire à un attaquant.\n\n"
        "Ensuite, il y a la dérive de configuration : un serveur sécurisé aujourd'hui peut voir sa configuration altérée demain "
        "lors d'une maintenance rapide sans que personne ne le documente. Enfin, les administrateurs manquent souvent d'une interface graphique "
        "pour auditer et visualiser en temps réel la topologie de leur réseau et l'état de conformité de leurs serveurs."
    )

    # ----------------------------------------------------
    # SLIDE 4 : La Solution Globale
    # ----------------------------------------------------
    slide4 = add_standard_slide("La Solution Globale Proposée")
    
    # Colonne Gauche (Texte)
    col1 = slide4.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf4 = col1.text_frame
    tf4.word_wrap = True
    
    add_bullet(tf4, "Double approche : Automatisation & Supervision", level=0, color=ACCENT_GREEN, size=22, bold=True, before_space=0)
    
    add_bullet(tf4, "🤖 Sécurisation Automatisée (Ansible) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf4, "Développement de playbooks et rôles réutilisables qui traduisent les recommandations CIS en code (Infrastructure as Code - IaC).", level=1, size=14)
    
    add_bullet(tf4, "💻 Tableau de bord de suivi (Next.js) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf4, "Création d'un dashboard interactif pour représenter visuellement l'infrastructure réseau sous forme de graphe dynamique.", level=1, size=14)
    
    add_bullet(tf4, "🔐 Centralisation & Chiffrement :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf4, "Chiffrement automatique des secrets avec Ansible Vault et sauvegardes chiffrées quotidiennes via GPG.", level=1, size=14)

    # Colonne Droite (Carte Solution)
    card4 = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card4.fill.solid()
    card4.fill.fore_color.rgb = CARD_COLOR
    card4.line.color.rgb = ACCENT_GREEN
    card4.line.width = Pt(1.5)
    
    tf_c4 = card4.text_frame
    tf_c4.word_wrap = True
    tf_c4.margin_left = Inches(0.4)
    tf_c4.margin_top = Inches(0.4)
    
    add_bullet(tf_c4, "BÉNÉFICES DE LA SOLUTION", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
    add_bullet(tf_c4, "✓ Reproductibilité : sécuriser un nouveau serveur à l'identique en moins de 3 minutes.", level=0, color=TEXT_MUTED, size=15, before_space=20)
    add_bullet(tf_c4, "✓ Auditabilité : comparaison instantanée de la configuration réelle par rapport au code cible.", level=0, color=TEXT_MUTED, size=15, before_space=15)
    add_bullet(tf_c4, "✓ Visibilité : interface web claire montrant l'état des serveurs et les connexions réseau.", level=0, color=TEXT_MUTED, size=15, before_space=15)

    add_speaker_notes(slide4,
        "Pour résoudre ces problématiques, nous avons mis en place une solution globale à double composante.\n\n"
        "La première composante est l'automatisation avec Ansible. Nous écrivons les règles de sécurité sous forme de code. "
        "Ainsi, la configuration est standardisée, reproductible et exempte d'erreur humaine. On peut déployer un serveur web "
        "ou de base de données durci en quelques minutes.\n\n"
        "La seconde composante est notre orchestrator-dashboard développé en Next.js. Il offre aux administrateurs réseau "
        "une interface graphique interactive pour visualiser la topologie du réseau et vérifier que le durcissement a bien été appliqué. "
        "C'est l'alliance parfaite de la puissance technique d'Ansible et de la clarté visuelle du dashboard."
    )

    # ----------------------------------------------------
    # SLIDE 5 [NEW] : Qu'est-ce que le Durcissement (Hardening) ?
    # ----------------------------------------------------
    slide_hard = add_standard_slide("Qu'est-ce que le Durcissement (Hardening) ?")
    
    col1 = slide_hard.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_hard = col1.text_frame
    tf_hard.word_wrap = True
    
    add_bullet(tf_hard, "Réduction de la surface d'attaque", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_hard, "Élimination des paquets, protocoles et services inutiles. Moins un système exécute de programmes, moins il présente de failles potentielles exploitables par un attaquant.", level=1, size=15)
    
    add_bullet(tf_hard, "Verrouillage des privilèges et accès", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=15)
    add_bullet(tf_hard, "Restriction stricte du SSH (pas de login root, clés uniquement) et configuration fine des permissions de fichiers (par exemple, sur la racine web ou PostgreSQL).", level=1, size=15)
    
    add_bullet(tf_hard, "Politique réseau 'Deny-by-default'", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=15)
    add_bullet(tf_hard, "Fermeture systématique de tous les ports de communication, sauf ceux strictement indispensables au fonctionnement de l'application (HTTP/HTTPS et base de données autorisée).", level=1, size=15)

    # Colonne Droite : Image de comparaison générée
    try:
        slide_hard.shapes.add_picture('hardening_comparison.png', Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    except Exception as e:
        card_hard = slide_hard.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
        card_hard.fill.solid()
        card_hard.fill.fore_color.rgb = CARD_COLOR
        card_hard.line.color.rgb = ACCENT_CYAN
        card_hard.line.width = Pt(1.5)
        tf_chard = card_hard.text_frame
        tf_chard.word_wrap = True
        tf_chard.margin_left = Inches(0.4)
        tf_chard.margin_top = Inches(0.4)
        add_bullet(tf_chard, "DURCISSEMENT COMPARAISON", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
        add_bullet(tf_chard, "[Image : Vulnerable vs Hardened Server]", level=0, color=TEXT_MUTED, size=16, before_space=20)

    add_speaker_notes(slide_hard,
        "Abordons maintenant un concept central de ce projet : le durcissement système, ou 'hardening'. Ce durcissement ne s'improvise pas ; "
        "nous le réalisons en nous basant rigoureusement sur le référentiel international des CIS Benchmarks (Center for Internet Security), "
        "qui fournit les meilleures pratiques de configuration sécurisée reconnues par l'industrie.\n\n"
        "Pour bien comprendre, regardons le visuel à droite. Par défaut, lorsqu'un système d'exploitation comme Ubuntu est installé, "
        "il est configuré pour être fonctionnel et accueillant. Cependant, cela signifie que de nombreux ports sont ouverts, "
        "des services obsolètes tournent en arrière-plan et les droits d'accès sont trop permissifs, ce qui en fait une cible vulnérable (à gauche).\n\n"
        "Le durcissement (à droite), basé sur ces guides CIS, est le processus consistant à verrouiller le système pour réduire sa surface d'attaque. "
        "Nous appliquons le principe de 'Deny-by-default' sur le pare-feu, nous restreignons les permissions de fichiers au strict minimum, "
        "nous supprimons tout paquet superflu, et nous mettons en place une surveillance rigoureuse avec auditd. Notre serveur passe alors "
        "d'un état vulnérable à un état de forteresse protégée."
    )

    # ----------------------------------------------------
    # SLIDE 6 [NEW] : Qu'est-ce que l'Infrastructure as Code (IaC) ?
    # ----------------------------------------------------
    slide_iac = add_standard_slide("L'Infrastructure as Code (IaC)")
    
    col1 = slide_iac.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_iac = col1.text_frame
    tf_iac.word_wrap = True
    
    add_bullet(tf_iac, "La gestion d'infrastructure par le code", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_iac, "Pratique qui consiste à définir, provisionner et configurer des serveurs, des réseaux et des politiques de sécurité via des fichiers descriptifs (YAML, Terraform), plutôt que par des actions manuelles.", level=1, size=15)
    
    add_bullet(tf_iac, "Reproductibilité et Standardisation", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf_iac, "Appliquer exactement la même configuration de sécurité à l'identique sur un, dix ou cent serveurs en lançant un seul script. Élimine le risque d'oubli ou d'erreur humaine.", level=1, size=15)
    
    add_bullet(tf_iac, "Auditabilité et Historisation", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf_iac, "La configuration étant écrite sous forme de code, elle sert de documentation vivante. Elle peut être versionnée sur Git, permettant de suivre chaque modification de sécurité dans le temps.", level=1, size=15)

    # Colonne Droite : Image générée
    try:
        slide_iac.shapes.add_picture('hardening_iac_concept.png', Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    except Exception as e:
        card_iac = slide_iac.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
        card_iac.fill.solid()
        card_iac.fill.fore_color.rgb = CARD_COLOR
        card_iac.line.color.rgb = ACCENT_CYAN
        card_iac.line.width = Pt(1.5)
        tf_ciac = card_iac.text_frame
        tf_ciac.word_wrap = True
        tf_ciac.margin_left = Inches(0.4)
        tf_ciac.margin_top = Inches(0.4)
        add_bullet(tf_ciac, "SÉCURITÉ DÉCLARATIVE", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
        add_bullet(tf_ciac, "[Image : Hardening & IaC concept]", level=0, color=TEXT_MUTED, size=16, before_space=20)

    add_speaker_notes(slide_iac,
        "Le deuxième concept fondamental est l'Infrastructure en tant que Code, ou IaC.\n\n"
        "Traduire un guide de durcissement papier de 1000 pages en actions manuelles est une tâche impossible à maintenir. "
        "C'est là que l'IaC intervient. Au lieu de configurer chaque serveur manuellement, nous écrivons nos intentions de sécurité "
        "dans des fichiers descriptifs lisibles par les humains et les machines.\n\n"
        "L'IaC nous apporte trois avantages clés. Tout d'abord, la reproductibilité : un nouveau serveur peut être durci en moins de "
        "trois minutes. Ensuite, l'auditabilité : le code décrit précisément l'état de sécurité du serveur et est versionné sur Git, "
        "ce qui permet de tracer l'historique de chaque changement. Enfin, la standardisation : chaque machine du parc reçoit rigoureusement "
        "les mêmes règles de sécurité, sans aucun oubli."
    )

    # ----------------------------------------------------
    # SLIDE 6 : Qu'est-ce qu'Ansible ?
    # ----------------------------------------------------
    slide5 = add_standard_slide("Qu'est-ce qu'Ansible ?")
    
    col1 = slide5.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf5 = col1.text_frame
    tf5.word_wrap = True
    
    add_bullet(tf5, "Architecture sans agent (Agentless)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf5, "Aucun démon ou logiciel tiers à installer sur les serveurs cibles. Tout passe par un canal SSH standardisé et sécurisé.", level=1)
    
    add_bullet(tf5, "Approche Déclarative et Idempotente", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf5, "On décrit l'état final souhaité (ex: 'tel fichier doit appartenir à root avec les droits 0600'). Si l'état est déjà correct, Ansible ne fait rien, garantissant la stabilité.", level=1)
    
    add_bullet(tf5, "Simplicité d'écriture (YAML)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=20)
    add_bullet(tf5, "Syntaxe claire et lisible sans compétences en programmation complexe, facilitant l'audit par les équipes de sécurité.", level=1)

    card5 = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card5.fill.solid()
    card5.fill.fore_color.rgb = CARD_COLOR
    card5.line.color.rgb = ACCENT_CYAN
    card5.line.width = Pt(1.5)
    
    tf_c5 = card5.text_frame
    tf_c5.word_wrap = True
    tf_c5.margin_left = Inches(0.4)
    tf_c5.margin_top = Inches(0.4)
    
    add_bullet(tf_c5, "PHILOSOPHIE D'ANSIBLE", level=0, color=TEXT_MAIN, size=20, bold=True, before_space=0)
    add_bullet(tf_c5, "« Simplifier l'automatisation pour que la sécurité devienne partie intégrante du cycle de vie des serveurs, sans ajouter de complexité logicielle ou de failles potentielles. »", level=0, color=TEXT_MUTED, size=16, before_space=15)
    
    badge5 = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(4.5), Inches(4.2), Inches(1.2))
    badge5.fill.solid()
    badge5.fill.fore_color.rgb = BG_COLOR
    badge5.line.color.rgb = ACCENT_GREEN
    badge5.line.width = Pt(1)
    
    tf_b5 = badge5.text_frame
    tf_b5.word_wrap = True
    tf_b5.margin_left = Inches(0.2)
    tf_b5.margin_top = Inches(0.15)
    add_bullet(tf_b5, "✓ ZÉRO AGENT SUR LES CIBLES", level=0, color=ACCENT_GREEN, size=14, bold=True, before_space=0)
    add_bullet(tf_b5, "✓ COMMUNIQUÉ UNIQUEMENT VIA SSH", level=0, color=ACCENT_GREEN, size=14, bold=True, before_space=5)
    add_bullet(tf_b5, "✓ IDEMPOTENCE TOTALE GARANTIE", level=0, color=ACCENT_GREEN, size=14, bold=True, before_space=5)

    add_speaker_notes(slide5,
        "Entrons maintenant plus en détail dans l'outil principal de notre projet : Ansible.\n\n"
        "Ansible est un outil d'automatisation informatique. Contrairement à d'autres outils comme Puppet ou Chef, "
        "il a la particularité majeure d'être SANS AGENT. Cela veut dire que nous n'avons pas besoin d'installer un logiciel "
        "de gestion sur chaque serveur cible. Moins de logiciels installés signifie une surface d'attaque réduite.\n\n"
        "Un autre aspect clé est l'idempotence : exécuter le playbook une fois ou dix fois donnera exactement le même résultat "
        "sans altérer le système. Enfin, l'utilisation de YAML rend les scripts (appelés playbooks) compréhensibles directement "
        "par des auditeurs sécurité, facilitant la conformité."
    )

    # ----------------------------------------------------
    # SLIDE 6 : Pourquoi Ansible pour le Durcissement ?
    # ----------------------------------------------------
    slide6 = add_standard_slide("Pourquoi Ansible pour le Durcissement ?")
    
    # Défi (Gauche)
    card_defi = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.5), Inches(4.8))
    card_defi.fill.solid()
    card_defi.fill.fore_color.rgb = CARD_COLOR
    card_defi.line.color.rgb = ACCENT_RED
    card_defi.line.width = Pt(1.5)
    
    tf_defi = card_defi.text_frame
    tf_defi.word_wrap = True
    tf_defi.margin_left = Inches(0.4)
    tf_defi.margin_top = Inches(0.4)
    
    add_bullet(tf_defi, "LES DÉFIS DU DURCISSEMENT MANUEL", level=0, color=ACCENT_RED, size=20, bold=True, before_space=0)
    add_bullet(tf_defi, "• Volume massif de contrôles (le guide CIS compte des centaines de pages).", level=0, color=TEXT_MUTED, size=16, before_space=20)
    add_bullet(tf_defi, "• Risque élevé d'erreur humaine (un port oublié, un droit de fichier mal configuré).", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_defi, "• Difficulté d'audit : impossible de vérifier instantanément si la configuration a dérivé au fil du temps.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_defi, "• Chronophage : configurer chaque serveur un par un prend des heures.", level=0, color=TEXT_MUTED, size=16, before_space=15)

    # Solution (Droite)
    card_sol = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.0), Inches(1.8), Inches(5.5), Inches(4.8))
    card_sol.fill.solid()
    card_sol.fill.fore_color.rgb = CARD_COLOR
    card_sol.line.color.rgb = ACCENT_GREEN
    card_sol.line.width = Pt(1.5)
    
    tf_sol = card_sol.text_frame
    tf_sol.word_wrap = True
    tf_sol.margin_left = Inches(0.4)
    tf_sol.margin_top = Inches(0.4)
    
    add_bullet(tf_sol, "LA RÉPONSE AUTOMATISÉE D'ANSIBLE", level=0, color=ACCENT_GREEN, size=20, bold=True, before_space=0)
    add_bullet(tf_sol, "• Standardisation absolue : les mêmes règles CIS appliquées à l'identique partout.", level=0, color=TEXT_MUTED, size=16, before_space=20)
    add_bullet(tf_sol, "• Code as Documentation : le playbook Ansible décrit exactement l'état de sécurité du serveur.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_sol, "• Mode Dry-Run (`--check`) : tester et auditer la conformité sans appliquer de modification.", level=0, color=TEXT_MUTED, size=16, before_space=15)
    add_bullet(tf_sol, "• Déploiement ultra-rapide : sécurisation complète d'un serveur OS, DB ou Web en quelques minutes.", level=0, color=TEXT_MUTED, size=16, before_space=15)

    add_speaker_notes(slide6,
        "Le durcissement de sécurité (hardening) selon des référentiels exigeants comme le CIS Benchmark présente des défis majeurs.\n\n"
        "Manuellement, c'est un travail colossal : lire des centaines de pages de recommandations, modifier des dizaines de fichiers "
        "de configuration à la main sur chaque serveur. Les risques d'erreurs humaines sont énormes, et la dérive de configuration "
        "est inévitable.\n\n"
        "Avec Ansible, nous résolvons ces problèmes. La sécurité devient du code (Infrastructure as Code). Nous pouvons versionner nos configurations, "
        "les tester dans des environnements de staging, et surtout, utiliser le mode '--check' d'Ansible pour réaliser des audits réguliers "
        "de conformité en comparant instantanément l'état réel des serveurs avec l'état de référence décrit dans nos playbooks."
    )

    # ----------------------------------------------------
    # SLIDE 6bis [NEW] : Flux de Propagation d'une Modification (SSH Port)
    # ----------------------------------------------------
    slide_flow = add_standard_slide("Flux de Déploiement : Exemple de Durcissement")

    # 1. Conteneur Supérieur : Environnement de Configuration & Versioning
    container_top = slide_flow.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(11.733), Inches(1.6))
    container_top.fill.solid()
    container_top.fill.fore_color.rgb = CARD_COLOR
    container_top.line.color.rgb = TEXT_MUTED
    container_top.line.width = Pt(1)
    
    # Label du conteneur top
    lbl_top = slide_flow.shapes.add_textbox(Inches(0.9), Inches(1.65), Inches(11.5), Inches(0.4))
    lbl_top.text_frame.text = "ENVIRONNEMENT DE CONFIGURATION & VERSIONING"
    lbl_top.text_frame.paragraphs[0].font.size = Pt(11)
    lbl_top.text_frame.paragraphs[0].font.bold = True
    lbl_top.text_frame.paragraphs[0].font.color.rgb = TEXT_MUTED
    lbl_top.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT

    # Cartes dans le conteneur top
    add_diagram_box(slide_flow, Inches(1.2), Inches(2.1), Inches(4.2), Inches(0.9), ACCENT_CYAN, BG_COLOR, 
                    "1. Poste Administrateur (Dev)", "Modification locale de la configuration (ex: Port SSH 22 ➔ 4445 dans group_vars/all.yml)")
    
    add_diagram_box(slide_flow, Inches(7.933), Inches(2.1), Inches(4.2), Inches(0.9), ACCENT_CYAN, BG_COLOR, 
                    "2. Dépôt GitHub (Code)", "git push (Configuration as Code - IaC)\nHistorisation et centralisation sécurisée")

    # Ligne horizontale reliant Dev et GitHub
    add_diagram_line(slide_flow, Inches(5.4), Inches(2.53), Inches(2.533), Inches(0.04), ACCENT_CYAN)

    # 2. Lignes de liaison vers le milieu (GitHub vers Orchestrateur)
    add_diagram_line(slide_flow, Inches(10.033), Inches(3.0), Inches(0.04), Inches(0.5), ACCENT_CYAN)
    add_diagram_line(slide_flow, Inches(6.666), Inches(3.5), Inches(3.4), Inches(0.04), ACCENT_CYAN)
    add_diagram_line(slide_flow, Inches(6.666), Inches(3.5), Inches(0.04), Inches(0.3), ACCENT_CYAN)

    # Petit badge pour le pull de config
    lbl_pull = slide_flow.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.6), Inches(3.25), Inches(1.8), Inches(0.35))
    lbl_pull.fill.solid()
    lbl_pull.fill.fore_color.rgb = BG_COLOR
    lbl_pull.line.color.rgb = ACCENT_CYAN
    lbl_pull.line.width = Pt(1)
    lbl_pull.text_frame.text = "Webhook / Git Pull"
    lbl_pull.text_frame.paragraphs[0].font.size = Pt(9.5)
    lbl_pull.text_frame.paragraphs[0].font.bold = True
    lbl_pull.text_frame.paragraphs[0].font.color.rgb = ACCENT_CYAN
    lbl_pull.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 3. Conteneur du Milieu : Orchestration
    container_mid = slide_flow.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.8), Inches(11.733), Inches(1.4))
    container_mid.fill.solid()
    container_mid.fill.fore_color.rgb = CARD_COLOR
    container_mid.line.color.rgb = TEXT_MUTED
    container_mid.line.width = Pt(1)

    lbl_mid = slide_flow.shapes.add_textbox(Inches(0.9), Inches(3.85), Inches(11.5), Inches(0.4))
    lbl_mid.text_frame.text = "NŒUD D'ADMINISTRATION & ORCHESTRATION"
    lbl_mid.text_frame.paragraphs[0].font.size = Pt(11)
    lbl_mid.text_frame.paragraphs[0].font.bold = True
    lbl_mid.text_frame.paragraphs[0].font.color.rgb = TEXT_MUTED
    lbl_mid.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT

    # Carte Orchestrateur (centrée)
    add_diagram_box(slide_flow, Inches(3.666), Inches(4.2), Inches(6.0), Inches(0.8), ACCENT_GREEN, BG_COLOR, 
                    "3. Orchestrateur (Next.js Dashboard + Moteur Ansible)", 
                    "Réception des modifications, génération d'inventory.ini et lancement d'ansible-playbook")

    # 4. Lignes de liaison vers le bas (Orchestrateur vers les Cibles)
    add_diagram_line(slide_flow, Inches(6.666), Inches(5.0), Inches(0.04), Inches(0.3), ACCENT_GREEN)
    add_diagram_line(slide_flow, Inches(3.2), Inches(5.3), Inches(6.933), Inches(0.04), ACCENT_GREEN)
    add_diagram_line(slide_flow, Inches(3.2), Inches(5.3), Inches(0.04), Inches(0.3), ACCENT_GREEN)
    add_diagram_line(slide_flow, Inches(10.133), Inches(5.3), Inches(0.04), Inches(0.3), ACCENT_GREEN)

    # Badges de protocole SSH
    lbl_ssh1 = slide_flow.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.8), Inches(5.1), Inches(1.2), Inches(0.35))
    lbl_ssh1.fill.solid()
    lbl_ssh1.fill.fore_color.rgb = BG_COLOR
    lbl_ssh1.line.color.rgb = ACCENT_GREEN
    lbl_ssh1.line.width = Pt(1)
    lbl_ssh1.text_frame.text = "SSH (Port 22)"
    lbl_ssh1.text_frame.paragraphs[0].font.size = Pt(9.5)
    lbl_ssh1.text_frame.paragraphs[0].font.bold = True
    lbl_ssh1.text_frame.paragraphs[0].font.color.rgb = ACCENT_GREEN
    lbl_ssh1.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    lbl_ssh2 = slide_flow.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.3), Inches(5.1), Inches(1.2), Inches(0.35))
    lbl_ssh2.fill.solid()
    lbl_ssh2.fill.fore_color.rgb = BG_COLOR
    lbl_ssh2.line.color.rgb = ACCENT_GREEN
    lbl_ssh2.line.width = Pt(1)
    lbl_ssh2.text_frame.text = "SSH (Port 22)"
    lbl_ssh2.text_frame.paragraphs[0].font.size = Pt(9.5)
    lbl_ssh2.text_frame.paragraphs[0].font.bold = True
    lbl_ssh2.text_frame.paragraphs[0].font.color.rgb = ACCENT_GREEN
    lbl_ssh2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # 5. Conteneur Inférieur : Nœuds Gérés
    container_bot = slide_flow.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(11.733), Inches(1.5))
    container_bot.fill.solid()
    container_bot.fill.fore_color.rgb = CARD_COLOR
    container_bot.line.color.rgb = TEXT_MUTED
    container_bot.line.width = Pt(1)

    lbl_bot = slide_flow.shapes.add_textbox(Inches(0.9), Inches(5.65), Inches(11.5), Inches(0.4))
    lbl_bot.text_frame.text = "NŒUDS GÉRÉS (MANAGED NODES) - SANS AGENT (AGENTLESS)"
    lbl_bot.text_frame.paragraphs[0].font.size = Pt(11)
    lbl_bot.text_frame.paragraphs[0].font.bold = True
    lbl_bot.text_frame.paragraphs[0].font.color.rgb = TEXT_MUTED
    lbl_bot.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT

    # Cartes des serveurs cibles
    add_diagram_box(slide_flow, Inches(1.2), Inches(6.0), Inches(4.2), Inches(0.9), ACCENT_CYAN, BG_COLOR, 
                    "Serveur Web (Apache)", 
                    "Durcissement réseau local (UFW) et configuration SSH modifiée pour écouter sur le port 4445.")

    add_diagram_box(slide_flow, Inches(7.933), Inches(6.0), Inches(4.2), Inches(0.9), ACCENT_CYAN, BG_COLOR, 
                    "Serveur Base de Données (PostgreSQL)", 
                    "Durcissement de db_network (UFW) et configuration SSH modifiée pour écouter sur le port 4445.")

    add_speaker_notes(slide_flow,
        "Pour bien visualiser le fonctionnement concret de notre solution de durcissement, prenons l'exemple du changement "
        "du port SSH par défaut de 22 à 4445 sur l'ensemble de notre parc de serveurs.\n\n"
        "Voici les étapes de ce processus d'automatisation :\n"
        "1. L'administrateur système modifie localement la configuration déclarative (la variable du port SSH dans group_vars).\n"
        "2. Il pousse le code sur le dépôt centralisé GitHub pour versionner le changement de sécurité.\n"
        "3. La VM d'administration (Orchestrateur) récupère cette modification, génère l'inventaire dynamiquement, et lance Ansible.\n"
        "4. Le moteur Ansible se connecte par SSH sur le port 22 actuel des machines cibles, modifie sshd_config, "
        "adapte les règles de filtrage réseau UFW, et redémarre SSH. Désormais, les serveurs Web et DB n'écoutent plus sur le port 22 "
        "mais sur le port 4445 sécurisé, réduisant considérablement la surface d'attaque contre les scans automatisés."
    )

    # ----------------------------------------------------
    # SLIDE 7 : Concepts Clés et Architecture Ansible
    # ----------------------------------------------------
    slide7 = add_standard_slide("Concepts Clés et Architecture Ansible")
    
    card_width = Inches(2.7)
    card_height = Inches(4.5)
    spacing = Inches(0.2)
    start_left = Inches(0.8)
    top_pos = Inches(2.0)
    
    concepts = [
        {
            "title": "Inventaire\n(Inventory)",
            "desc": "Fichier `inventory.ini` définissant les cibles et groupes de serveurs.",
            "details": "Exemple :\n[db_servers]\nserveur-db-01\n\n[web_servers]\nserveur-web-01",
            "accent": ACCENT_CYAN
        },
        {
            "title": "Playbooks\n(site.yml)",
            "desc": "Fichier maître associant un groupe d'hôtes aux rôles à exécuter.",
            "details": "Structure YAML simple appelant les rôles système, réseau et applicatifs.",
            "accent": ACCENT_CYAN
        },
        {
            "title": "Rôles\n(Roles)",
            "desc": "Structure modulaire contenant les tâches de sécurité par thématique.",
            "details": "Sous-dossiers standardisés :\n/tasks, /handlers,\n/templates, /vars.",
            "accent": ACCENT_GREEN
        },
        {
            "title": "Modules\n(Modules)",
            "desc": "Briques logicielles prêtes à l'emploi fournies par Ansible.",
            "details": "Exemples :\n- ufw (pare-feu)\n- file (droits)\n- copy (fichiers)\n- lineinfile (config)",
            "accent": ACCENT_CYAN
        }
    ]
    
    for i, c in enumerate(concepts):
        left_pos = start_left + i * (card_width + spacing)
        box = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, card_width, card_height)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_COLOR
        box.line.color.rgb = c["accent"]
        box.line.width = Pt(1.5)
        
        tf_c = box.text_frame
        tf_c.word_wrap = True
        tf_c.margin_left = Inches(0.25)
        tf_c.margin_right = Inches(0.25)
        tf_c.margin_top = Inches(0.3)
        
        add_bullet(tf_c, c["title"], level=0, color=c["accent"], size=18, bold=True, before_space=0)
        add_bullet(tf_c, c["desc"], level=0, color=TEXT_MAIN, size=13, before_space=15)
        add_bullet(tf_c, c["details"], level=0, color=TEXT_MUTED, size=11, before_space=15)

    add_speaker_notes(slide7,
        "Pour comprendre comment est structuré notre projet, regardons les quatre concepts fondamentaux d'Ansible.\n\n"
        "1. L'inventaire (inventory.ini) : C'est l'annuaire des machines cibles. Nous y classons nos serveurs par groupes, "
        "par exemple les serveurs de base de données PostgreSQL d'un côté et les serveurs web Apache de l'autre.\n"
        "2. Le Playbook (site.yml) : C'est le chef d'orchestre. Il associe les groupes de l'inventaire aux rôles correspondants.\n"
        "3. Les Rôles : C'est la structure modulaire qui permet de réutiliser le code. Nous avons créé des rôles distincts pour PostgreSQL et Apache, "
        "contenant leurs propres tâches, variables et gestionnaires de redémarrage.\n"
        "4. Les Modules : Ce sont les actions unitaires. Ansible fournit des centaines de modules (comme 'ufw' pour le pare-feu ou 'file' pour "
        "gérer les droits des répertoires) qui masquent la complexité des commandes système sous-jacentes."
    )

    # ----------------------------------------------------
    # SLIDE 8 [DETAILED] : db_system - Socle OS Hôte (PostgreSQL)
    # ----------------------------------------------------
    slide_hard_sys = add_standard_slide("Durcissement du Socle OS (db_system)")
    
    col1 = slide_hard_sys.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_hsys = col1.text_frame
    tf_hsys.word_wrap = True
    
    add_bullet(tf_hsys, "Nettoyage et Protection Mémoire (CIS §1 & §2)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_hsys, "• CIS §1.1 (Partitionnement) : Options de montage restrictives (nodev, nosuid, noexec) sur `/tmp`, `/dev/shm`, `/var/tmp` pour empêcher l'exécution de programmes non autorisés.", level=0, color=TEXT_MAIN, size=15, before_space=12)
    add_bullet(tf_hsys, "• CIS §1.3 (Détection d'intrusion) : Déploiement et planification d'AIDE (Advanced Intrusion Detection Environment) pour monitorer l'intégrité des fichiers sensibles.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hsys, "• CIS §1.4 & §1.5 (GRUB & Kernel) : Protection du bootloader GRUB par mot de passe et activation de l'ASLR (Address Space Layout Randomization) via le paramètre sysctl `kernel.randomize_va_space=2`.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hsys, "• CIS §2.1 (Minimisation) : Suppression systématique des protocoles et démons obsolètes (xinetd, telnet, rsh, nis, tftp) pour minimiser la surface d'attaque.", level=0, color=TEXT_MAIN, size=15, before_space=10)

    # Colonne Droite (Carte Code Ansible pour ASLR/Minimisation)
    card_hsys = slide_hard_sys.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_hsys.fill.solid()
    card_hsys.fill.fore_color.rgb = CARD_COLOR
    card_hsys.line.color.rgb = ACCENT_CYAN
    card_hsys.line.width = Pt(1.5)
    
    tf_chsys = card_hsys.text_frame
    tf_chsys.word_wrap = True
    tf_chsys.margin_left = Inches(0.4)
    tf_chsys.margin_top = Inches(0.4)
    
    add_bullet(tf_chsys, "EXTRAIT : SÉCURISATION DU NOYAU", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=0)
    add_bullet(tf_chsys, "Tâche Ansible implémentant le durcissement du noyau dans `db_system/tasks/1.5.1.yml` :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    code_hsys = slide_hard_sys.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(3.2), Inches(4.2), Inches(2.8))
    code_hsys.fill.solid()
    code_hsys.fill.fore_color.rgb = BG_COLOR
    code_hsys.line.color.rgb = ACCENT_CYAN
    code_hsys.line.width = Pt(1)
    
    tf_code_hsys = code_hsys.text_frame
    tf_code_hsys.word_wrap = True
    tf_code_hsys.margin_left = Inches(0.25)
    tf_code_hsys.margin_top = Inches(0.2)
    
    add_bullet(tf_code_hsys, "- name: \"1.5.1 | Activer ASLR\"", level=0, color=TEXT_MUTED, size=12, before_space=0)
    add_bullet(tf_code_hsys, "  sysctl:", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hsys, "    name: kernel.randomize_va_space", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hsys, "    value: '2'", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hsys, "    state: present", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hsys, "    reload: yes", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)

    add_speaker_notes(slide_hard_sys,
        "Commençons par le durcissement du socle OS de notre serveur PostgreSQL, géré par le rôle 'db_system'. "
        "Ici, notre objectif est d'appliquer les chapitres 1 et 2 du CIS Benchmark d'Ubuntu 24.04 LTS.\n\n"
        "La sécurité commence par le cloisonnement logique. Nous restreignons les options de montage des partitions temporaires "
        "comme /tmp en y interdisant l'exécution de programmes (noexec) ou l'usage de bits suid (nosuid).\n\n"
        "Nous installons également l'outil AIDE pour auditer quotidiennement l'intégrité des fichiers système et détecter "
        "toute modification suspecte. Enfin, nous nettoyons le serveur en supprimant les services réseaux inutiles "
        "comme telnet ou xinetd et nous configurons le noyau, par exemple en forçant l'ASLR (Address Space Layout Randomization) "
        "à la valeur 2 comme montré dans l'extrait de code, pour empêcher l'exploitation de failles de mémoire de type buffer overflow."
    )

    # ----------------------------------------------------
    # SLIDE 9 [DETAILED] : db_network - Configuration Réseau & Firewall
    # ----------------------------------------------------
    slide_hard_net = add_standard_slide("Durcissement Réseau & Firewall (db_network)")
    
    col1 = slide_hard_net.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_hnet = col1.text_frame
    tf_hnet.word_wrap = True
    
    add_bullet(tf_hnet, "Cloisonnement et Filtrage (CIS §3 & §4)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_hnet, "• CIS §3.3 (Sysctl réseau) : Désactivation de l'acceptation des redirections ICMP, du routage par la source (`accept_source_route=0`) et blocage des paquets forgés pour prévenir le spoofing IP.", level=0, color=TEXT_MAIN, size=15, before_space=12)
    add_bullet(tf_hnet, "• Anti-Spoofing (Chemin Inverse) : Activation du filtrage de chemin inverse (`rp_filter=1`) pour forcer le noyau à vérifier l'IP source de chaque paquet entrant.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hnet, "• CIS §3.3.7 (Protocoles exotiques) : Désactivation dans le noyau des protocoles non sécurisés ou inutilisés (DCCP, SCTP, RDS, TIPC) pour éliminer les failles réseau potentielles.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hnet, "• CIS §4.2 (Pare-feu UFW) : Politique restrictive globale. Seul le port 22 (SSH d'administration restreint) et le port 5432 (PostgreSQL) sont ouverts.", level=0, color=TEXT_MAIN, size=15, before_space=10)

    # Colonne Droite (Carte UFW Code)
    card_hnet = slide_hard_net.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_hnet.fill.solid()
    card_hnet.fill.fore_color.rgb = CARD_COLOR
    card_hnet.line.color.rgb = ACCENT_CYAN
    card_hnet.line.width = Pt(1.5)
    
    tf_chnet = card_hnet.text_frame
    tf_chnet.word_wrap = True
    tf_chnet.margin_left = Inches(0.4)
    tf_chnet.margin_top = Inches(0.4)
    
    add_bullet(tf_chnet, "EXTRAIT : CONFIGURATION UFW", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=0)
    add_bullet(tf_chnet, "Règle de filtrage issue du fichier `db_network/tasks/4.2.yml` pour PostgreSQL :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    code_hnet = slide_hard_net.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(3.2), Inches(4.2), Inches(2.8))
    code_hnet.fill.solid()
    code_hnet.fill.fore_color.rgb = BG_COLOR
    code_hnet.line.color.rgb = ACCENT_CYAN
    code_hnet.line.width = Pt(1)
    
    tf_code_hnet = code_hnet.text_frame
    tf_code_hnet.word_wrap = True
    tf_code_hnet.margin_left = Inches(0.25)
    tf_code_hnet.margin_top = Inches(0.2)
    
    add_bullet(tf_code_hnet, "- name: \"4.2.6 | Autoriser Postgres\"", level=0, color=TEXT_MUTED, size=12, before_space=0)
    add_bullet(tf_code_hnet, "  ufw:", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hnet, "    rule: allow", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hnet, "    port: '5432'", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hnet, "    proto: tcp", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hnet, "    src: \"{{ db_allowed_source }}\"", level=0, color=TEXT_MAIN, size=12, bold=True, before_space=3)

    add_speaker_notes(slide_hard_net,
        "Le rôle 'db_network' prend en charge la sécurisation réseau en se basant sur les chapitres 3 et 4 du guide CIS.\n\n"
        "Dans un premier temps, nous durcissons les paramètres du noyau Linux (via sysctl) pour ignorer les diffusions broadcast "
        "ou refuser les redirections ICMP qui pourraient être utilisées pour des attaques de type Man-In-The-Middle. Nous activons également "
        "l'anti-spoofing via le rp_filter.\n\n"
        "Dans un second temps, nous bloquons les protocoles réseau marginaux qui intègrent parfois des failles comme DCCP ou SCTP. "
        "Enfin, nous configurons le pare-feu UFW de manière drastique : la politique par défaut bloque tout, et nous créons une règle "
        "très spécifique, affichée dans le code à droite, qui autorise uniquement les connexions sur le port 5432 de PostgreSQL "
        "si et seulement si elles proviennent de l'IP autorisée de notre serveur Web applicatif."
    )

    # ----------------------------------------------------
    # SLIDE 10 [DETAILED] : db_access_control - Authentification et SSH
    # ----------------------------------------------------
    slide_hard_acc = add_standard_slide("Contrôle d'Accès & SSH (db_access_control)")
    
    col1 = slide_hard_acc.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_hacc = col1.text_frame
    tf_hacc.word_wrap = True
    
    add_bullet(tf_hacc, "SSH renforcé, PAM et Gestion des Comptes (CIS §5)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_hacc, "• CIS §5.1 (Sécurisation SSH) : Interdiction du login distant pour l'utilisateur root (`PermitRootLogin no`) et désactivation totale de l'authentification par mot de passe en clair au profit des clés privées.", level=0, color=TEXT_MAIN, size=15, before_space=12)
    add_bullet(tf_hacc, "• Algorithmes forts SSH : Restriction aux algorithmes de clés et de chiffrement les plus robustes de l'état de l'art (exclusivité des ciphers forts et élimination des clés faibles).", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hacc, "• CIS §5.3 (Sécurité PAM) : Mise en œuvre de `pam_faillock` (ou `pam_tally2`) pour verrouiller automatiquement un compte système après 3 tentatives de connexion infructueuses.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hacc, "• CIS §5.4 (Gestion des Utilisateurs) : Configuration de l'expiration automatique des mots de passe et fixation d'un `umask 027` par défaut pour isoler les fichiers créés par les utilisateurs.", level=0, color=TEXT_MAIN, size=15, before_space=10)

    # Colonne Droite (Carte SSH Code)
    card_hacc = slide_hard_acc.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_hacc.fill.solid()
    card_hacc.fill.fore_color.rgb = CARD_COLOR
    card_hacc.line.color.rgb = ACCENT_CYAN
    card_hacc.line.width = Pt(1.5)
    
    tf_chacc = card_hacc.text_frame
    tf_chacc.word_wrap = True
    tf_chacc.margin_left = Inches(0.4)
    tf_chacc.margin_top = Inches(0.4)
    
    add_bullet(tf_chacc, "EXTRAIT : DURCISSEMENT SSHD", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=0)
    add_bullet(tf_chacc, "Tâches de sécurisation SSH appliquées dans `db_access_control/tasks/5.1.yml` :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    code_hacc = slide_hard_acc.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(3.2), Inches(4.2), Inches(2.8))
    code_hacc.fill.solid()
    code_hacc.fill.fore_color.rgb = BG_COLOR
    code_hacc.line.color.rgb = ACCENT_CYAN
    code_hacc.line.width = Pt(1)
    
    tf_code_hacc = code_hacc.text_frame
    tf_code_hacc.word_wrap = True
    tf_code_hacc.margin_left = Inches(0.25)
    tf_code_hacc.margin_top = Inches(0.2)
    
    add_bullet(tf_code_hacc, "- name: \"5.1 | Configurer SSHD\"", level=0, color=TEXT_MUTED, size=12, before_space=0)
    add_bullet(tf_code_hacc, "  lineinfile:", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hacc, "    path: /etc/ssh/sshd_config", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hacc, "    regexp: \"^{{ item.key }}\"", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hacc, "    line: \"{{ item.key }} {{ item.value }}\"", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hacc, "  loop:", level=0, color=TEXT_MAIN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hacc, "    - { key: 'PermitRootLogin', value: 'no' }", level=0, color=TEXT_MUTED, size=11, before_space=2)
    add_bullet(tf_code_hacc, "    - { key: 'PasswordAuthentication', value: 'no' }", level=0, color=TEXT_MUTED, size=11, before_space=2)

    add_speaker_notes(slide_hard_acc,
        "Le rôle 'db_access_control' gère l'authentification et le contrôle d'accès en s'alignant sur le chapitre 5 du guide CIS.\n\n"
        "La principale porte d'entrée à distance d'un serveur Linux est le service SSH. Nous le durcissons de manière absolue. "
        "Nous bloquons la possibilité de s'y connecter directement sous l'utilisateur root et nous désactivons totalement l'usage des mots de passe. "
        "Seule la connexion par paires de clés SSH cryptographiques est acceptée.\n\n"
        "Nous renforçons également la sécurité locale avec les modules PAM : nous forçons des mots de passe complexes et mettons en place "
        "un verrouillage automatique des comptes en cas de tentative infructueuse répétée. Enfin, nous fixons la valeur d'umask "
        "à 027 par défaut pour garantir que chaque nouveau fichier créé sur le serveur n'est pas lisible par les autres utilisateurs."
    )

    # ----------------------------------------------------
    # SLIDE 11 [DETAILED] : db_logging_audit - Traçabilité & Audit
    # ----------------------------------------------------
    slide_hard_log = add_standard_slide("Traçabilité et Audit Système (db_logging_audit)")
    
    col1 = slide_hard_log.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_hlog = col1.text_frame
    tf_hlog.word_wrap = True
    
    add_bullet(tf_hlog, "Journalisation et Règles d'Audit (CIS §6)", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    add_bullet(tf_hlog, "• CIS §6.1 (Logging - Rsyslog) : Centralisation sécurisée des logs vers un serveur externe pour empêcher la suppression des preuves en cas d'intrusion. Droits restrictifs `0640` sur les fichiers de journaux locaux.", level=0, color=TEXT_MAIN, size=15, before_space=12)
    add_bullet(tf_hlog, "• CIS §6.2 (Audit - Auditd) : Mise en œuvre du démon auditd avec un jeu de règles complet pour intercepter au niveau du noyau les actions sensibles.", level=0, color=TEXT_MAIN, size=15, before_space=10)
    add_bullet(tf_hlog, "• Événements audités clés :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=10)
    add_bullet(tf_hlog, "- Modifications d'heure/date système et de configuration réseau.", level=0, color=TEXT_MUTED, size=14, before_space=5)
    add_bullet(tf_hlog, "- Accès non autorisés (échoués) aux fichiers système ou à la base de données.", level=0, color=TEXT_MUTED, size=14, before_space=4)
    add_bullet(tf_hlog, "- Modifications d'utilisateurs et de groupes (fichiers shadow/passwd).", level=0, color=TEXT_MUTED, size=14, before_space=4)
    add_bullet(tf_hlog, "- Exécution de commandes avec escalade de privilèges (sudo).", level=0, color=TEXT_MUTED, size=14, before_space=4)

    # Colonne Droite (Carte Auditd Code)
    card_hlog = slide_hard_log.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_hlog.fill.solid()
    card_hlog.fill.fore_color.rgb = CARD_COLOR
    card_hlog.line.color.rgb = ACCENT_CYAN
    card_hlog.line.width = Pt(1.5)
    
    tf_chlog = card_hlog.text_frame
    tf_chlog.word_wrap = True
    tf_chlog.margin_left = Inches(0.4)
    tf_chlog.margin_top = Inches(0.4)
    
    add_bullet(tf_chlog, "EXTRAIT : RÈGLES AUDITD", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=0)
    add_bullet(tf_chlog, "Exemple de règles d'audit injectées dans `/etc/audit/rules.d/audit.rules` via le rôle :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    code_hlog = slide_hard_log.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.9), Inches(3.2), Inches(4.2), Inches(2.8))
    code_hlog.fill.solid()
    code_hlog.fill.fore_color.rgb = BG_COLOR
    code_hlog.line.color.rgb = ACCENT_CYAN
    code_hlog.line.width = Pt(1)
    
    tf_code_hlog = code_hlog.text_frame
    tf_code_hlog.word_wrap = True
    tf_code_hlog.margin_left = Inches(0.25)
    tf_code_hlog.margin_top = Inches(0.2)
    
    add_bullet(tf_code_hlog, "# Surveiller modifs fichiers comptes", level=0, color=TEXT_MUTED, size=12, before_space=0)
    add_bullet(tf_code_hlog, "-w /etc/group -p wa -k identity", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hlog, "-w /etc/passwd -p wa -k identity", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hlog, "-w /etc/shadow -p wa -k identity", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)
    add_bullet(tf_code_hlog, "# Surveiller modifs config reseau", level=0, color=TEXT_MUTED, size=12, before_space=10)
    add_bullet(tf_code_hlog, "-w /etc/issue -p wa -k system-locale", level=0, color=ACCENT_CYAN, size=12, bold=True, before_space=3)

    add_speaker_notes(slide_hard_log,
        "Le dernier rôle du socle OS est 'db_logging_audit', fondé sur le chapitre 6 du CIS Benchmark.\n\n"
        "La traçabilité est la clé de voûte de la sécurité. Si un incident survient, il est primordial de disposer de logs fiables "
        "et inviolables. Pour cela, nous configurons rsyslog pour transmettre nos logs vers un serveur externe, et nous verrouillons les droits "
        "d'accès locaux à ces fichiers en 0640 pour empêcher un attaquant local d'effacer ses traces.\n\n"
        "Enfin, nous activons le démon auditd avec un ensemble de règles spécifiques, illustrées à droite. Ces règles ordonnent au noyau "
        "de logger chaque accès aux fichiers d'identification sensibles (/etc/passwd, /etc/shadow), chaque modification "
        "de la date système ou des configurations réseau, ainsi que l'usage de commandes avec élévation de privilèges via sudo."
    )

    # ----------------------------------------------------
    # SLIDE 12 : Zoom PostgreSQL et Backups
    # ----------------------------------------------------
    slide9 = add_standard_slide("Focus Sécurité DB & Sauvegardes")
    
    col1 = slide9.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_db2 = col1.text_frame
    tf_db2.word_wrap = True
    
    add_bullet(tf_db2, "Durcissement du Moteur PostgreSQL", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    
    add_bullet(tf_db2, "🔒 Authentification forte dans `pg_hba.conf` :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_db2, "Obligation d'utiliser scram-sha-256 pour le chiffrement des mots de passe. Connexions réseaux en clair interdites. Accès super-utilisateur à distance bloqué.", level=1, size=14)
    
    add_bullet(tf_db2, "🔑 Transport chiffré (TLS obligatoire) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_db2, "Génération automatisée de certificats TLS et configuration du moteur pour refuser les versions TLS antérieures à la version 1.2.", level=1, size=14)
    
    add_bullet(tf_db2, "⚠️ Protection brute-force (fail2ban) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_db2, "Surveillance des fichiers de logs PostgreSQL. En cas de 5 tentatives de connexion infructueuses, l'IP source est bannie pour 1 heure au niveau du pare-feu.", level=1, size=14)

    card_back = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_back.fill.solid()
    card_back.fill.fore_color.rgb = CARD_COLOR
    card_back.line.color.rgb = ACCENT_GREEN
    card_back.line.width = Pt(1.5)
    
    tf_back = card_back.text_frame
    tf_back.word_wrap = True
    tf_back.margin_left = Inches(0.4)
    tf_back.margin_top = Inches(0.4)
    
    add_bullet(tf_back, "STRATÉGIE DE BACKUP CHIFFRÉ", level=0, color=ACCENT_GREEN, size=18, bold=True, before_space=0)
    add_bullet(tf_back, "La sécurité des données au repos est assurée par un processus automatisé de sauvegarde cryptée :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    add_bullet(tf_back, "💾 Sauvegarde quotidienne :", level=0, color=TEXT_MAIN, size=15, bold=True, before_space=15)
    add_bullet(tf_back, "Tâche cron à 02h00 exécutant un export pg_dumpall chiffré à la volée en AES-256 avec GPG. La clé symétrique est stockée de manière sécurisée.", level=0, color=TEXT_MUTED, size=13, before_space=5)
    
    add_bullet(tf_back, "🔄 Test de restauration hebdomadaire :", level=0, color=TEXT_MAIN, size=15, bold=True, before_space=15)
    add_bullet(tf_back, "Chaque dimanche à 03h00, un script déchiffre et tente de restaurer la base de données sur une instance isolée pour valider l'intégrité de la sauvegarde.", level=0, color=TEXT_MUTED, size=13, before_space=5)

    add_speaker_notes(slide9,
        "Au-delà du système d'exploitation, le cœur du durcissement d'une base de données réside dans la configuration de son propre moteur "
        "et la protection des données.\n\n"
        "- Premièrement, nous configurons le fichier pg_hba.conf d'authentification pour forcer l'usage du protocole moderne et sûr 'scram-sha-256'. "
        "Le super-utilisateur 'postgres' ne peut absolument pas se connecter à distance, empêchant ainsi un attaquant de forcer l'accès privilégié principal.\n"
        "- Deuxièmement, le chiffrement en transit TLS 1.2+ est activé et rendu obligatoire pour tout accès réseau. De plus, fail2ban surveille les "
        "logs d'erreurs et bannit automatiquement toute IP après 5 échecs de connexion.\n"
        "- Troisièmement, nous avons automatisé une stratégie de sauvegarde robuste. Le script Ansible déploie un outil de sauvegarde sous forme de script "
        "exécuté via cron qui réalise un dump SQL complet, le chiffre instantanément en AES-256 via GPG, et l'enregistre de façon étanche. "
        "Un test de restauration automatisé est également programmé pour éviter la mauvaise surprise d'une sauvegarde corrompue."
    )
    # ----------------------------------------------------
    # SLIDE 15 [DETAILED] : Sécurisation du Pare-feu OPNsense (WHITE BACKGROUND)
    # ----------------------------------------------------
    slide_opn = prs.slides.add_slide(blank_layout)
    
    # White background shape
    bg_opn = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg_opn.fill.solid()
    bg_opn.fill.fore_color.rgb = RGBColor(255, 255, 255)
    bg_opn.line.fill.background()
    
    # Title
    txBox = slide_opn.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.8))
    p = txBox.text_frame.paragraphs[0]
    p.text = "Sécurisation & Durcissement du Pare-feu OPNsense"
    p.font.name = 'Trebuchet MS'
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(108, 99, 255) # Indigo #6C63FF
    
    # Underline in Cyan
    line_title = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.733), Inches(0.04))
    line_title.fill.solid()
    line_title.fill.fore_color.rgb = RGBColor(0, 186, 224) # Cyan #00BAE0
    line_title.line.fill.background()
    
    # Theme colors
    COLOR_CYAN = RGBColor(0, 186, 224)
    COLOR_INDIGO = RGBColor(108, 99, 255)
    COLOR_MUTED = RGBColor(71, 85, 105)
    COLOR_WHITE = RGBColor(255, 255, 255)
    
    # Lines
    # Horizontal left to right
    hl = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.6), Inches(3.68), Inches(2.2), Inches(0.04))
    hl.fill.solid()
    hl.fill.fore_color.rgb = COLOR_CYAN
    hl.line.fill.background()
    
    # Horizontal right to left
    hr = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.533), Inches(3.68), Inches(2.2), Inches(0.04))
    hr.fill.solid()
    hr.fill.fore_color.rgb = COLOR_CYAN
    hr.line.fill.background()
    
    # Vertical left
    vl = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.58), Inches(2.2), Inches(0.04), Inches(2.8))
    vl.fill.solid()
    vl.fill.fore_color.rgb = COLOR_INDIGO
    vl.line.fill.background()
    
    # Vertical right
    vr = slide_opn.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.713), Inches(2.2), Inches(0.04), Inches(2.8))
    vr.fill.solid()
    vr.fill.fore_color.rgb = COLOR_INDIGO
    vr.line.fill.background()
    
    # Central Hub
    hub_opn = slide_opn.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(2.9), Inches(3.733), Inches(1.6))
    hub_opn.fill.solid()
    hub_opn.fill.fore_color.rgb = COLOR_INDIGO
    hub_opn.line.color.rgb = COLOR_CYAN
    hub_opn.line.width = Pt(2.5)
    tf_hub_opn = hub_opn.text_frame
    tf_hub_opn.word_wrap = True
    tf_hub_opn.margin_top = Inches(0.35)
    add_bullet(tf_hub_opn, "SÉCURISATION DU RÉSEAU", level=0, color=COLOR_WHITE, size=14, bold=True, before_space=0)
    add_bullet(tf_hub_opn, "PARE-FEU OPNSENSE", level=0, color=COLOR_CYAN, size=18, bold=True, before_space=5)
    tf_hub_opn.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf_hub_opn.paragraphs[1].alignment = PP_ALIGN.CENTER

    # Cards Helper
    def add_card_opn(left, top, border_color, title, desc_text):
        card = slide_opn.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(3.2), Inches(1.2))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_WHITE
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.15)
        tf.margin_right = Inches(0.15)
        tf.margin_top = Inches(0.15)
        add_bullet(tf, title, level=0, color=border_color, size=14, bold=True, before_space=0)
        add_bullet(tf, desc_text, level=0, color=COLOR_MUTED, size=10.5, before_space=5)
        return card

    # Cards
    add_card_opn(Inches(1.0), Inches(1.6), COLOR_CYAN, "DMZ (Zone Démilitarisée)", "Isolation logique stricte entre la zone publique (Web) et privée (Base de données).")
    add_card_opn(Inches(1.0), Inches(4.4), COLOR_INDIGO, "NAT & Port Forwarding", "Redirection contrôlée des flux externes (HTTPS sur 443) vers le serveur web interne.")
    add_card_opn(Inches(9.0), Inches(1.6), COLOR_INDIGO, "Politique de filtrage", "Approche étanche : tous les flux non explicitement autorisés sont bloqués par défaut.")
    add_card_opn(Inches(9.0), Inches(4.4), COLOR_CYAN, "Accès d'Administration", "Administration du pare-feu et des serveurs restreinte et chiffrée via un tunnel VPN dédié.")

    add_speaker_notes(slide_opn,
        "Passons à la sécurisation périphérique gérée par le pare-feu centralisé OPNsense.\n\n"
        "Pour protéger notre infrastructure, OPNsense agit comme première ligne de défense. "
        "Nous avons mis en place une zone démilitarisée (DMZ) pour isoler le serveur Web du serveur de base de données. "
        "Le trafic entrant est filtré avec une approche stricte : tout est bloqué par défaut. "
        "Nous utilisons la translation d'adresses NAT pour rediriger uniquement le trafic HTTPS public vers Apache, "
        "temps que l'accès d'administration se fait obligatoirement via un VPN chiffré. Ce cloisonnement réseau est indispensable "
        "pour contenir une éventuelle intrusion."
    )

    # ----------------------------------------------------
    # SLIDE 16 [DETAILED] : Sécurisation du Serveur Web Apache (WHITE BACKGROUND)
    # ----------------------------------------------------
    slide_web = prs.slides.add_slide(blank_layout)
    
    # White background shape
    bg_web = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg_web.fill.solid()
    bg_web.fill.fore_color.rgb = RGBColor(255, 255, 255)
    bg_web.line.fill.background()
    
    # Title
    txBox2 = slide_web.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.8))
    p2 = txBox2.text_frame.paragraphs[0]
    p2.text = "Durcissement du Serveur Web Apache"
    p2.font.name = 'Trebuchet MS'
    p2.font.size = Pt(32)
    p2.font.bold = True
    p2.font.color.rgb = RGBColor(108, 99, 255) # Indigo #6C63FF
    
    # Underline in Cyan
    line_title2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.733), Inches(0.04))
    line_title2.fill.solid()
    line_title2.fill.fore_color.rgb = RGBColor(0, 186, 224) # Cyan #00BAE0
    line_title2.line.fill.background()
    
    # Lines
    # Horizontal left to right
    hl2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.4), Inches(3.68), Inches(2.4), Inches(0.04))
    hl2.fill.solid()
    hl2.fill.fore_color.rgb = COLOR_CYAN
    hl2.line.fill.background()
    
    # Horizontal right to left
    hr2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.533), Inches(3.68), Inches(2.4), Inches(0.04))
    hr2.fill.solid()
    hr2.fill.fore_color.rgb = COLOR_CYAN
    hr2.line.fill.background()
    
    # Vertical left
    vl2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.38), Inches(2.0), Inches(0.04), Inches(3.2))
    vl2.fill.solid()
    vl2.fill.fore_color.rgb = COLOR_INDIGO
    vl2.line.fill.background()
    
    # Vertical right
    vr2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.913), Inches(2.0), Inches(0.04), Inches(3.2))
    vr2.fill.solid()
    vr2.fill.fore_color.rgb = COLOR_INDIGO
    vr2.line.fill.background()
    
    # Bottom Vertical Line
    vb2 = slide_web.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.64), Inches(4.5), Inches(0.04), Inches(0.7))
    vb2.fill.solid()
    vb2.fill.fore_color.rgb = COLOR_INDIGO
    vb2.line.fill.background()
    
    # Central Hub
    hub_web = slide_web.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.8), Inches(2.9), Inches(3.733), Inches(1.6))
    hub_web.fill.solid()
    hub_web.fill.fore_color.rgb = COLOR_INDIGO
    hub_web.line.color.rgb = COLOR_CYAN
    hub_web.line.width = Pt(2.5)
    tf_hub_web = hub_web.text_frame
    tf_hub_web.word_wrap = True
    tf_hub_web.margin_top = Inches(0.35)
    add_bullet(tf_hub_web, "DURCISSEMENT", level=0, color=COLOR_WHITE, size=16, bold=True, before_space=0)
    add_bullet(tf_hub_web, "SERVEUR WEB APACHE", level=0, color=COLOR_CYAN, size=18, bold=True, before_space=5)
    tf_hub_web.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf_hub_web.paragraphs[1].alignment = PP_ALIGN.CENTER

    # Cards Helper (web)
    def add_card_web(left, top, border_color, title, desc_text):
        card = slide_web.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(3.2), Inches(1.2))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_WHITE
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.15)
        tf.margin_right = Inches(0.15)
        tf.margin_top = Inches(0.15)
        add_bullet(tf, title, level=0, color=border_color, size=14, bold=True, before_space=0)
        add_bullet(tf, desc_text, level=0, color=COLOR_MUTED, size=10.5, before_space=5)
        return card

    # Left Column Cards
    add_card_web(Inches(0.8), Inches(1.4), COLOR_CYAN, "OS Hôte (system_os)", "CIS §1 & §2. Minimisation de l'OS, suppression des paquets et services non requis.")
    add_card_web(Inches(0.8), Inches(4.6), COLOR_INDIGO, "Accès & SSH (access_control)", "CIS §5. Clés SSH de confiance imposées, root login restreint et umask 027 par défaut.")

    # Right Column Cards
    add_card_web(Inches(9.333), Inches(1.4), COLOR_INDIGO, "Flux Réseau (network)", "CIS §3 & §4. Sécurisation sysctl contre le spoofing et pare-feu local UFW.")
    add_card_web(Inches(9.333), Inches(4.6), COLOR_CYAN, "Journaux & Audit (logging_audit)", "CIS §6. Centralisation de rsyslog et règles auditd noyau actives.")

    # Bottom Center Card
    add_card_web(Inches(4.8), Inches(5.2), COLOR_INDIGO, "Daemon Apache (app_apache)", "Headers masqués (ServerTokens Prod), modules inutiles désactivés et racine web read-only.")

    add_speaker_notes(slide_web,
        "Passons maintenant au durcissement de notre serveur Web Apache, géré de manière similaire.\n\n"
        "Comme illustré sur ce schéma en étoile, nous avons appliqué les mêmes principes rigoureux que sur la base de données. "
        "Le serveur Web est sécurisé au niveau de son OS (minimisation), de son réseau local (UFW), de sa traçabilité (auditd) et "
        "de son accès SSH. De plus, nous durcissons le démon Apache lui-même (via le rôle 'app_apache') pour masquer les en-têtes HTTP, "
        "bloquer le listing de répertoires, et forcer le protocole TLS 1.2+."
    )
    # SLIDE 12 : Orchestration et Dashboard de Suivi
    # ----------------------------------------------------
    slide12 = add_standard_slide("Orchestration et Dashboard de Suivi")
    
    col1 = slide12.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.0))
    tf_dash = col1.text_frame
    tf_dash.word_wrap = True
    
    add_bullet(tf_dash, "Interface d'Orchestration Visuelle", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    
    add_bullet(tf_dash, "💻 Stack Next.js / React :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_dash, "Développement d'un dashboard full-stack (Next.js, TailwindCSS, TypeScript) pour surveiller l'état général des machines de l'infrastructure.", level=1, size=14)
    
    add_bullet(tf_dash, "🌐 Modélisation interactive des nœuds (xyflow/react) :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_dash, "Rendu visuel clair sous forme de graphe réseau représentant l'interconnexion entre le Pare-feu OPNsense, les serveurs Web Apache, et la base de données PostgreSQL.", level=1, size=14)
    
    add_bullet(tf_dash, "📊 Suivi de la conformité :", level=0, color=TEXT_MAIN, size=16, bold=True, before_space=15)
    add_bullet(tf_dash, "Visualisation rapide de l'état d'application des playbooks et du durcissement système.", level=1, size=14)

    card_dash = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.8), Inches(5.0), Inches(4.8))
    card_dash.fill.solid()
    card_dash.fill.fore_color.rgb = CARD_COLOR
    card_dash.line.color.rgb = ACCENT_CYAN
    card_dash.line.width = Pt(1.5)
    
    tf_cdash = card_dash.text_frame
    tf_cdash.word_wrap = True
    tf_cdash.margin_left = Inches(0.4)
    tf_cdash.margin_top = Inches(0.4)
    
    add_bullet(tf_cdash, "COMPOSANTS DE L'INFRASTRUCTURE", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=0)
    add_bullet(tf_cdash, "Le dashboard unifie la vue réseau représentée en base de données SQLite via Prisma :", level=0, color=TEXT_MUTED, size=14, before_space=15)
    
    diag = slide12.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.3), Inches(3.2), Inches(1.4), Inches(0.8))
    diag.fill.solid()
    diag.fill.fore_color.rgb = BG_COLOR
    diag.line.color.rgb = ACCENT_CYAN
    diag.line.width = Pt(1.5)
    diag.text_frame.text = "OPNsense\n(Firewall)"
    diag.text_frame.paragraphs[0].font.size = Pt(11)
    diag.text_frame.paragraphs[0].font.name = 'Calibri'
    diag.text_frame.paragraphs[0].font.bold = True
    
    diag_web = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.0), Inches(4.6), Inches(1.8), Inches(0.8))
    diag_web.fill.solid()
    diag_web.fill.fore_color.rgb = BG_COLOR
    diag_web.line.color.rgb = ACCENT_CYAN
    diag_web.line.width = Pt(1.5)
    diag_web.text_frame.text = "Serveur Web\n(Apache / CIS)"
    diag_web.text_frame.paragraphs[0].font.size = Pt(11)
    diag_web.text_frame.paragraphs[0].font.name = 'Calibri'
    diag_web.text_frame.paragraphs[0].font.bold = True

    diag_db = slide12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.2), Inches(4.6), Inches(1.8), Inches(0.8))
    diag_db.fill.solid()
    diag_db.fill.fore_color.rgb = BG_COLOR
    diag_db.line.color.rgb = ACCENT_CYAN
    diag_db.line.width = Pt(1.5)
    diag_db.text_frame.text = "Serveur DB\n(Postgres / CIS)"
    diag_db.text_frame.paragraphs[0].font.size = Pt(11)
    diag_db.text_frame.paragraphs[0].font.name = 'Calibri'
    diag_db.text_frame.paragraphs[0].font.bold = True

    l1 = slide12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.9), Inches(4.0), Inches(0.4), Inches(0.6))
    l1.fill.solid()
    l1.fill.fore_color.rgb = ACCENT_CYAN
    l1.line.fill.background()
    
    l2 = slide12.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.7), Inches(4.0), Inches(0.4), Inches(0.6))
    l2.fill.solid()
    l2.fill.fore_color.rgb = ACCENT_CYAN
    l2.line.fill.background()

    add_speaker_notes(slide12,
        "Le projet ne se limite pas à des scripts en ligne de commande. Pour offrir une visibilité claire aux équipes de production "
        "et de sécurité, nous avons développé une application Web d'orchestration et de suivi (orchestrator-dashboard).\n\n"
        "- Développée en Next.js (React) avec Prisma et SQLite, elle permet d'avoir un inventaire dynamique sous les yeux.\n"
        "- Grâce à la bibliothèque xyflow/react, l'infrastructure est représentée sous forme de graphe nodale interactif. "
        "On y voit le pare-feu centralisé (OPNsense) distribuant les connexions vers le serveur Web Apache et le serveur de base de données PostgreSQL.\n"
        "- Cela permet de superviser graphiquement le réseau et, à terme, de déclencher des playbooks Ansible de remédiation en cas "
        "d'alerte sécurité ou d'écart de conformité constaté sur l'une des machines."
    )

    # ----------------------------------------------------
    # SLIDE 13 : Conclusion et Bonnes Pratiques
    # ----------------------------------------------------
    slide13 = add_standard_slide("Conclusion et Bonnes Pratiques")
    
    col1 = slide13.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf_c13 = col1.text_frame
    tf_c13.word_wrap = True
    
    add_bullet(tf_c13, "Principes Directeurs d'une Automatisation de Sécurité Réussie", level=0, color=ACCENT_CYAN, size=22, bold=True, before_space=0)
    
    add_bullet(tf_c13, "🔑 Utilisation systématique d'Ansible Vault :", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=15)
    add_bullet(tf_c13, "Les données confidentielles (mots de passe de backup, clés cryptographiques, passphrases) ne doivent jamais être écrites en clair. L'outil `ansible-vault` permet de les chiffrer directement au sein du dépôt Git.", level=1, size=15)
    
    add_bullet(tf_c13, "🛡️ Principe du Moindre Privilège :", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=15)
    add_bullet(tf_c13, "Connexion avec un utilisateur restreint et usage contrôlé de `become: true` (sudo) uniquement pour les tâches nécessitant des droits d'administration.", level=1, size=15)
    
    add_bullet(tf_c13, "⚙️ Philosophie DevSecOps (Intégration Continue) :", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=15)
    add_bullet(tf_c13, "Les playbooks Ansible doivent être testés continuellement (avec des frameworks de test comme Molecule et des conteneurs éphémères) pour valider leur bon fonctionnement avant application en production.", level=1, size=15)
    
    add_bullet(tf_c13, "📈 Veille et Maintenance :", level=0, color=TEXT_MAIN, size=18, bold=True, before_space=15)
    add_bullet(tf_c13, "Mise à jour régulière des rôles en fonction des nouveaux benchmarks CIS pour contrer les menaces émergentes.", level=1, size=15)

    add_speaker_notes(slide13,
        "Pour conclure, voici les bonnes pratiques fondamentales que nous avons respectées et qu'il convient de maintenir "
        "pour toute automatisation de sécurité avec Ansible :\n\n"
        "1. Ansible Vault : C'est indispensable. Toutes les variables sensibles (notamment notre passphrase GPG pour les sauvegardes) "
        "sont chiffrées avec AES-256 via Ansible Vault afin d'être protégées même si le code source fuit ou est partagé.\n"
        "2. Le Moindre Privilège : Ne jamais exécuter de playbook directement en root. On se connecte via une clé SSH d'administration standard "
        "et on utilise l'escalade de privilèges 'become' uniquement sur les tâches qui le requièrent.\n"
        "3. L'approche DevSecOps : L'intégration de tests automatisés (comme avec Molecule) permet de vérifier en continu que le playbook "
        "ne casse pas le serveur lors d'une mise à jour logicielle.\n\n"
        "Ansible nous a permis de transformer un ensemble complexe de règles de sécurité papier en une suite de scripts fiables, "
        "réutilisables et auditables. C'est l'outil indispensable du DevOps moderne orienté Sécurité."
    )

    # Sauvegarde de la présentation
    output_filename = "Ansible_Security_Hardening_Presentation_v11.pptx"
    prs.save(output_filename)
    print(f"Presentation successfully created: {output_filename}")

if __name__ == "__main__":
    create_presentation()
