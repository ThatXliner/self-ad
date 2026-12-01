# self-ad

A small, tracker-free ad unit that promotes my projects. It holds 30 projects with three ads each. Every ad is built around a real screenshot, photo or highlighted code block, in one of four layouts: `poster`, `stage`, `phone` and `code`. Each load picks one at random and animates it in when it scrolls into view (hook, product, button), up to three plays. The last frame is the static ad, which is also what visitors with reduced motion see. It sets no cookies, uses no storage and makes no third-party requests.

```html
<script src="https://bryanhu.com/self-ad/embed.js" data-size="300x250"
        referrerpolicy="no-referrer" async></script>
```

Options are `data-size`, `data-kind` (`game`, `tech`, or the finer `app` and `dev`), `data-project`, `data-exclude`, `data-rotate` (seconds). The [demo page](https://bryanhu.com/self-ad/) shows every ad and the plain-iframe snippet.

To add or edit ads, change `scripts/build_ads.py` and run `python3 scripts/build_ads.py`; it regenerates `ads.json` and checks every project has three ads with short headlines. Pictures live in `img/`. Fonts (Bricolage Grotesque, JetBrains Mono) and highlight.js are vendored under `fonts/` and `vendor/` so the ad never calls another server.

Deploy by pushing to GitHub with Pages serving the repository root. There is no build step.
