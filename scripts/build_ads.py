import json
from pathlib import Path
def P(id, name, kind, url, accent, ground, what, ads): return dict(id=id, name=name, kind=kind, url=url, accent=accent, ground=ground, what=what, ads=ads)
def poster(img, h, cta, focus=None): return {k:v for k,v in dict(layout="poster", image=f"img/{img}", headline=h, cta=cta, focus=focus).items() if v}
def stage(img, h, cta, focus=None, zoom=None, fit=None): return {k:v for k,v in dict(layout="stage", image=f"img/{img}", headline=h, cta=cta, focus=focus, zoom=zoom, fit=fit).items() if v}
def phone(img, h, cta): return dict(layout="phone", image=f"img/{img}", headline=h, cta=cta)
def code(lang, file, text, h, cta): return dict(layout="code", code=dict(lang=lang, file=file, text=text.strip("\n")), headline=h, cta=cta)

projects = [
P("youremagic","yourEmagic","game","https://youremagic.bryanhu.com/","#c084fc","#140d1f","A card battler you write yourself",[
  poster("youremagic.webp","Type a spell. Play it.","Play free","50% 30%"),
  phone("youremagic-phone.webp","Your words become cards.","Deal me in"),
  stage("youremagic.webp","Invent a dragon. Bet on it.","Play free","50% 22%",1.5)]),
P("jets","JETS.IO","game","https://jets.bryanhu.com/","#facc15","#1f6fd1","Pixel-art dogfights, one shared sky",[
  poster("jets.webp","One sky. Everyone's in it.","Take off","50% 40%"),
  phone("jets-phone.webp","Pick a jet. Find a fight.","Fly now"),
  stage("jets.webp","Pull the Cobra. They overshoot.","Play JETS.IO","50% 60%",1.8)]),
P("inkbout","INKBOUT","game","https://inkbout.bryanhu.com/","#e11d48","#efe9e1","A four-player stick-figure brawler",[
  poster("inkbout.webp","Stick figures. Real hits.","Fight","50% 35%"),
  phone("inkbout-phone.webp","Four players. One ledge.","Play INKBOUT"),
  stage("inkbout.webp","Bring friends or fight bots.","Play free","50% 30%",1.6)]),
P("zenkoverse","Zenkoverse: Pact","game","https://zenkoverse.bryanhu.com/","#f59e0b","#1a120c","A manga dojo where power has a price",[
  poster("zenkoverse.webp","A dojo at dusk.","Enter the dojo","60% 50%"),
  phone("zenkoverse-phone.webp","Give up power. Get stronger.","Play"),
  stage("zenkoverse.webp","Every Pact costs something.","Seal a Pact","10% 15%",2.2)]),
P("lights-out","Lights Out","game","https://lights-out.bryanhu.com/","#facc15","#000000","A game you play with your ears",[
  poster("lights-out-wide.webp","The screen stays black.","Put on headphones","20% 30%"),
  phone("lights-out-phone.webp","Find the door by echo.","Play Lights Out"),
  stage("lights-out-wide.webp","Headphones required.","Turn off the lights","15% 40%",2)]),
P("grindion","Grindion","game","https://grindion.bryanhu.com/","#a3e635","#120a26","A chain brawler on a shared board",[
  poster("grindion-banner.webp","Greed is a route.","Play the beta","50% 50%"),
  phone("grindion-phone.webp","Chain monsters. Cash out.","Play the beta"),
  stage("grindion.webp","Spend it all getting out.","Try Grindion")]),
P("sweepr","sweepr","game","https://sweepr.bryanhu.com/","#2563eb","#f4f4f2","Minesweeper, with battle royale",[
  stage("sweepr-brag.webp","Minesweeper, now with PvP.","Sweep"),
  phone("sweepr-phone.webp","Classic. Tactical. Blitz.","Play sweepr"),
  poster("sweepr.webp","Battle royale, but mines.","Play free","50% 30%")]),
P("chess2","Chess 2","game","https://thatxliner.github.io/chess2/","#b45309","#f1e4cc","Chess with a twist",[
  stage("chess2-fig1.webp","You know chess. Not this.","Make a move","50% 40%"),
  poster("chess2.webp","A twist on an old game.","Play Chess 2","50% 40%"),
  stage("chess2-fig2.webp","Your openings won't help.","Find out","40% 30%")]),
P("coredumped","coredumped","game","https://bryanhu.com/coredumped/","#22c55e","#050505","A roguelike in a real terminal",[
  stage("coredumped-logo.webp","Segfault into the dungeon.","Descend",fit="contain"),
  poster("coredumped.webp","A roguelike in a real terminal.","Play","30% 40%"),
  stage("coredumped.webp","Script the dungeon in Lisp.","Play coredumped","20% 30%",2)]),
P("nerdlens","NerdLens","app","https://bryanhu.com/NerdLens/","#ff6a3d","#120d1c","Your iPhone as a wired Mac display",[
  stage("nerdlens-wide.webp","A Mac display made of cardboard.","See how"),
  phone("nerdlens-phone.webp","No headset. No cloud.","Get NerdLens"),
  stage("nerdlens-wide.webp","Your desktop, escaped.","Learn more","82% 50%",1.45)]),
P("hologram","Hologram","app","https://bryanhu.com/hologram/","#4ade80","#07120c","Photo culling for macOS, no cloud",[
  stage("hologram-library.webp","Cull a shoot. Keep your files.","Get Hologram"),
  poster("hologram-loupe.webp","Thousands of frames. A few keys.","Try Hologram","45% 40%"),
  phone("hologram-phone.webp","RAW+JPEG, kept together.","Download")]),
P("easyvpn","easyVPN","app","https://bryanhu.com/easyVPN/","#ec5b36","#f3eee4","A private gateway on a Mac you own",[
  stage("easyvpn-og.webp","Set up once. Share one link.","Get easyVPN"),
  phone("easyvpn-phone.webp","Your Mac, their way out.","Set it up"),
  stage("easyvpn-og.webp","The open internet, from home.","Learn more","96% 50%",2.2)]),
P("cardcutter","Card Cutter","app","https://cardcutter.vercel.app/","#facc15","#0f3b3a","Debate evidence, formatted for you",[
  stage("cardcutter-brag.webp","One click. Citation done.","Try Card Cutter"),
  poster("cardcutter.webp","Cut cards, not corners.","Open Card Cutter","50% 20%"),
  stage("cardcutter-brag.webp","Debaters: stop fighting Word.","Try it free","40% 60%",1.8)]),
P("temppromax","temppromax","app","https://bryanhu.com/temppromax/","#fb923c","#0b0b10","Apple Silicon temperatures, no sudo",[
  code("bash","terminal","""
$ osx-cpu-temp
0.0°C
$ temppromax --high
53.6°C
""","Other tools say 0°C.","Download"),
  code("bash","terminal","""
$ temppromax --high
53.6°C
$ temppromax --average
51.4°C
""","One command. One number.","Get temppromax"),
  code("bash","terminal","""
$ whoami
me
$ temppromax --die --high
56.0°C
$ temppromax --die --low
54.7°C
""","No sudo. No daemon.","Download")]),
P("fadaig","FADAIG","app","https://github.com/ThatXliner/FADAIG","#22d3ee","#16301a","An Arduino that plays Word Hunt for you",[
  poster("fadaig-photo.webp","It won. I didn't play.","See how","50% 45%"),
  stage("fadaig.webp","A robot for your group chat.","View on GitHub"),
  stage("fadaig-photo.webp","144,600 points. Zero effort.","See the code","22% 15%",2.4)]),
P("videographer","VideoGrapher","app","https://github.com/ThatXliner/videographer","#58e6d9","#0a0e1c","Object tracking for physics labs",[
  stage("videographer-banner.webp","Turn motion into measurement.","View on GitHub"),
  poster("videographer-banner.webp","Film it. Track it. Export it.","See the code","78% 50%"),
  stage("videographer-banner.webp","Calibrated positions, not guesses.","Get it","75% 55%",2)]),
P("chinese-font","Literal Chinese Font","app","https://bryanhu.com/chinese-font/","#fde047","#5a52e0","A font that translates Chinese as you read",[
  stage("chinese-font-brag.webp","Read Chinese you can't read.","Try the font"),
  phone("chinese-font-phone.webp","火山 becomes volcano.","See it"),
  stage("chinese-font-brag.webp","Same text. Different font.","Download","50% 50%",1.7)]),
P("wuzursched","wuzursched","app","https://wuzursched.vercel.app","#e879f9","#1d2a22","Group scheduling with no accounts",[
  stage("wuzursched-dark.webp","Find a time. Skip the chat.","Make a room"),
  stage("wuzursched-light.webp","Drop in your times. Done.","Try wuzursched"),
  phone("wuzursched-phone.webp","No accounts. Just overlap.","Schedule")]),
P("ljv","ljv","app","https://thatxliner.github.io/ljv/","#facc15","#050505","Music drawn as Lissajous curves",[
  poster("ljv-sphere.webp","See what your song looks like.","Drop a song","65% 50%"),
  stage("ljv-sphere.webp","Sound, as geometry.","Open ljv","70% 50%",1.8),
  stage("ljv.webp","Left is x. Right is y.","Try it")]),
P("qbot","qbot","app","https://github.com/ThatXliner/qbot","#5865f2","#1e1f22","Quiz bowl practice inside Discord",[
  stage("qbot-brag.webp","Buzz in from Discord.","Add qbot"),
  poster("qbot-brag.webp","Quiz bowl, no proctor.","Get qbot","50% 60%"),
  stage("qbot-brag.webp","Buzzers, scoring, questions.","Practice now","50% 55%",1.7)]),
P("rust-but-lisp","rust-but-lisp","dev","https://github.com/ThatXliner/rust-but-lisp","#f2a65a","#0d0d0f","Rust, written in S-expressions",[
  stage("rust-but-lisp-brag.webp","Rust, in S-expressions.","Star it"),
  code("lisp","point.lisp","""
(struct Point
  (x f64)
  (y f64))

(fn main () ()
  (let p1 (raw_new Point (x 0.0) (y 0.0)))
  (let p2 (raw_new Point (x 3.0) (y 4.0)))
  (println! "Distance: {}" (. p1 distance (& p2))))
""","It compiles to real Rust.","See it on GitHub"),
  code("lisp","macros.lisp","""
(defmacro double (x)
  (quasiquote (+ (unquote x) (unquote x))))

;; (double 21) → (+ 21 21) → 21 + 21

(fn main () ()
  (let x 21)
  (println! "Double: {}" (double x)))
""","Yes, it has macros.","Why though")]),
P("aioudp","aioudp","dev","https://github.com/ThatXliner/aioudp","#ef4444","#ffffff","Async UDP for Python",[
  code("python","client.py","""
import aioudp

async def main():
    async with aioudp.connect("localhost", 9999) as connection:
        await connection.send(b"Hello world!")
        assert await connection.recv() == b"Hello world!"
""","UDP that reads like websockets.","Get aioudp"),
  code("python","server.py","""
async def handler(connection):
    async for message in connection:
        await connection.send(message)

async with aioudp.serve("localhost", 9999, handler):
    await stop  # Serve forever
""","An echo server, six lines.","Read the docs"),
  stage("aioudp-banner.webp","async/await for UDP.","pip install aioudp",fit="contain")]),
P("unmarkd","unmarkd","dev","https://github.com/ThatXliner/unmarkd","#0ea5e9","#ffffff","An HTML-to-Markdown converter",[
  code("python","example.py","""
import unmarkd
print(unmarkd.unmark("<b>I <i>love</i> markdown!</b>"))
# Output: **I *love* markdown!**
""","HTML in. Markdown out.","Get unmarkd"),
  stage("unmarkd-banner.svg","Markdown, reversed.","pip install unmarkd",fit="contain"),
  stage("unmarkd-correct.webp","~1,000 downloads a month.","View on GitHub")]),
P("idae","idae","dev","https://github.com/ThatXliner/idae","#f5b301","#ffffff","Run PEP 723 scripts with inline deps",[
  code("python","example.py","""
#!/usr/bin/env idae
# /// script
# requires-python = ">=3.11"
# dependencies = ["requests<3", "rich"]
# ///

import requests
from rich.pretty import pprint
""","Scripts that bring their own deps.","Get idae"),
  stage("idae-banner.svg","One file. Zero setup.","pip install idae",fit="contain"),
  code("bash","terminal","""
$ pip install idae
$ idae example.py
""","No venv to babysit.","View on GitHub")]),
P("git-worm","git-worm","dev","https://github.com/ThatXliner/git-worm","#34d399","#ffffff","A git worktree manager",[
  stage("git-worm-help.webp","Worktrees without path math.","Get git-worm","30% 30%"),
  code("bash","terminal","""
# Create a new worktree (copies .env, .venv, etc.)
git worm new feat-login

git worm list
git worm switch feat-login
git worm rm feat-login
""","Copies your .env for you.","pip install git-worm"),
  stage("git-worm-banner.svg","A better worktree manager.","Try it",fit="contain")]),
P("xclif","xclif","dev","https://github.com/ThatXliner/xclif","#2dd4bf","#ffffff","File-based routing for Python CLIs",[
  code("plaintext","myapp/","""
routes/
├── __init__.py       →  myapp
├── greet.py          →  myapp greet
└── server/
    ├── start.py      →  myapp server start
    └── stop.py       →  myapp server stop
""","Your folders are your CLI.","Get xclif"),
  code("python","routes/greet.py","""
from xclif import command

@command()
def _(name: str, template: str = "Hello, {}!") -> None:
    \"\"\"Greet someone by name.\"\"\"
    print(template.format(name))
""","One file per command.","pip install xclif"),
  stage("xclif-banner.svg","Routing, but for CLIs.","View on GitHub",fit="contain")]),
P("patchwork-cli","patchwork","dev","https://github.com/ThatXliner/patchwork-cli","#f97316","#f4efe4","AST-native refactoring for agents",[
  stage("patchwork-brag.webp","Match code by structure.","Get patchwork"),
  code("bash","terminal","""
# Rename a method across files without false positives
patchwork replace -i -p 'getOldData($a)' -r 'getData($a)' src/**/*.java

# Match by structure, not regex
patchwork find -p 'return null;' src/
""","Refactors without regex.","cargo install patchwork-cli"),
  code("bash","terminal","""
# Reorder arguments in every two-argument call
patchwork replace -i -p '$f($a, $b)' -r '$f($b, $a)' src/*.py
""","Built for agents to drive.","View on GitHub")]),
P("gah","gah","dev","https://github.com/ThatXliner/gah","#3fb950","#0d1117","Non-interactive hunk staging",[
  stage("gah-wordmark.svg","git add -p, for agents.","cargo install gah",fit="contain"),
  code("bash","terminal","""
# Show hunks with indices
gah preview src/main.rs

gah add src/main.rs --hunks 1,3,5
""","Stage hunks 1, 3 and 5. Done.","Get gah"),
  code("bash","terminal","""
gah add src/main.rs --anchor Apparent
gah add src/main.rs --grep "TODO"
""","Stage by anchor or by grep.","View on GitHub")]),
P("ztractor","ztractor","dev","https://github.com/ThatXliner/ztractor","#a78bfa","#0e0b16","Zotero's translators, outside Zotero",[
  code("javascript","index.js","""
import { extractMetadata } from 'ztractor';

const result = await extractMetadata({
  url: 'https://example.org/article',
  html,
  network: 'deny',
});
console.log(result.items);
""","Any page in. A citation out.","Get ztractor"),
  code("bash","terminal","""
npm install ztractor
""","Zotero's scrapers, anywhere.","npm i ztractor"),
  code("javascript","index.js","""
if (result.success) {
  console.log(result.items);
} else {
  console.error(result.diagnostics);
}
""","Citations from any URL.","View on GitHub")]),
P("claude-plugins","claude-plugins","dev","https://github.com/ThatXliner/claude-plugins","#d97757","#141413","My Claude Code plugin marketplace",[
  code("bash","claude","""
/plugin marketplace add ThatXliner/claude-plugins
/plugin install patchwork
""","Add once. Install by name.","Add the marketplace"),
  code("bash","terminal","""
claude plugin install xtras
""","The skills I actually use.","Get xtras"),
  code("bash","claude","""
/plugin marketplace add ThatXliner/claude-plugins
""","More Claude Code, one line.","Browse plugins")]),
]
for p in projects:
    assert len(p["ads"])==3, p["id"]
    for a in p["ads"]: assert len(a["headline"])<=34, a["headline"]
json.dump(dict(by="Bryan Hu", projects=projects), open(Path(__file__).resolve().parent.parent / "ads.json", "w"), ensure_ascii=False, indent=1)
print(len(projects), sum(len(p["ads"]) for p in projects))
