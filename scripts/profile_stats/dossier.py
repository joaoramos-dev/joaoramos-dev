"""The profile README as the detective board of the portfolio: one SVG tile per piece.

Static tiles are rebuilt by scripts/build_dossier.py when the copy changes. The lab report
carries live statistics and is rebuilt every hour by scripts/update_stats.py.
"""

import base64
import random
from pathlib import Path

from profile_stats.models import ProfileStats
from profile_stats.svg_kit import (
    CREAM, GOLD, INK, MOTION, MUTED, ROOM, STAMP, THREAD, Svg, cork, frame, grain_filter,
    lamp_overlay, paper, pin, thread,
)

EXHIBIT_PHOTO = Path(__file__).resolve().parent / "art" / "exhibit.jpg"
LANGUAGES = ("en", "pt-BR")

COPY = {
    "en": {
        "hero_title": "João Pedro da Cunha Ramos, software engineer at Alterdata. "
                      "Case file pinned to a cork board.",
        "file_no": "FILE NO. 0001",
        "fields": (("Occupation", "Software Engineer, Alterdata"),
                   ("Works on", "Web apps, data migration, AI tools"),
                   ("Origin", "Teresópolis, Brazil")),
        "stamp": "OPEN CASE",
        "evidence_no": "EVIDENCE #1",
        "evidence_text": "less time per database conversion at Alterdata",
        "witnesses": "Witnesses say",
        "witness_words": ("collaborative", "teaches & documents", "sees the customer", "curious"),
        "motive": "MOTIVE",
        "motive_rows": (("2022", "first database"), ("2023", "data migration"),
                        ("2025", "software engineer")),
        "links": (("portfolio", "Portfolio", "joaoramos-dev.vercel.app", "globe"),
                  ("linkedin", "LinkedIn", "in/joaoramos-dev", "in"),
                  ("email", "Email", "j.cunharamos@gmail.com", "mail")),
        "labels": {"case": "The case", "evidence": "Evidence", "exhibit": "Exhibit A",
                   "sheets": "Tech sheets", "report": "Lab report", "next": "Next step"},
        "timeline_title": "Timeline: childhood fixing PCs, nursing, electronics in the pandemic, "
                          "support at Alterdata in 2022, data migration in 2023, "
                          "software engineer since 2025.",
        "timeline": (("Childhood", "Tomb Raider, Quake and fixing PCs with my father"),
                     ("Nursing", "Wanted to help people"),
                     ("Pandemic", "Electronics and video editing"),
                     ("2022", "Support at Alterdata, first database"),
                     ("2023", "Data migration specialist"),
                     ("2025", "Software engineer")),
        "clippings": (
            ("conversions", "~94%", ("less time per database conversion.",
                                     "A hub runs conversions on several machines in parallel."),
             "Alterdata, since 2025"),
            ("payroll", "~93%", ("of payroll items linked by AI on its own.",), "Alterdata, since 2025"),
            ("esocial", "1M+", ("eSocial files in about 5 minutes.",
                                "The Delphi collector took hours, sometimes days. "
                                "I rebuilt it in Python."), "Alterdata, 2023"),
        ),
        "exhibit_title": "Exhibit A: Portfolio 3D. My desk in 3D with a working terminal and a "
                         "detective board. React Three Fiber, Three.js, Blender.",
        "exhibit_tag": "EXHIBIT A",
        "exhibit_name": "Portfolio 3D",
        "exhibit_text": "My desk in 3D. The old computer runs a working terminal, and the cork "
                        "board tells my story one paper at a time.",
        "exhibit_button": "Visit the room",
        "sheet_kicker": "TECH SHEET",
        "sheets": (
            ("backend", "Backend & APIs", (
                ("LANGUAGES", "C# · Python · TypeScript · Java · Delphi · SQL"),
                ("FRAMEWORKS", "ASP.NET Core · FastAPI · Django · NestJS · Spring Boot"),
                ("APIS AND ACCESS", "REST · OpenAPI · OAuth 2.0 · OIDC · JWT · Keycloak"),
                ("MESSAGING", "RabbitMQ · Kafka · AWS SQS")), None),
            ("frontend", "Frontend & 3D", (
                ("WEB", "React · Next.js · Vue.js · TypeScript · Vite · Tailwind"),
                ("3D", "Three.js · React Three Fiber · WebGL"),
                ("ASSETS", "Blender + Python · GLB · KTX2")), "THIS ROOM IS THE EVIDENCE"),
            ("data", "Data & ML", (
                ("DATABASES", "PostgreSQL · SQL Server · Oracle · MySQL · Firebird · MongoDB · Redis"),
                ("LEGACY I'VE CONVERTED", "Btrieve · Paradox · dBase · SQL Anywhere · Access"),
                ("ENGINEERING", "ETL · Spark · Databricks · OpenSearch")), None),
            ("ai", "AI & Agents", (
                ("MODELS", "Claude · OpenAI · Gemini · Bedrock · Vertex AI · Ollama"),
                ("AGENTS", "MCP · A2A · LangChain · LangGraph · n8n"),
                ("RETRIEVAL", "RAG · embeddings · reranking · pgvector · Qdrant")), None),
        ),
        "report_kicker": "LAB REPORT",
        "report_title": "Lab report from GitHub, refreshed by GitHub Actions",
        "report_labels": ("Age", "Repositories", "Commits", "Lines added", "Stars"),
        "report_note": "Counted from git history in every repository I own. "
                       "Refreshed hourly by GitHub Actions.",
        "thousands": ",",
    },
    "pt-BR": {
        "hero_title": "João Pedro da Cunha Ramos, engenheiro de software na Alterdata. "
                      "Ficha do caso presa num quadro de cortiça.",
        "file_no": "ARQUIVO Nº 0001",
        "fields": (("Ocupação", "Engenheiro de Software, Alterdata"),
                   ("Trabalha com", "Apps web, migração de dados, IA"),
                   ("Origem", "Teresópolis, Brasil")),
        "stamp": "CASO ABERTO",
        "evidence_no": "EVIDÊNCIA #1",
        "evidence_text": "menos tempo por conversão de banco de dados na Alterdata",
        "witnesses": "Testemunhos",
        "witness_words": ("colaborativo", "ensina e documenta", "enxerga o cliente", "curioso"),
        "motive": "MOTIVO",
        "motive_rows": (("2022", "primeiro banco"), ("2023", "migrando dados"),
                        ("2025", "eng. de software")),
        "links": (("portfolio", "Portfólio", "joaoramos-dev.vercel.app", "globe"),
                  ("linkedin", "LinkedIn", "in/joaoramos-dev", "in"),
                  ("email", "E-mail", "j.cunharamos@gmail.com", "mail")),
        "labels": {"case": "O caso", "evidence": "Evidências", "exhibit": "Prova A",
                   "sheets": "Fichas técnicas", "report": "Laudo", "next": "Próximo passo"},
        "timeline_title": "Linha do tempo: infância consertando PCs, enfermagem, eletrônica na "
                          "pandemia, suporte na Alterdata em 2022, migração de dados em 2023, "
                          "engenheiro de software desde 2025.",
        "timeline": (("Infância", "Tomb Raider, Quake e consertando PCs com meu pai"),
                     ("Enfermagem", "Queria ajudar pessoas"),
                     ("Pandemia", "Eletrônica e edição de vídeo"),
                     ("2022", "Suporte na Alterdata, primeiro banco de dados"),
                     ("2023", "Especialista em migração de dados"),
                     ("2025", "Engenheiro de software")),
        "clippings": (
            ("conversions", "~94%", ("menos tempo por conversão de banco de dados.",
                                     "Um hub roda conversões em várias máquinas em paralelo."),
             "Alterdata, desde 2025"),
            ("payroll", "~93%", ("dos itens da folha de pagamento vinculados pela IA sozinha.",),
             "Alterdata, desde 2025"),
            ("esocial", "1M+", ("arquivos do eSocial em cerca de 5 minutos.",
                                "O coletor em Delphi levava horas, às vezes dias. "
                                "Eu o refiz em Python."), "Alterdata, 2023"),
        ),
        "exhibit_title": "Prova A: Portfólio 3D. Minha mesa em 3D com um terminal que funciona e "
                         "um quadro de detetive. React Three Fiber, Three.js, Blender.",
        "exhibit_tag": "PROVA A",
        "exhibit_name": "Portfólio 3D",
        "exhibit_text": "Minha mesa em 3D. O computador antigo roda um terminal de verdade, e o "
                        "quadro de cortiça conta minha história, um papel de cada vez.",
        "exhibit_button": "Visitar a sala",
        "sheet_kicker": "FICHA TÉCNICA",
        "sheets": (
            ("backend", "Backend e APIs", (
                ("LINGUAGENS", "C# · Python · TypeScript · Java · Delphi · SQL"),
                ("FRAMEWORKS", "ASP.NET Core · FastAPI · Django · NestJS · Spring Boot"),
                ("APIS E ACESSO", "REST · OpenAPI · OAuth 2.0 · OIDC · JWT · Keycloak"),
                ("MENSAGERIA", "RabbitMQ · Kafka · AWS SQS")), None),
            ("frontend", "Frontend e 3D", (
                ("WEB", "React · Next.js · Vue.js · TypeScript · Vite · Tailwind"),
                ("3D", "Three.js · React Three Fiber · WebGL"),
                ("ASSETS", "Blender + Python · GLB · KTX2")), "ESTA SALA É A PROVA"),
            ("data", "Dados e ML", (
                ("BANCOS DE DADOS", "PostgreSQL · SQL Server · Oracle · MySQL · Firebird · MongoDB · Redis"),
                ("LEGADOS QUE CONVERTI", "Btrieve · Paradox · dBase · SQL Anywhere · Access"),
                ("ENGENHARIA", "ETL · Spark · Databricks · OpenSearch")), None),
            ("ai", "IA e agentes", (
                ("MODELOS", "Claude · OpenAI · Gemini · Bedrock · Vertex AI · Ollama"),
                ("AGENTES", "MCP · A2A · LangChain · LangGraph · n8n"),
                ("RECUPERAÇÃO", "RAG · embeddings · reranking · pgvector · Qdrant")), None),
        ),
        "report_kicker": "LAUDO",
        "report_title": "Laudo do GitHub, atualizado pelo GitHub Actions",
        "report_labels": ("Idade", "Repositórios", "Commits", "Linhas adicionadas", "Estrelas"),
        "report_note": "Contado a partir do histórico git de todos os meus repositórios. "
                       "Atualizado de hora em hora pelo GitHub Actions.",
        "thousands": ".",
    },
}

ICONS = {
    "globe": '<circle cx="10" cy="10" r="9"/><path d="M1 10h18M10 1c3 3 3 15 0 18M10 1c-3 3-3 15 0 18"/>',
    "in": '<rect x="1" y="1" width="18" height="18" rx="3"/>'
          '<path d="M6 9v6M6 5.5v.5M10 15v-6M10 11.5c0-1.5 1-2.5 2.5-2.5S15 10 15 11.5V15"/>',
    "mail": '<rect x="1" y="3" width="18" height="14" rx="2"/><path d="M1.5 4.5 10 11l8.5-6.5"/>',
}


def hero(lang: str) -> str:
    c = COPY[lang]
    svg = Svg(828, 400, c["hero_title"], lang)
    grain_filter(svg, "pgrain", 0.6, 0.35, 7)
    cork(svg)
    svg.css.append(MOTION)

    # Case file: the folder carries the name.
    close = paper(svg, 44, 62, 400, 250, "#c4ab78", rot=-1.5, folder=True)
    svg.text(68, 100, c["file_no"], font="mono", size=12, fill=MUTED, spacing=2)
    svg.text(68, 146, "João Pedro", font="serif", size=38)
    svg.text(68, 188, "da Cunha Ramos", font="serif", size=38)
    svg.add(f'<line x1="68" y1="208" x2="420" y2="208" stroke="{INK}" stroke-opacity=".45" stroke-width=".8"/>')
    for i, (label, value) in enumerate(c["fields"]):
        svg.text(68, 232 + i * 24, label, font="mono", size=11, fill=MUTED)
        svg.text(160, 232 + i * 24, value, font="sansm" if i == 0 else "sans", size=14)
    stamp_w = len(c["stamp"]) * 12.2 + 22
    svg.add('<g class="stamp" style="transform-origin:372px 128px;transform-box:view-box">'
            f'<g transform="rotate(-12 372 128)"><rect x="{372 - stamp_w / 2}" y="108" width="{stamp_w}" '
            f'height="40" rx="4" fill="none" stroke="{STAMP}" stroke-width="2.5" opacity=".85"/>')
    svg.text(372, 135, c["stamp"], font="mono", size=17, fill=STAMP, anchor="middle", spacing=2,
             extra='opacity=".85"')
    svg.add("</g></g>", close)

    # Polaroid of where it started: Dedo de Deus, Teresópolis.
    close = paper(svg, 478, 44, 150, 182, "#ddd6c7", rot=3)
    svg.defs.append('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e8e8a"/>'
                    '<stop offset=".65" stop-color="#d0cfca"/><stop offset="1" stop-color="#e2e1dc"/></linearGradient>'
                    '<clipPath id="photo"><rect x="490" y="56" width="126" height="122"/></clipPath>')
    svg.add('<g clip-path="url(#photo)"><rect x="490" y="56" width="126" height="122" fill="url(#sky)"/>'
            '<path d="M490 178 L490 150 L512 140 L530 146 L548 120 L556 92 L560 80 L566 84 L568 112 L578 128 '
            'L596 136 L616 132 L616 178 Z" fill="#3c3b38"/>'
            '<path d="M490 178 L490 162 L520 156 L550 160 L585 152 L616 158 L616 178 Z" fill="#1d1d1b"/>'
            '<rect x="490" y="146" width="126" height="16" fill="#e4e4e0" opacity=".35"/></g>')
    svg.text(553, 204, "Dedo de Deus, Teresópolis", font="sans", size=10.5, fill="#3c3127", anchor="middle")
    svg.add(close)

    close = paper(svg, 650, 70, 146, 176, "#cfc7b4", rot=-2.5)
    svg.text(664, 96, c["evidence_no"], font="mono", size=10, fill=MUTED, spacing=1.5)
    svg.text(664, 146, "~94%", font="serif", size=44)
    svg.wrap(664, 172, c["evidence_text"], 19, line=15, font="sans", size=11.5, fill="#3c3127")
    svg.add(close)

    close = paper(svg, 486, 258, 146, 116, "#cdb85e", rot=-3)
    svg.text(498, 280, c["witnesses"], font="mono", size=10, fill=MUTED)
    for i, word in enumerate(c["witness_words"]):
        svg.text(498, 302 + i * 17, word, font="sans", size=12)
    svg.add(close)

    close = paper(svg, 650, 278, 150, 92, "#b9ad93", rot=1.5)
    svg.text(662, 298, c["motive"], font="mono", size=10, fill=MUTED, spacing=1.5)
    for i, (year, what) in enumerate(c["motive_rows"]):
        svg.text(662, 320 + i * 17, year, font="mono", size=11, fill=STAMP)
        svg.text(698, 320 + i * 17, what, font="sans", size=11.5)
    svg.add(close)

    # The string runs between pins and stays clear of the text.
    thread(svg, [(408, 62), (553, 50), (778, 78)])
    thread(svg, [(778, 78), (782, 284)])
    thread(svg, [(560, 264), (782, 284)])
    for x, y in [(80, 70), (408, 62), (553, 50), (778, 78), (560, 264), (782, 284)]:
        pin(svg, x, y)
    lamp_overlay(svg)
    frame(svg)
    return svg.render()


def link_card(lang: str, label: str, detail: str, icon: str) -> str:
    svg = Svg(273, 64, f"{label}: {detail}", lang)
    grain_filter(svg, "pgrain", 0.7, 0.3, 11)
    svg.add('<rect width="273" height="64" rx="6" fill="#d9cfbd" filter="url(#pgrain)"/>',
            f'<rect width="8" height="64" rx="3" fill="{THREAD}"/>',
            f'<g transform="translate(24 22)" fill="none" stroke="{STAMP}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>',
            f'<g transform="translate(240 22)" fill="none" stroke="{INK}" stroke-width="1.6" '
            'stroke-linecap="round"><path d="M3 17 L17 3 M7 3 H17 V13"/></g>')
    svg.text(58, 28, label, font="sansm", size=16)
    svg.text(58, 47, detail, font="mono", size=11, fill=MUTED)
    return svg.render()


def label_tape(lang: str, words: str) -> str:
    """Embossed label tape, the kind stuck on case boxes; used as section headings."""
    width = 40 + len(words) * 15
    svg = Svg(width, 40, words, lang)
    svg.defs.append('<filter id="emboss"><feDropShadow dx="0" dy="1" stdDeviation=".4" '
                    'flood-color="#000" flood-opacity=".8"/></filter>')
    svg.add(f'<path d="M4 6 L{width - 4} 4 L{width - 2} 34 L2 36 Z" fill="#1c1a18"/>',
            f'<path d="M4 6 L{width - 4} 4 L{width - 3} 9 L3 11 Z" fill="#fff" opacity=".06"/>')
    svg.text(width / 2, 27, words.upper(), font="mono", size=17, fill="#efe9de", anchor="middle",
             spacing=4.5, extra='filter="url(#emboss)"')
    return svg.render()


def timeline(lang: str) -> str:
    c = COPY[lang]
    svg = Svg(828, 170, c["timeline_title"], lang)
    grain_filter(svg, "pgrain", 0.6, 0.32, 5)
    svg.add('<rect x="6" y="10" width="816" height="150" fill="#cbbf9f" filter="url(#pgrain)" '
            'transform="rotate(.4 414 85)"/>')
    y = 62
    svg.add(f'<line x1="40" y1="{y}" x2="700" y2="{y}" stroke="{INK}" stroke-width="1.2"/>')
    steps = c["timeline"]
    for i, (when, what) in enumerate(steps):
        x = 40 + i * 132
        last = i == len(steps) - 1
        svg.add(f'<circle cx="{x}" cy="{y}" r="{7 if last else 5}" fill="{STAMP if last else INK}"/>')
        svg.text(x, 42, when, font="mono", size=12, fill=STAMP if last else MUTED)
        svg.wrap(x, 92, what, 17, line=17, font="sans", size=13)
    return svg.render()


def clipping(lang: str, name: str, metric: str, lines: tuple[str, ...], source: str, rot: float,
             color: str) -> str:
    svg = Svg(273, 250, f"{metric} {lines[0]}", lang)
    grain_filter(svg, "pgrain", 0.65, 0.35, 9)
    rng = random.Random(name)  # same torn edge on every build
    edge = " ".join(f"L{x} {232 + rng.uniform(-4, 4):.1f}" for x in range(262, 8, -12))
    svg.add(f'<g transform="rotate({rot} 136 125)">'
            f'<path d="M10 14 L262 14 L262 232 {edge} L10 232 Z" fill="{color}" filter="url(#pgrain)"/>',
            f'<line x1="26" y1="52" x2="246" y2="52" stroke="{INK}" stroke-opacity=".5" stroke-width=".8"/>')
    svg.text(26, 46, source, font="mono", size=10.5, fill=MUTED)
    svg.text(26, 106, metric, font="serif", size=50)
    y = 132
    for line in lines:
        y = svg.wrap(26, y, line, 32, line=17, font="sans", size=13, fill="#3c3127") + 4
    svg.add("</g>")
    pin(svg, 136, 22)
    return svg.render()


def exhibit(lang: str) -> str:
    c = COPY[lang]
    svg = Svg(828, 330, c["exhibit_title"], lang)
    grain_filter(svg, "pgrain", 0.6, 0.3, 13)
    photo = base64.b64encode(EXHIBIT_PHOTO.read_bytes()).decode()
    svg.add(f'<rect width="828" height="330" rx="8" fill="{ROOM}"/>',
            '<g transform="rotate(-2 170 165)">'
            '<rect x="28" y="22" width="300" height="290" fill="#e2dccf" filter="url(#pgrain)"/>'
            '<image x="40" y="34" width="276" height="245" preserveAspectRatio="xMidYMid slice" '
            f'href="data:image/jpeg;base64,{photo}"/>')
    svg.text(44, 300, "joaoramos-dev.vercel.app", font="mono", size=11, fill=MUTED)
    svg.add("</g>")
    pin(svg, 176, 28)
    svg.add('<g transform="rotate(-14 270 286)"><path d="M232 272 h86 v30 h-86 l-10 -15 Z" '
            f'fill="#c9ae7c" filter="url(#pgrain)"/><circle cx="238" cy="287" r="3" fill="{ROOM}"/>')
    svg.text(276, 292, c["exhibit_tag"], font="mono", size=11, anchor="middle", spacing=1.2)
    svg.add("</g>")
    svg.text(384, 76, c["exhibit_name"], font="serif", size=34, fill=CREAM)
    y = svg.wrap(384, 110, c["exhibit_text"], 52, line=22, font="sans", size=15, fill="#c4b9ab")
    svg.text(384, y + 14, "React Three Fiber · Three.js · Blender + Python · KTX2", font="mono",
             size=11.5, fill=GOLD)
    svg.add(f'<rect x="384" y="{y + 40}" width="190" height="38" rx="19" fill="none" stroke="{GOLD}" '
            'stroke-width="1.4"/>')
    svg.text(479, y + 64, c["exhibit_button"], font="sansm", size=14, fill=GOLD, anchor="middle")
    return svg.render()


def tech_sheet(lang: str, title: str, groups, rot: float, color: str, stamp: str | None) -> str:
    c = COPY[lang]
    svg = Svg(412, 300, f"{title}: " + "; ".join(f"{k}: {v}" for k, v in groups), lang)
    grain_filter(svg, "pgrain", 0.6, 0.32, 17)
    svg.add(f'<g transform="rotate({rot} 206 150)">'
            f'<rect x="12" y="12" width="388" height="276" fill="{color}" filter="url(#pgrain)"/>')
    svg.text(32, 44, c["sheet_kicker"], font="mono", size=10, fill=MUTED, spacing=1.5)
    svg.text(32, 74, title, font="serif", size=24)
    svg.add(f'<line x1="32" y1="88" x2="380" y2="88" stroke="{INK}" stroke-opacity=".45" stroke-width=".8"/>')
    y = 112
    for key, value in groups:
        svg.text(32, y, key, font="mono", size=10.5, fill=MUTED)
        y = svg.wrap(32, y + 18, value, 50, line=17, font="sans", size=13) + 8
    if stamp:
        svg.add(f'<g transform="rotate(-8 300 250)" opacity=".8"><rect x="200" y="236" width="196" '
                f'height="30" rx="3" fill="none" stroke="{STAMP}" stroke-width="2"/>')
        svg.text(298, 256, stamp, font="mono", size=11, fill=STAMP, anchor="middle", spacing=1)
        svg.add("</g>")
    svg.add("</g>")
    pin(svg, 206, 22)
    return svg.render()


SHEET_STYLE = {"backend": (-1.0, "#cdbf9c"), "frontend": (-1.2, "#c9bc98"),
               "data": (1.1, "#d3c8ad"), "ai": (0.8, "#cfc4a4")}
CLIPPING_STYLE = {"conversions": (-1.5, "#cfc7b4"), "payroll": (1.2, "#d2c9ae"),
                  "esocial": (-0.8, "#cbc3b0")}


def static_tiles(lang: str) -> dict[str, str]:
    """Every tile that does not depend on live data, by file name."""
    c = COPY[lang]
    tiles = {"hero.svg": hero(lang), "timeline.svg": timeline(lang), "exhibit-portfolio.svg": exhibit(lang)}
    for name, label, detail, icon in c["links"]:
        tiles[f"link-{name}.svg"] = link_card(lang, label, detail, icon)
    for name, words in c["labels"].items():
        tiles[f"label-{name}.svg"] = label_tape(lang, words)
    for name, metric, lines, source in c["clippings"]:
        tiles[f"evidence-{name}.svg"] = clipping(lang, name, metric, lines, source, *CLIPPING_STYLE[name])
    for name, title, groups, stamp in c["sheets"]:
        tiles[f"sheet-{name}.svg"] = tech_sheet(lang, title, groups, *SHEET_STYLE[name], stamp)
    return tiles


def format_metric(value: int | None, thousands: str) -> str:
    return "-" if value is None else f"{value:,}".replace(",", thousands)


def lab_report(stats: ProfileStats, user: str, lang: str) -> str:
    """The live statistics, typed on a lab form."""
    c = COPY[lang]
    values = (stats.age, stats.repositories, stats.commits, stats.lines_added, stats.stars)
    shown = [(label, format_metric(value, c["thousands"])) for label, value in zip(c["report_labels"], values)]
    svg = Svg(828, 190, f"{c['report_title']}: " + ", ".join(f"{k} {v}" for k, v in shown), lang)
    grain_filter(svg, "pgrain", 0.6, 0.3, 19)
    svg.add('<rect x="6" y="8" width="816" height="172" fill="#d6cdb9" filter="url(#pgrain)"/>')
    for y in range(70, 176, 26):
        svg.add(f'<line x1="6" y1="{y}" x2="822" y2="{y}" stroke="#46556a" stroke-opacity=".22" stroke-width=".7"/>')
    svg.add(f'<line x1="70" y1="8" x2="70" y2="180" stroke="{STAMP}" stroke-opacity=".45" stroke-width=".9"/>')
    svg.text(90, 44, c["report_kicker"], font="mono", size=11, fill=MUTED, spacing=1.5)
    svg.text(806, 44, f"github.com/{user}", font="mono", size=11, fill=MUTED, anchor="end")
    for i, (label, value) in enumerate(shown):
        x = 90 + i * 146
        svg.text(x, 112, value, font="mono", size=30)
        svg.text(x, 140, label, font="sans", size=13, fill=MUTED)
    svg.text(90, 168, c["report_note"], font="sans", size=12, fill=MUTED)
    return svg.render()

