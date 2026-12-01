// No cookies, no storage, no third-party requests. Everything loads from this origin.
import hljs from "./vendor/hljs/core.min.js";
import python from "./vendor/hljs/languages/python.min.js";
import bash from "./vendor/hljs/languages/bash.min.js";
import javascript from "./vendor/hljs/languages/javascript.min.js";
import lisp from "./vendor/hljs/languages/lisp.min.js";

for (const [name, grammar] of Object.entries({ python, bash, javascript, lisp })) {
  hljs.registerLanguage(name, grammar);
}

const params = new URLSearchParams(location.search);
// "tech" is shorthand for everything that isn't a game.
const kinds = params.get("kind")?.split(",").filter(Boolean).flatMap((k) => (k === "tech" ? ["app", "dev"] : [k]));
const only = params.get("project")?.split(",").filter(Boolean);
const exclude = params.get("exclude")?.split(",").filter(Boolean) ?? [];
const rotateSeconds = Math.max(0, Number(params.get("rotate")) || 0);

const { by, projects } = await (await fetch("ads.json")).json();
const pool = projects
  .filter((p) => !kinds || kinds.includes(p.kind))
  .filter((p) => !only || only.includes(p.id))
  .filter((p) => !exclude.includes(p.id))
  .flatMap((project) => project.ads.map((ad, i) => ({ project, ad, key: `${project.id}/${i}` })))
  .filter((entry) => !params.has("ad") || entry.key === params.get("ad"))
  .filter((entry, _, all) => !isSkyscraper() || entry.ad.layout !== "stage" || all.every((e) => e.ad.layout === "stage"));

// A wide picture in a tall, narrow slot crops to a sliver, so skyscrapers pick other layouts.
function isSkyscraper() {
  return innerWidth <= 220 && innerHeight >= 300;
}

const root = document.getElementById("ad");
const projectCount = new Set(pool.map((e) => e.project)).size;
let previous;

function pick() {
  let next;
  do next = pool[Math.floor(Math.random() * pool.length)];
  while (pool.length > 1 && (projectCount > 1 ? next.project === previous?.project : next === previous));
  return (previous = next);
}

const SHORT_CTA = { game: "Play", app: "Open", dev: "Get it" };

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = text;
  return node;
}

function isLight(hex) {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.4;
}

function picture({ ad }) {
  const pic = el("div", "pic");
  if (ad.code) {
    const editor = el("div", "editor");
    const pre = el("pre");
    const code = el("code", "hljs");
    if (ad.code.lang === "plaintext") code.textContent = ad.code.text;
    else code.innerHTML = hljs.highlight(ad.code.text, { language: ad.code.lang, ignoreIllegals: true }).value;
    // A skyscraper is too narrow for whole lines, so code wraps there; keep "--flag" from splitting at its hyphens.
    if (isSkyscraper()) {
      const walker = document.createTreeWalker(code, NodeFilter.SHOW_TEXT);
      while (walker.nextNode()) walker.currentNode.nodeValue = walker.currentNode.nodeValue.replaceAll("-", "\u2011");
    }
    pre.append(code);
    editor.append(el("div", "file", ad.code.file), pre);
    pic.append(editor);
    return pic;
  }
  const img = el("img");
  img.src = ad.image;
  img.alt = "";
  img.decoding = "async";
  if (ad.fit === "contain") pic.classList.add("contain");
  if (ad.focus) img.style.objectPosition = ad.focus;
  if (ad.zoom) {
    img.style.transformOrigin = ad.focus ?? "50% 50%";
    img.style.scale = String(ad.zoom);
  }
  pic.append(img);
  return pic;
}

function render(entry) {
  const { project, ad } = entry;
  root.dataset.layout = ad.layout;
  root.dataset.ground = isLight(project.ground) ? "light" : "dark";
  root.dataset.accent = isLight(project.accent) ? "light" : "dark";
  root.href = project.url;
  root.style.setProperty("--ground", project.ground);
  root.style.setProperty("--accent", project.accent);
  root.setAttribute("aria-label", `${project.name}: ${ad.headline} ${project.what}. ${ad.cta}`);

  const copy = el("div", "copy");
  const headline = el("p", "headline");
  ad.headline.split(" ").forEach((word, i) => {
    if (i) headline.append(" ");
    headline.append(el("span", "w", word));
  });
  copy.append(headline, el("p", "what", project.what));

  const sign = el("div", "sign");
  sign.append(el("span", "brand", project.name), el("span", "disclosure", `Ad by ${by}`));
  const foot = el("div", "foot");
  const cta = el("span", "cta");
  cta.append(el("span", "cta-long", ad.cta), el("span", "cta-short", SHORT_CTA[project.kind]));
  foot.append(sign, cta);

  root.replaceChildren(picture(entry), copy, foot);
}

const EASE_OUT = "cubic-bezier(0.16, 1, 0.3, 1)";
const EASE_SWAP = "cubic-bezier(0.7, 0, 0.2, 1)";
const EASE_POP = "cubic-bezier(0.34, 1.56, 0.64, 1)";
const HOLD_MS = 7000;
const MAX_PLAYS = 3;
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
let running = [];

// Hook: the headline alone, large, word by word. Reveal: it settles into place as the
// product arrives. Punchline: the button. The last frame is the static ad.
function playIntro() {
  running.forEach((animation) => animation.cancel());
  running = [];
  const animate = (node, keyframes, options) => {
    if (node) running.push(node.animate(keyframes, { fill: "both", easing: EASE_OUT, ...options }));
  };
  const layout = root.dataset.layout;
  const banner = innerHeight <= 150;
  const headline = root.querySelector(".headline");
  const words = headline.querySelectorAll(".w");
  const img = root.querySelector(".pic img");

  const rects = [...words].map((word) => word.getBoundingClientRect());
  const left = Math.min(...rects.map((r) => r.left)), right = Math.max(...rects.map((r) => r.right));
  const top = Math.min(...rects.map((r) => r.top)), bottom = Math.max(...rects.map((r) => r.bottom));
  const box = { left, top, width: right - left, height: bottom - top };
  const scale = Math.max(1, Math.min((innerWidth * 0.86) / box.width, (innerHeight * 0.6) / box.height, 1.7));
  const dx = innerWidth / 2 - (box.left + box.width / 2);
  const dy = innerHeight / 2 - (box.top + box.height / 2);
  const own = headline.getBoundingClientRect();
  headline.style.transformOrigin = `${box.left + box.width / 2 - own.left}px ${box.top + box.height / 2 - own.top}px`;
  const hookPose = `translate(${dx}px, ${dy}px) scale(${scale})`;

  words.forEach((word, i) => animate(word, [{ opacity: 0, transform: "translateY(0.45em)" }, { opacity: 1, transform: "none" }], { duration: 340, delay: 150 + i * 110 }));
  const settle = 150 + words.length * 110 + Math.max(650, words.length * 200);
  animate(headline, [{ transform: hookPose }, { transform: "none" }], { duration: 700, delay: settle, easing: EASE_SWAP });

  const reveal = settle + 120;
  const pic = root.querySelector(".pic");
  if (layout === "poster" && !banner) {
    animate(pic, [{ filter: "brightness(0.3)" }, { filter: "none" }], { duration: 900, delay: reveal });
    animate(img, [{ transform: "scale(1.35)" }, { transform: "none" }], { duration: reveal + 1100 });
  } else if (layout === "phone" && !banner) {
    animate(pic, [{ transform: "translateY(105%)" }, { transform: "none" }], { duration: 850, delay: reveal, easing: "cubic-bezier(0.2, 1.2, 0.4, 1)" });
  } else if (layout === "code") {
    animate(pic, [{ opacity: 0, transform: "translateY(14px)" }, { opacity: 1, transform: "none" }], { duration: 450, delay: reveal });
    typeCode(animate, reveal + 300);
  } else {
    animate(pic, [{ transform: banner ? "translateX(-105%)" : "translateX(105%)" }, { transform: "none" }], { duration: 750, delay: reveal });
  }
  if (img) animate(img, [{ translate: "0 0" }, { translate: "-2% -1.5%" }], { duration: 9000, delay: reveal + 900, direction: "alternate", iterations: Infinity, easing: "ease-in-out", fill: "none" });

  animate(root.querySelector(".what"), [{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 450, delay: reveal + 350 });
  animate(root.querySelector(".sign"), [{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 450, delay: reveal + 450 });
  animate(root.querySelector(".cta"), [{ opacity: 0, transform: "scale(0.4)" }, { opacity: 1, transform: "none" }], { duration: 520, delay: reveal + 650, easing: EASE_POP });
  return reveal + 1200;
}

// Uncovers the code one rendered line at a time, like it is being typed out.
function typeCode(animate, delay) {
  const code = root.querySelector(".editor code");
  const editor = root.querySelector(".editor");
  const lineHeight = parseFloat(getComputedStyle(code).lineHeight);
  const lines = Math.max(1, Math.round(code.offsetHeight / lineHeight));
  const cover = el("div", "typing-cover");
  cover.style.top = `${code.offsetTop}px`;
  editor.append(cover);
  animate(cover, [{ transform: "translateY(0)" }, { transform: `translateY(${lines * lineHeight}px)` }], { duration: lines * 110, delay, easing: `steps(${lines}, end)` });
}

function fadeOut() {
  return Promise.all([...root.children].map((child) => child.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 260, fill: "forwards" }).finished));
}

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const visible = () => new Promise((resolve) => {
  if (!("IntersectionObserver" in window)) return resolve();
  const observer = new IntersectionObserver((entries) => {
    if (entries.some((entry) => entry.isIntersecting)) { observer.disconnect(); resolve(); }
  }, { threshold: 0.4 });
  observer.observe(root);
});
const idle = () => document.hidden || root.matches(":hover, :focus-visible");

async function run() {
  render(pick());
  if (reduceMotion) {
    if (rotateSeconds > 0 && pool.length > 1) setInterval(() => { if (!idle()) render(pick()); }, Math.max(5, rotateSeconds) * 1000);
    return;
  }
  await visible();
  for (let plays = 1; ; plays++) {
    const introMs = playIntro();
    await wait(Math.max(introMs + HOLD_MS, rotateSeconds * 1000));
    while (idle()) await wait(500);
    const rotate = rotateSeconds > 0 && pool.length > 1;
    if (!rotate && plays >= MAX_PLAYS) return;
    await fadeOut();
    if (rotate) render(pick());
    else render(previous);
  }
}

run();
