#!/usr/bin/env python3
"""Builds jaskl.ca: index.html and apps/<slug>/index.html, from the data below.

    python3 tools/build.py

The site stays plain static files (Netlify publishes the repo as is), so commit the generated HTML.
To add an app: add an entry to APPS, put its images in apps/<slug>/img/ (icon.webp, screenshots as .webp,
demo-poster.webp) and its video at apps/<slug>/demo.mp4, then run this script.
"""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jaskl.ca"
EMAIL = "jaskl.support@gmail.com"
PLAY = "https://play.google.com/store/apps/details?id="

# Colours: (light theme, dark theme). app = buttons and borders, ink = coloured text, on = text on an app-coloured button.
APPS = [
    {
        "slug": "wordsquares", "tech": ["Kotlin", "Jetpack Compose", "Supabase", "Web version"], "name": "WordSquares", "pkg": "com.tessera.ca",
        "tagline": "Slide. Lock. Spell it both ways.", "genre": "Word puzzle",
        "app": ("#2c2847", "#e5b94e"), "ink": ("#5b4a9e", "#e5b94e"), "on": ("#ffffff", "#1d1a2e"),
        "summary": "A sliding-tile puzzle where the answer is a word square that reads the same across and down. Slide rows and columns, lock the letters you're sure of, and put every tile back in its square.",
        "lede": "The answer is a word square: BAT, ARE, TEN reads the same across and down. The tiles start scrambled. Slide whole rows and columns, lock the letters you're sure of, and get every tile into its exact square before you run out of moves.",
        "web_demo": "https://wordsquares.jaskl.ca",
        "demo_title": "Try it in your browser",
        "demo_text": "WordSquares also runs on the web, built from the same rules as the Android app. Play the tutorial and the first levels at wordsquares.jaskl.ca, or watch the 15-second tour.",
        "shots": [
            ("01-daily-5x5", "Daily 5×5: slide rows and columns until the board matches the target"),
            ("02-how-to-play", "The tutorial: a 3×3 square, three tiles already in place"),
            ("03-home", "Home: continue your level, three daily puzzles, head-to-head challenges"),
            ("04-promo-genius", "Store art: the hook"),
            ("05-promo-percent", "Store art: how many players solve it"),
        ],
        "features": [
            ("Slide whole lines", "Each move shifts a full row or column one step, and the tile that falls off one end wraps around to the other."),
            ("Lock what you know", "Pin a tile and it stays put while the rest of its line rotates around it. Locks are limited, so spend them well."),
            ("A target with gaps", "The small target grid shows the answer with some letters hidden, always in mirror pairs. Stuck? Buy a peek."),
            ("Stars for fewer moves", "Every level has a move limit. Finish well under it for three stars, and finish fast for more points."),
            ("Three daily puzzles", "New 4×4, 5×5 and 6×6 puzzles every day, the same for every player, with a daily leaderboard."),
            ("Head to head", "Send someone a challenge and race each other on the same puzzle."),
        ],
        "stack": [
            ("Language", "Kotlin"),
            ("UI", "Jetpack Compose, Material 3 with a custom theme"),
            ("Architecture", "Single activity, MVVM with StateFlow, Hilt"),
            ("Game rules", "A pure Kotlin module with no Android imports, fully unit tested"),
            ("Data", "Room and DataStore on the device, cloud save with merge rules"),
            ("Backend", "Supabase: Postgres with row-level security, score checks, a Play purchase-verification Edge Function"),
            ("Web", "React, TypeScript and Vite port at wordsquares.jaskl.ca"),
        ],
        "notes": [
            "Every rule lives in a Kotlin module with no Android code in it: sliding around locked tiles, hiding letters in mirror pairs, move limits and scoring. It's all unit tested before any screen touches it.",
            "Puzzles come from an offline Python generator that searches for symmetric word squares from 3×3 up and bundles them as JSON, so the app plays fully offline.",
            "Scores go through a database function that checks a score is actually possible before it reaches the leaderboard.",
        ],
    },
    {
        "slug": "jumble-crosswords", "tech": ["Kotlin", "Jetpack Compose", "Supabase", "Push notifications"], "name": "Jumble Crosswords", "pkg": "com.jumblecrosswords.app",
        "tagline": "Crosswords meet anagrams.", "genre": "Word puzzle",
        "app": ("#0f766e", "#2dd4bf"), "ink": ("#0f766e", "#5eead4"), "on": ("#ffffff", "#0b1f1d"),
        "summary": "A crossword with no written clues. Every puzzle has one category and a pool of letter tiles to fill the grid with, decoys included.",
        "lede": "A crossword with no written clues. Every puzzle has one category, like Colors or Dog Breeds, and a pool of letter tiles to fill the grid with. Gold squares give you a head start, and some of the tiles are decoys you won't need.",
        "demo_title": "See a puzzle solved",
        "demo_text": "Fifteen seconds of play: pick the category, place the tiles, watch the grid fill in.",
        "shots": [
            ("01-puzzle", "Medium daily: Punctuation Marks, with the letter pool and its decoys below the grid"),
            ("02-home", "Home: the tutorial, four daily challenges and your guest profile"),
            ("promo-crosswords-meet-anagrams", "Store art: crosswords meet anagrams"),
            ("promo-no-clues", "Store art: no clues, just a category"),
            ("promo-daily-challenges", "Store art: daily challenges"),
            ("promo-600-levels", "Store art: 600 levels"),
        ],
        "features": [
            ("One category, no clues", "The category is the only hint. Work out which words fit and which letters go where."),
            ("Decoy tiles", "The pool always holds a few letters you don't need, so you can't just use everything."),
            ("Help when you want it", "Spend coins to reveal three letters or clear out every decoy. Each one adds 30 seconds to your time."),
            ("600 levels in four tiers", "150 each of Easy, Medium, Hard and Expert. Hard and Expert put two categories in one grid."),
            ("Four daily challenges", "One per difficulty every day, timed, with leaderboards and coin prizes."),
            ("Friends", "Invite friends with a link and see where you rank among them on every level."),
        ],
        "stack": [
            ("Language", "Kotlin 2"),
            ("UI", "Jetpack Compose, light and dark themes"),
            ("Backend", "Supabase: Postgres, row-level security, Edge Functions in TypeScript (Deno), pg_cron"),
            ("Notifications", "Firebase Cloud Messaging for friend invites and daily reminders"),
            ("Content", "Node level generator over about 150 hand-reviewed category lists"),
            ("Money", "Google Play Billing (coins, remove ads), AdMob"),
        ],
        "notes": [
            "The 600 levels are generated, not hand-built. A script draws each level's words from a category list, lays them into a crossing grid, and if one word won't connect it swaps just that word for another from the same list.",
            "The daily puzzles stay on the server and are released day by day, so nobody can read tomorrow's answers out of the app.",
            "The game engine was written and unit tested before any UI, and the build matched a playable design prototype screen for screen.",
        ],
    },
    {
        "slug": "scatterwords", "tech": ["React Native", "Expo", "Reanimated", "Firebase"], "name": "ScatterWords", "pkg": "com.scatterwords.app",
        "tagline": "Tap what fits. Skip what doesn't.", "genre": "Word game",
        "app": ("#3e4259", "#aab1d9"), "ink": ("#4b5280", "#c3c9ee"), "on": ("#ffffff", "#1b1d2a"),
        "summary": "A fast, calm word-sorting game. Words drift, fall, rise and flip across the screen; tap the ones that fit the category and let the rest go.",
        "lede": "Each level gives you one category, like Dog Breeds or Lakes. Words drift, fall, rise, pop and flip across the screen. Tap the ones that belong and let the others go, with 30 seconds and five lives.",
        "demo_title": "Watch the tutorial",
        "demo_text": "A real run through the in-app tutorial, recorded on an Android emulator: tap the dog breed, let the decoys fall, then build a five-word combo.",
        "shots": [
            ("01-combo", "Tutorial: find all five dog breeds in a row for a combo"),
            ("02-daily", "Daily challenge: Countries, with words crossing the play field"),
            ("03-home", "Home: tutorial, levels and three daily challenges"),
            ("promo-hero", "Store art: tap what fits, skip what doesn't"),
            ("promo-categories", "Store art: categories that twist"),
            ("promo-learn", "Store art: learn as you play"),
            ("promo-styles", "Store art: seven ways for words to move"),
            ("promo-daily", "Store art: daily challenges"),
            ("promo-tournament", "Store art: leaderboards"),
        ],
        "features": [
            ("Seven ways to move", "Words drift, fall, rise, pop and flip, and the styles mix together as you climb."),
            ("Categories that twist", "Later levels add synonyms, combined rules, negated rules like “an animal but not a bird”, and narrowed ones."),
            ("Learn as you play", "After each level you see the fitting words you missed and why each one fit. Huron? It's a lake."),
            ("Three tracks", "Easy, Medium and Hard, 100 levels each, with combos, star ratings and replays."),
            ("Daily challenges", "One try each at Easy, Medium and Hard, the same categories for every player, with a daily leaderboard."),
            ("Guest or Google", "Play straight away as a guest, or sign in with Google to keep your progress."),
        ],
        "stack": [
            ("Framework", "React Native with Expo and Expo Router, TypeScript"),
            ("Animation", "Reanimated on the UI thread, Gesture Handler for hit-testing"),
            ("Game rules", "A pure TypeScript engine driven by a requestAnimationFrame loop"),
            ("Backend", "Firebase: Google sign-in, progress sync, leaderboards"),
            ("Money", "AdMob interstitials between levels, a one-time remove-ads purchase"),
        ],
        "notes": [
            "Word motion is closed-form maths that Reanimated evaluates on the UI thread every frame, and taps are hit-tested at the moment your finger lands. A quick tap on a fast word counts, and React only re-renders when something spawns, gets hit or scores.",
            "The level generator was ported from a JavaScript reference and checked against it for all 300 launch levels, so the app produces exactly the levels that were designed.",
            "The play field is measured on each phone, and lanes and flip tiles spread to fit, so the game feels the same on a small phone and a large one.",
        ],
    },
    {
        "slug": "wordstack", "tech": ["Kotlin", "Jetpack Compose", "Supabase", "Python pipelines"], "name": "Wordstack", "pkg": "com.wordstack.app",
        "tagline": "Spell words. Stack blocks.", "genre": "Word game",
        "app": ("#0e7490", "#5ec8e5"), "ink": ("#0e7490", "#7dd8ef"), "on": ("#ffffff", "#0d1420"),
        "summary": "Falling blocks meet word puzzles. Every block is a letter; spell words as they land, and fill a row to win a bonus round.",
        "lede": "Falling blocks meet word puzzles. Every block is a letter tile. Steer each piece as it falls and spell words across, down or diagonally as it lands. Words score, but the letters stay, so RIB now can become BRIBE later.",
        "demo_title": "Watch a full game",
        "demo_text": "An unedited game, recorded on an Android emulator: pieces land, words light up and score one at a time, and the board fills until it stacks out at 433 points.",
        "shots": [
            ("01-board", "Mid-game: 433 points, with recent words TAR, AGE, CAN and OCA"),
            ("02-words", "Words found so far, shown above the board with their points"),
            ("03-game-over", "Stacked out: score, words made and your best"),
            ("04-home", "Home: best scores, tokens, power-ups and daily achievements"),
        ],
        "features": [
            ("Letters stay on the board", "Each word scores its letter values times its length, and its letters stay put to build longer words later."),
            ("Fill a row, win a bonus round", "A full row gives you 30 seconds to unscramble its letters into as many words as you can, then it clears and everything drops."),
            ("Power-ups for tight spots", "Scramble shuffles every letter on the board. Bomb blows up a 5×5 square, where and when you choose."),
            ("Achievements", "New goals every day, like clearing 10 rows or making 30 words, plus all-time milestones."),
            ("Leaderboards", "See how your best games rank today, this week and of all time."),
            ("A real dictionary", "About 50,000 real English words, every one with a definition. Tap any word in your collection to read it."),
        ],
        "stack": [
            ("Language", "Kotlin"),
            ("UI", "Jetpack Compose, dark and light themes"),
            ("Game rules", "Pure Kotlin board, pieces, word finder and game state machine, unit tested"),
            ("Data", "DataStore with offline queues for games and events"),
            ("Backend", "Supabase: guest and Google accounts, game sync, row-level security, RPCs"),
            ("Content", "Python pipelines for the word list, letter combinations and sound effects"),
        ],
        "notes": [
            "The word list is built by a pipeline: start from the public-domain ENABLE list, remove profanity, then keep only words WordNet can define. That leaves about 52,000 of ENABLE's 80,000 and drops obscure Scrabble words nobody would recognise.",
            "Pieces never carry nonsense. Every two touching tiles form a letter pair that's common in English, from tables a script generates from the common-word list.",
            "Guest accounts hand over to Google sign-in with a one-time ticket, and the server decides whether the guest's games move across or the account's existing progress wins. Nothing is ever half-merged.",
        ],
    },
    {
        "slug": "learn-everything", "tech": ["React Native", "Expo", "Claude API", "SQLite"], "name": "Learn Everything", "pkg": "com.learneverything.app",
        "tagline": "Swipe to learn anything.", "genre": "Education", "badge": "New",
        "app": ("#0b0b10", "#d4ff3a"), "ink": ("#4d6100", "#d4ff3a"), "on": ("#d4ff3a", "#0b0b10"),
        "summary": "Bite-size lessons instead of doomscrolling. Pick from about 8,700 topics; Claude designs the course and writes every lesson as a deck of swipeable cards.",
        "lede": "Swap doomscrolling for bite-size lessons. Pick from a catalogue of about 8,700 topics in 58 departments, or name your own. Claude designs the course, then writes each lesson as a deck of full-screen cards you swipe through, with quick checks and a tutor to ask.",
        "demo_title": "Swipe through a lesson",
        "demo_text": "A real lesson, recorded on an Android emulator: lesson 3 of 29 in a course on supermassive black holes, from the cover card through the concepts to the knowledge check.",
        "shots": [
            ("01-lesson-cover", "A lesson cover: what you'll learn and how long it takes"),
            ("02-one-idea-per-card", "One idea per card"),
            ("03-visuals", "Diagrams drawn for the lesson"),
            ("04-quizzes", "Quick checks as you go"),
            ("05-recap", "A recap at the end of every lesson"),
            ("06-daily-streak", "A daily streak"),
            ("07-topics", "Your topics"),
            ("08-discover", "Discover: thousands of topics across 58 departments"),
            ("09-concept-card", "A concept card: prograde vs. retrograde orbits"),
            ("10-knowledge-check", "The knowledge check at the end of a lesson"),
        ],
        "features": [
            ("Real courses, not trivia", "Each topic becomes a full course. Supermassive Black Holes, for example, runs to 29 lessons."),
            ("One idea per card", "Lessons are decks of full-screen cards. Swipe forward, swipe back, done in a few minutes."),
            ("Diagrams in the lesson", "Claude draws diagrams for the ideas that need them, rendered right on the card."),
            ("Checks and recaps", "Quick questions as you go, a knowledge check at the end, and a recap to lock it in."),
            ("Ask about any card", "Confused? Ask a follow-up question and get an answer about exactly what you're reading."),
            ("Never wait for the next one", "The next lessons are written in the background while you read, so you roll straight on."),
        ],
        "stack": [
            ("Framework", "React Native with Expo and Expo Router, TypeScript"),
            ("AI", "Claude via the Anthropic API, with structured outputs checked by zod schemas"),
            ("Storage", "SQLite on the device: courses, progress, streaks and cached lessons"),
            ("Graphics", "Claude-drawn SVG diagrams, sanitized and rendered with react-native-svg"),
            ("Backend", "Supabase, Firebase Cloud Messaging"),
            ("Money", "Free plan with three topics; Premium subscription; AdMob"),
        ],
        "notes": [
            "A curriculum is generated once per course and each lesson once, then cached on the device, so a lesson you've opened costs nothing to reopen.",
            "A lesson takes 30 to 60 seconds to write, which is too long to wait for. The app writes the next one to three lessons in the background, deduplicating requests and running at most three at a time.",
            "The topic catalogue is pre-generated and bundled with the app, so browsing 8,700 topics is instant and offline.",
        ],
    },
]

WEB_APPS = [
    ("https://tutor.jaskl.ca", "AI Tutor", "Self-study university courses with a patient AI tutor: worked examples, practice questions marked from a photo of your handwriting, quizzes and exams.", "#b02a78", "tutor.jaskl.ca"),
    ("https://kindred.jaskl.ca", "Kindred AI", "Find the people who think like you do. Answer what you actually believe, see whose answers look like yours, and write to them.", "#0f7c7c", "kindred.jaskl.ca"),
    ("https://python.jaskl.ca", "Python with Claude", "A full Python course, from your first print() to pandas and PySpark, with every exercise checked line by line. Private.", "#2f5fa8", "python.jaskl.ca"),
    ("https://resumebuilder.jaskl.ca", "Resume Builder", "Paste a job posting and get a resume and cover letter written for it from my profile, saved to Google Drive, with a tracker for every application. Private.", "#a3520c", "resumebuilder.jaskl.ca"),
]

# ——— shared pieces ———

ICON = {
    "play": '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 2.8v18.4c0 .6.7 1 1.2.7l15.6-9.2c.5-.3.5-1.1 0-1.4L5.7 2.1c-.5-.3-1.2.1-1.2.7z"/></svg>',
    "video": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="14" height="14"/><path d="M16 10l6-3v10l-6-3"/></svg>',
    "images": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/></svg>',
    "arrow": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "globe": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>',
    "mail": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14"/><path d="M3 7l9 6 9-6"/></svg>',
    "copy": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12"/><path d="M5 15H3V3h12v2"/></svg>',
}

FAVICON = "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 16 16%27%3E%3Crect x=%272%27 y=%272%27 width=%2712%27 height=%2712%27 fill=%27%23ec3013%27/%3E%3C/svg%3E"


def e(s):
    return escape(s, quote=True)


def head(title, desc, url, prefix, image=None, extra_style="", ld=None):
    og_img = f'\n<meta property="og:image" content="{image}">' if image else ""
    ld_block = f'\n<script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False, indent=1)}\n</script>' if ld else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Kevin Boak">
<link rel="canonical" href="{url}">
<link rel="icon" href="{FAVICON}">
<meta name="theme-color" content="#f3f2f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#161514" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="JASKL">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">{og_img}{ld_block}
<!-- The saved theme, before anything paints (no flash). -->
<script>try {{ var t = localStorage.getItem("jaskl.theme"); if (t === "light" || t === "dark") document.documentElement.dataset.theme = t; }} catch (e) {{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/site.css">{extra_style}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(prefix, links):
    items = "\n    ".join(f'<a class="nav-link{" hide-sm" if hide else ""}" href="{href}">{label}</a>' for href, label, hide in links)
    return f"""<header class="nav">
  <div class="wrap">
    <a class="brand" href="{prefix or './'}" aria-label="JASKL home"><span class="brand-mark" aria-hidden="true"></span>JASKL</a>
    {items}
    <button class="btn theme-btn" type="button" id="theme" aria-label="Switch to dark mode" title="Dark mode">
      <svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
      <svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
    </button>
  </div>
</header>
"""


def footer(prefix):
    home = prefix or "./"
    return f"""<footer>
  <div class="wrap">
    <span class="muted">© <span id="year">2026</span> JASKL · Kevin Boak</span>
    <nav aria-label="Footer">
      <a href="{home}#apps">Android apps</a>
      <a href="{home}#experience">Experience</a>
      <a href="{home}#web">Web apps</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </nav>
  </div>
</footer>
<script src="{prefix}assets/site.js" defer></script>
</body>
</html>
"""


def app_vars(a):
    (al, ad), (il, idk), (ol, od) = a["app"], a["ink"], a["on"]
    light = f"--app: {al}; --app-ink: {il}; --on-app: {ol};"
    dark = f"--app: {ad}; --app-ink: {idk}; --on-app: {od};"
    return f"""
<style>
  :root {{ {light} }}
  @media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ {dark} }} }}
  :root[data-theme="dark"] {{ {dark} }}
</style>"""


def play_btn(a, cls="btn btn-primary"):
    return f'<a class="{cls}" href="{PLAY}{a["pkg"]}" rel="noopener">{ICON["play"]} Get it on Google Play</a>'


# ——— home page ———

def home():
    rows = []
    for a in APPS:
        s = a["slug"]
        shots = [x for x, _ in a["shots"] if not x.startswith("promo")][:2]
        imgs = "".join(f'<img src="apps/{s}/img/{x}.webp" alt="" loading="lazy" width="720" height="1600">' for x in shots)
        chips = "".join(f"<li>{e(v)}</li>" for v in [a["genre"]] + a["tech"][:3])
        badge = f'<li style="border-color: var(--app); color: var(--app-ink)">{a["badge"]}</li>' if a.get("badge") else ""
        (al, ad), (il, idk), (ol, od) = a["app"], a["ink"], a["on"]
        rows.append(f"""        <article class="app-row app-{s}" aria-labelledby="t-{s}">
          <a class="app-media" href="apps/{s}/#screenshots" aria-label="{e(a['name'])} screenshots">{imgs}</a>
          <div class="app-body">
            <div class="app-head">
              <img class="app-icon" src="apps/{s}/img/icon.webp" alt="" width="64" height="64">
              <div>
                <h3 id="t-{s}"><a href="apps/{s}/">{e(a['name'])}</a></h3>
                <p class="app-tagline">{e(a['tagline'])}</p>
              </div>
            </div>
            <ul class="chips" aria-label="About this app">{badge}{chips}</ul>
            <p class="app-desc">{e(a['summary'])}</p>
            <div class="app-links">
              <a class="btn btn-primary btn-small" href="apps/{s}/">More about {e(a['name'])} {ICON['arrow']}</a>
              <a class="btn btn-secondary btn-small" href="apps/{s}/#screenshots">{ICON['images']} Screenshots</a>
              <a class="btn btn-secondary btn-small" href="apps/{s}/#demo">{ICON['video']} Demo</a>
              {play_btn(a, "btn btn-secondary btn-small")}
            </div>
          </div>
        </article>""")
    # Each row takes its app's colours.
    row_css = []
    for a in APPS:
        (al, ad), (il, idk), (ol, od) = a["app"], a["ink"], a["on"]
        s = a["slug"]
        row_css.append(f"  .app-{s} {{ --app: {al}; --app-ink: {il}; --on-app: {ol}; }}")
        row_css.append(f"  @media (prefers-color-scheme: dark) {{ :root:not([data-theme=\"light\"]) .app-{s} {{ --app: {ad}; --app-ink: {idk}; --on-app: {od}; }} }}")
        row_css.append(f"  :root[data-theme=\"dark\"] .app-{s} {{ --app: {ad}; --app-ink: {idk}; --on-app: {od}; }}")
    style = "\n<style>\n" + "\n".join(row_css) + "\n</style>"

    fan = "\n        ".join(f'<a href="apps/{a["slug"]}/" aria-label="{e(a["name"])}"><img src="apps/{a["slug"]}/img/icon.webp" alt="" width="256" height="256"></a>' for a in APPS)
    webapps = "\n".join(f"""        <li><a class="webapp" href="{u}" style="--c: {c}"><b>{e(n)}</b><span>{e(d)}</span><em>{h} →</em></a></li>""" for u, n, d, c, h in WEB_APPS)

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": f"{SITE}/#org", "name": "JASKL", "url": f"{SITE}/", "email": EMAIL,
         "founder": {"@type": "Person", "@id": f"{SITE}/#kevin"},
         "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": EMAIL}},
        {"@type": "Person", "@id": f"{SITE}/#kevin", "name": "Kevin Boak", "url": f"{SITE}/", "jobTitle": "Backend software and data engineer, Android app developer", "worksFor": {"@id": f"{SITE}/#org"}, "address": {"@type": "PostalAddress", "addressLocality": "Kitchener", "addressRegion": "ON", "addressCountry": "CA"}, "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Waterloo"}, "knowsAbout": ["Go", "Scala", "Spark", "Kafka", "Python", "SQL", "Kotlin", "Android development", "Data engineering"]},
        {"@type": "WebSite", "name": "JASKL", "alternateName": ["JASKL Apps", "Kevin Boak"], "url": f"{SITE}/", "publisher": {"@id": f"{SITE}/#org"}},
    ]}
    title = "Kevin Boak · Android apps and data engineering · JASKL"
    desc = "Kevin Boak builds Android apps under the JASKL name: WordSquares, Jumble Crosswords, ScatterWords, Wordstack and Learn Everything. Before that, 6+ years as a backend and data engineer at Index Exchange and StackAdapt."
    out = head(title, desc, f"{SITE}/", "", f"{SITE}/apps/wordsquares/img/feature.webp", style, ld)
    out += nav("", [("#apps", "Apps", False), ("#experience", "Experience", False), ("#web", "Web apps", True), ("#contact", "Contact", True)])
    out += f"""
<main id="main">
  <section class="hero">
    <div class="wrap">
      <div>
        <p class="kicker">JASKL · Kevin Boak</p>
        <h1>Backend engineer turned <em>Android app developer.</em></h1>
        <p class="lede muted">I'm Kevin Boak, a backend and data engineer from Kitchener, Ontario. I spent six years building high-throughput pipelines and reporting platforms at Index Exchange and StackAdapt. Now I build my own products: four word games and a learning app for Android, each with its own backend.</p>
        <div class="actions">
          <a class="btn btn-primary" href="#apps">See the apps</a>
          <a class="btn btn-secondary" href="#experience">My background</a>
        </div>
        <div class="stats">
          <div class="stat"><b>{len(APPS)}</b><span>Android apps</span></div>
          <div class="stat"><b>6+ yrs</b><span>backend &amp; data engineering</span></div>
          <div class="stat"><b>{len(WEB_APPS)}</b><span>web apps</span></div>
        </div>
      </div>
      <div class="icon-fan">
        {fan}
      </div>
    </div>
  </section>

  <section class="block" id="apps" aria-labelledby="apps-title">
    <div class="wrap">
      <div class="section-head">
        <div>
          <p class="kicker">Android apps</p>
          <h2 id="apps-title">What I've built</h2>
        </div>
        <p class="muted">Every app has its own page with screenshots, a demo video and a link to Google Play. The screenshots and videos come straight from the apps running on Android.</p>
      </div>
      <div class="showcase">
{chr(10).join(rows)}
      </div>
    </div>
  </section>

  <section class="block" id="experience" aria-labelledby="exp-title">
    <div class="wrap">
      <div class="exp">
        <div class="exp-side">
          <p class="kicker">Experience</p>
          <h2 id="exp-title">Six years of backend and data engineering, now shipping apps</h2>
          <p class="exp-years">6+<small>years building high-throughput pipelines, reporting platforms and distributed services</small></p>
          <p class="exp-award"><b>2020 New Engineer of the Year</b><span>Index Exchange</span></p>
        </div>
        <div class="exp-body">
          <p>Before apps, I was a backend and data engineer. At Index Exchange I owned the user-facing reporting systems end to end, and at StackAdapt I modernized business-critical pipelines. I work in Go, Scala and Spark, Python and SQL, and I'm used to working closely with data science, product and client teams.</p>
          <p class="muted">That background is all over the apps. The word lists are cleaned by pipelines, the level generators are checked against reference output, and scores are validated on the server before they reach a leaderboard. The parts users never see get the same care as the parts they do.</p>
          <ol class="timeline">
            <li><span class="when">2025 – now</span><div><h3>Independent Android app &amp; game developer</h3><p class="where">JASKL · Kitchener, ON (remote)</p><ul>
              <li>Design, build and ship Android apps and games solo, end to end: concept, game design, code, testing, store listing and release.</li>
              <li>Use Claude Code as a core part of the workflow, directing AI agents and reviewing, testing and correcting their output.</li>
              <li>Build, deploy and host my own web apps at jaskl.ca.</li></ul></div></li>
            <li><span class="when">Feb 2024 – Sep 2025</span><div><h3>Backend Golang Engineer</h3><p class="where">StackAdapt · Toronto, ON (remote)</p><ul>
              <li>Designed and built an internal reporting service that gave teams across the company visibility into key performance metrics.</li>
              <li>Migrated several high-throughput, business-critical data pipelines from HTTP to gRPC and Kafka, improving throughput, reliability and scalability.</li>
              <li>Designed, built and supported a new end-to-end AWS SES email events pipeline, partnering with data science to keep downstream data accurate.</li></ul></div></li>
            <li><span class="when">Jun 2019 – Feb 2024</span><div><h3>Senior Data Engineer (SE1 to SE3)</h3><p class="where">Index Exchange · Kitchener, ON</p><ul>
              <li>Designed, built and maintained the user-facing reporting platforms (CAL, Reporting API, Looker) used by internal teams and external clients.</li>
              <li>Subject matter expert for all user-reporting systems, leading improvements and keeping mission-critical reporting reliable.</li>
              <li>Built and operated reporting pipelines with Go, Spark/Scala, Vertica, Airflow, Kubernetes and Docker, monitored with OpenTelemetry, Prometheus and Grafana.</li>
              <li>Named 2020 New Engineer of the Year; promoted from SE1 to SE3 in four years.</li></ul></div></li>
            <li><span class="when">2015 – 2019</span><div><h3>BSc, Astrophysics &amp; Mathematics</h3><p class="where">University of Waterloo</p><ul>
              <li>Dean's List all four years, with a cumulative average above 90%.</li></ul></div></li>
          </ol>
        </div>
      </div>
      <div class="skills">
        <div class="skill"><h3>Languages</h3><ul class="chips"><li>Go</li><li>Scala</li><li>Python</li><li>SQL</li><li>TypeScript</li><li>Kotlin</li></ul></div>
        <div class="skill"><h3>Data &amp; streaming</h3><ul class="chips"><li>Spark</li><li>Kafka</li><li>gRPC</li><li>REST</li><li>Airflow</li><li>Oozie</li></ul></div>
        <div class="skill"><h3>Databases &amp; storage</h3><ul class="chips"><li>Vertica</li><li>ClickHouse</li><li>MySQL</li><li>MariaDB</li><li>Postgres</li><li>Elasticsearch</li><li>HDFS</li><li>S3</li></ul></div>
        <div class="skill"><h3>Cloud &amp; DevOps</h3><ul class="chips"><li>AWS</li><li>Kubernetes</li><li>Docker</li><li>GitLab CI/CD</li></ul></div>
        <div class="skill"><h3>Observability &amp; BI</h3><ul class="chips"><li>Prometheus</li><li>Grafana</li><li>InfluxDB</li><li>OpenTelemetry</li><li>Looker</li></ul></div>
        <div class="skill"><h3>Mobile &amp; apps</h3><ul class="chips"><li>Jetpack Compose</li><li>React Native</li><li>Expo</li><li>Supabase</li><li>Firebase</li><li>Play Billing</li><li>Claude API</li><li>Claude Code</li></ul></div>
        <div class="skill"><h3>Ways of working</h3><ul class="chips"><li>Agile</li><li>Scrum Master</li><li>JIRA</li><li>English and ASL</li></ul></div>
      </div>
    </div>
  </section>

  <section class="block" id="web" aria-labelledby="web-title">
    <div class="wrap">
      <div class="section-head">
        <div>
          <p class="kicker">Also on the web</p>
          <h2 id="web-title">Web apps</h2>
        </div>
        <p class="muted">Each one lives at its own address under jaskl.ca.</p>
      </div>
      <ul class="webapps">
{webapps}
      </ul>
    </div>
  </section>

  <section class="block" id="contact" aria-labelledby="contact-title">
    <div class="wrap">
      <div class="contact">
        <div>
          <p class="kicker">Contact</p>
          <h2 id="contact-title">Get in touch</h2>
          <p class="muted">Help with one of the apps, a job or a project, or just a hello. A person reads every email.</p>
          <p style="margin-top: 18px"><a class="email" href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <div>
          <div class="actions">
            <a class="btn btn-primary" href="mailto:{EMAIL}" style="--app: var(--accent); --on-app: var(--on-accent)">{ICON['mail']} Email me</a>
            <button class="btn btn-secondary" type="button" id="copy" data-email="{EMAIL}">{ICON['copy']} Copy address</button>
          </div>
          <span class="copied" id="copied" role="status"></span>
        </div>
      </div>
    </div>
  </section>
</main>

"""
    out += footer("")
    return out


# ——— app pages ———

def app_page(a):
    s = a["slug"]
    url = f"{SITE}/apps/{s}/"
    title = f"{a['name']} · {a['tagline']} · Android app by JASKL"
    others = [o for o in APPS if o is not a]
    shots = "\n".join(
        f"""        <li><button class="shot" type="button" aria-label="View larger: {e(cap)}"><img src="img/{f}.webp" alt="{e(cap)}" loading="lazy"></button><span class="shot-cap">{e(cap)}</span></li>"""
        for f, cap in a["shots"])
    features = "\n".join(f"        <li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in a["features"])
    stack = "\n".join(f"            <li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in a["stack"])
    notes = "\n".join(f"            <p>{e(n)}</p>" for n in a["notes"])
    chips = "".join(f"<li>{e(v)}</li>" for v in ["Android", a["genre"]] + a["tech"])
    other_links = "\n".join(f'        <li><a href="../{o["slug"]}/"><img src="../{o["slug"]}/img/icon.webp" alt="" width="52" height="52" loading="lazy"><span><b>{e(o["name"])}</b><span>{e(o["tagline"])}</span></span></a></li>' for o in others)
    web = a.get("web_demo")
    web_btn = f'<a class="btn btn-primary" href="{web}" rel="noopener">{ICON["globe"]} Play in your browser</a>' if web else ""
    demo_actions = f"""            <div class="actions">
              {web_btn or play_btn(a)}
              {play_btn(a, "btn btn-secondary") if web else ""}
            </div>"""
    hero_demo = f'<a class="btn btn-secondary" href="#demo">{ICON["video"]} Watch the demo</a>'
    first = a["shots"][0][0]
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["name"], "operatingSystem": "Android",
          "applicationCategory": "GameApplication" if "Word" in a["genre"] else "EducationalApplication",
          "description": a["summary"], "url": url, "installUrl": PLAY + a["pkg"],
          "image": f"{url}img/feature.webp", "screenshot": [f"{url}img/{f}.webp" for f, _ in a["shots"][:4]],
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD"},
          "author": {"@type": "Person", "name": "Kevin Boak", "url": f"{SITE}/"}, "publisher": {"@type": "Organization", "name": "JASKL", "url": f"{SITE}/"}}
    out = head(title, a["summary"], url, "../../", f"{url}img/feature.webp", app_vars(a), ld)
    out += nav("../../", [("#screenshots", "Screenshots", False), ("#demo", "Demo", True), ("#how-its-built", "How it's built", True), ("../../#apps", "All apps", False)])
    out += f"""
<main id="main">
  <section class="app-hero">
    <div class="wrap">
      <div>
        <p class="crumbs"><a href="../../">JASKL</a> / <a href="../../#apps">Android apps</a> / {e(a['name'])}</p>
        <div class="app-head">
          <img class="app-icon" src="img/icon.webp" alt="" width="88" height="88">
          <div>
            <h1>{e(a['name'])}</h1>
            <p class="app-tagline">{e(a['tagline'])}</p>
          </div>
        </div>
        <p class="lede">{e(a['lede'])}</p>
        <div class="actions">
          {play_btn(a)}
          {hero_demo}
          <a class="btn btn-secondary" href="#screenshots">{ICON['images']} Screenshots</a>
        </div>
        <ul class="chips" aria-label="About this app">{chips}</ul>
        <p class="status muted">Free to download, for Android phones.</p>
      </div>
      <div class="phone"><img src="img/{first}.webp" alt="{e(a['shots'][0][1])}" width="720" height="1600"></div>
    </div>
  </section>

  <section class="block" id="screenshots" aria-labelledby="shots-title">
    <div class="wrap">
      <div class="section-head">
        <div>
          <p class="kicker">Screenshots</p>
          <h2 id="shots-title">A look inside</h2>
        </div>
        <p class="shots-hint muted">Screens captured from the app running on Android, then the store art. Tap any one to see it full size, and scroll sideways for more.</p>
      </div>
      <ul class="shots">
{shots}
      </ul>
    </div>
  </section>

  <section class="block" id="demo" aria-labelledby="demo-title">
    <div class="wrap">
      <div class="demo">
        <div class="phone">
          <video src="demo.mp4" poster="img/demo-poster.webp" controls muted loop playsinline preload="none" data-autoplay aria-label="{e(a['name'])} demo video"></video>
        </div>
        <div class="demo-text">
          <p class="kicker">Demo</p>
          <h2 id="demo-title">{e(a['demo_title'])}</h2>
          <p class="muted">{e(a['demo_text'])}</p>
{demo_actions}
        </div>
      </div>
    </div>
  </section>

  <section class="block" id="features" aria-labelledby="features-title">
    <div class="wrap">
      <div class="section-head">
        <div>
          <p class="kicker">Features</p>
          <h2 id="features-title">What's in it</h2>
        </div>
      </div>
      <ul class="features">
{features}
      </ul>
    </div>
  </section>

  <section class="block" id="how-its-built" aria-labelledby="built-title">
    <div class="wrap">
      <div class="build">
        <div>
          <p class="kicker">How it's built</p>
          <h2 id="built-title">Under the hood</h2>
          <div class="notes muted">
{notes}
          </div>
        </div>
        <ul class="stack">
{stack}
        </ul>
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="more-title">
    <div class="wrap">
      <div class="section-head">
        <div>
          <p class="kicker">More from JASKL</p>
          <h2 id="more-title">Other apps</h2>
        </div>
        <a class="btn btn-secondary" href="../../#apps">All apps {ICON['arrow']}</a>
      </div>
      <ul class="others">
{other_links}
      </ul>
    </div>
  </section>
</main>

<dialog class="lightbox" id="lightbox" aria-label="Screenshot viewer">
  <div class="lightbox-inner">
    <span class="lb-count"></span>
    <button class="lb-btn lb-prev" type="button" aria-label="Previous screenshot"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
    <img alt="">
    <button class="lb-btn lb-next" type="button" aria-label="Next screenshot"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
    <button class="lb-btn lb-close" type="button" aria-label="Close"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    <span class="lb-cap"></span>
  </div>
</dialog>

"""
    out += footer("../../")
    return out


def sitemap():
    urls = [f"{SITE}/"] + [f"{SITE}/apps/{a['slug']}/" for a in APPS]
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>2026-12-14</lastmod></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'


def main():
    (ROOT / "index.html").write_text(home())
    for a in APPS:
        d = ROOT / "apps" / a["slug"]
        d.mkdir(parents=True, exist_ok=True)
        for f, _ in a["shots"]:
            assert (d / "img" / f"{f}.webp").exists(), f"missing {d}/img/{f}.webp"
        for f in ("img/icon.webp", "img/demo-poster.webp", "demo.mp4"):
            assert (d / f).exists(), f"missing {d}/{f}"
        (d / "index.html").write_text(app_page(a))
    (ROOT / "sitemap.xml").write_text(sitemap())
    print("built index.html,", ", ".join(f"apps/{a['slug']}/" for a in APPS), "and sitemap.xml")


if __name__ == "__main__":
    main()
