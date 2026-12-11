#!/usr/bin/env python3
"""Builds the Sumtimes pages from the page bodies in _build/<language>/.

English is served from the top folder, every other language from its own folder (de/privacy.html and so on).
An English page sends a visitor on to their own language when there is one; "?lang=en" keeps English, which
is what the language links use. GitHub Pages leaves folders starting with "_" out of the site.

Run: python3 _build/build.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Language code, folder, its own name, words around the page
LANGUAGES = [
    ("en", "", "English", {
        "support": "Support", "privacy": "Privacy",
        "titles": {"index": "Sumtimes · Cross Maths Puzzles", "privacy": "Privacy policy · Sumtimes", "support": "Support · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes is a cross-maths crossword for iPhone and iPad: fill the board so every sum adds up, with new daily puzzles for everyone.",
            "privacy": "What the Sumtimes puzzle game keeps, what it sends and to whom.",
            "support": "Help with the Sumtimes puzzle game: how to play, daily puzzles, hints, Sumtimes Plus and getting in touch.",
        },
    }),
    ("de", "de", "Deutsch", {
        "support": "Hilfe", "privacy": "Datenschutz",
        "titles": {"index": "Sumtimes · Mathe-Kreuzworträtsel", "privacy": "Datenschutzerklärung · Sumtimes", "support": "Hilfe · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes ist ein Mathe-Kreuzworträtsel für iPhone und iPad: Fülle das Spielfeld, bis jede Rechnung aufgeht, mit neuen Tagesrätseln für alle.",
            "privacy": "Was das Rätselspiel Sumtimes speichert, was es sendet und an wen.",
            "support": "Hilfe zum Rätselspiel Sumtimes: Spielanleitung, Tagesrätsel, Tipps, Sumtimes Plus und Kontakt.",
        },
    }),
    ("fr", "fr", "Français", {
        "support": "Assistance", "privacy": "Confidentialité",
        "titles": {"index": "Sumtimes · Mots croisés de calcul", "privacy": "Politique de confidentialité · Sumtimes", "support": "Assistance · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes, des mots croisés de calcul pour iPhone et iPad : remplis la grille pour que chaque calcul tombe juste, avec de nouveaux puzzles du jour pour tous.",
            "privacy": "Ce que le jeu Sumtimes garde, ce qu’il envoie et à qui.",
            "support": "Aide pour le jeu Sumtimes : comment jouer, puzzles du jour, indices, Sumtimes Plus et contact.",
        },
    }),
    ("es", "es", "Español", {
        "support": "Ayuda", "privacy": "Privacidad",
        "titles": {"index": "Sumtimes · Crucigramas de cálculo", "privacy": "Política de privacidad · Sumtimes", "support": "Ayuda · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes es un crucigrama de cálculo para iPhone y iPad: completa el tablero para que cada operación cuadre, con puzles diarios nuevos para todos.",
            "privacy": "Qué guarda el juego Sumtimes, qué envía y a quién.",
            "support": "Ayuda con el juego Sumtimes: cómo jugar, puzles diarios, pistas, Sumtimes Plus y contacto.",
        },
    }),
    ("it", "it", "Italiano", {
        "support": "Assistenza", "privacy": "Privacy",
        "titles": {"index": "Sumtimes · Cruciverba di calcolo", "privacy": "Informativa sulla privacy · Sumtimes", "support": "Assistenza · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes è un cruciverba di calcolo per iPhone e iPad: completa la griglia perché ogni operazione torni, con nuovi puzzle del giorno per tutti.",
            "privacy": "Cosa conserva il gioco Sumtimes, cosa invia e a chi.",
            "support": "Aiuto per il gioco Sumtimes: come si gioca, puzzle del giorno, aiuti, Sumtimes Plus e contatti.",
        },
    }),
    ("pt-BR", "pt-br", "Português (Brasil)", {
        "support": "Suporte", "privacy": "Privacidade",
        "titles": {"index": "Sumtimes · Palavras cruzadas de contas", "privacy": "Política de privacidade · Sumtimes", "support": "Suporte · Sumtimes"},
        "descriptions": {
            "index": "Sumtimes é uma palavra cruzada de contas para iPhone e iPad: preencha o tabuleiro para que toda conta feche, com novos desafios diários para todos.",
            "privacy": "O que o jogo Sumtimes guarda, o que envia e para quem.",
            "support": "Ajuda com o jogo Sumtimes: como jogar, desafios diários, dicas, Sumtimes Plus e contato.",
        },
    }),
]

PAGES = ["index", "privacy", "support"]

# Sends a visitor on from an English page to the same page in their language
REDIRECT = """<script>
  (function () {
    try {
      if (/[?&]lang=en\\b/.test(location.search)) sessionStorage.setItem("lang", "en");
      if (sessionStorage.getItem("lang") === "en") return;
    } catch (e) {
      if (/[?&]lang=en\\b/.test(location.search)) return;
    }
    var folders = { de: "de", fr: "fr", es: "es", it: "it", pt: "pt-br" };
    var languages = navigator.languages || [navigator.language || "en"];
    for (var i = 0; i < languages.length; i++) {
      var base = String(languages[i]).toLowerCase().split("-")[0];
      if (base === "en") return;
      if (folders[base]) {
        var page = location.pathname.split("/").pop() || "index.html";
        location.replace(folders[base] + "/" + page);
        return;
      }
    }
  })();
</script>
"""


def href(from_folder, to_folder, page):
    """A link from a page in one language's folder to the same page in another's"""
    target = ("../" if from_folder else "") + (to_folder + "/" if to_folder else "")
    target += "" if page == "index" else page + ".html"
    # English keeps its own page only when asked, or the visitor would be sent straight back
    return (target or "./") + ("?lang=en" if not to_folder else "")


def build():
    for code, folder, own_name, words in LANGUAGES:
        for page in PAGES:
            with open(os.path.join(ROOT, "_build", code.lower(), page + ".html"), encoding="utf-8") as f:
                body = f.read()
            up = "../" if folder else ""
            alternates = "".join(
                '<link rel="alternate" hreflang="{}" href="https://emperor-tim.github.io/sumtimes-privacy/{}">\n'.format(
                    c, (f + "/" if f else "") + ("" if page == "index" else page + ".html"))
                for c, f, _, _ in LANGUAGES)
            switch = " · ".join(
                ('<span aria-current="true">{}</span>' if c == code else '<a href="{1}" hreflang="{2}" lang="{2}">{0}</a>').format(
                    n, href(folder, f, page), c)
                for c, f, n, _ in LANGUAGES)
            current = lambda p: ' aria-current="page"' if p == page else ""
            html = f"""<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{words["titles"][page]}</title>
<meta name="description" content="{words["descriptions"][page]}">
{alternates}{REDIRECT if not folder else ""}<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header>
  <a class="name" href="./">Sumtimes</a>
  <nav>
    <a href="support.html"{current("support")}>{words["support"]}</a>
    <a href="privacy.html"{current("privacy")}>{words["privacy"]}</a>
  </nav>
</header>

<main>
<article class="sheet">
{body}</article>
</main>

<footer>
  <p class="languages">{switch}</p>
  <p>© 2026 Timothy Mironenko</p>
</footer>
</body>
</html>
"""
            out_folder = os.path.join(ROOT, folder)
            os.makedirs(out_folder, exist_ok=True)
            with open(os.path.join(out_folder, page + ".html"), "w", encoding="utf-8") as f:
                f.write(html)


if __name__ == "__main__":
    build()
