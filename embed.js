// <script src=".../embed.js" data-size="300x250" data-kind="game,app" data-rotate="30" async></script>
// Replaces itself with a sandboxed iframe. Sends no referrer, sets no cookies.
(() => {
  const script = document.currentScript;
  if (!script) return;
  const { size = "300x250", kind, project, exclude, rotate } = script.dataset;
  const [width, height] = size.split("x");

  const src = new URL("ad.html", script.src);
  for (const [key, value] of Object.entries({ kind, project, exclude, rotate })) {
    if (value) src.searchParams.set(key, value);
  }

  const frame = document.createElement("iframe");
  frame.src = src.href;
  frame.title = "Ad: a project by Bryan Hu";
  frame.width = width;
  frame.height = height;
  frame.loading = "lazy";
  frame.referrerPolicy = "no-referrer";
  frame.setAttribute("sandbox", "allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox");
  frame.style.cssText = "border:0;max-width:100%;color-scheme:normal;background:transparent";
  script.replaceWith(frame);
})();
