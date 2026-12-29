# Capture workflows as annotated guides

Use this when a browser, desktop, phone, or app workflow should become a tutorial, Facebook carousel, YouTube walkthrough asset, onboarding guide, or project documentation.

## Route

- Start shell work with `export PATH="$HOME/workspace/tools/bin:$PATH"`.
- Do not install the upstream Mimik extension by default. Its Chrome/Firefox builds request broad site access (`<all_urls>`) and its desktop Linux app needs an X11 session; Muse already has browser, screenshot, and live-operation routes.
- Capture only the screenshots that change the user's understanding. One meaningful action per step; merge rapid or nearby clicks.
- For each step record a short title, one-sentence description, screenshot path, optional `focus` box, and optional `redact` boxes.
- Boxes may be normalized `0..1` coordinates or pixels: `[x0, y0, x1, y1]`.
- Build with:

```bash
guidecap spec.json --out guide-output --video --gif
```

Outputs are `guide.md`, `guide.html`, `guide.json`, annotated PNGs, and optional MP4/GIF. Everything is local; no account, upload, telemetry, or AI API is used.

## Privacy

- Inspect every screenshot before export. Redact email addresses, names, account IDs, tokens, notifications, location, and unrelated private content.
- Blur is a presentation aid, not a guarantee. Prefer cropping or retaking a clean screenshot when sensitive data is central.
- `guidecap` re-encodes screenshots as PNG, dropping source metadata, but visible pixels remain the user's responsibility to review.
- Never capture passwords, verification codes, payment details, or Secure Vault entry screens for a guide.

## Content fit

- Good: software/web tutorials, setup guides, feature walkthroughs, Facebook step carousels, YouTube B-roll or chapters, README documentation.
- Weak: analysing an existing video, choosing illustration frames, writing a breakdown, or editing a vertical entertainment video. Use the content/video workflow for those; use `guidecap` only for the tutorial segment.
- For Facebook/YouTube, rewrite step descriptions as audience-facing narration. Do not publish raw rule-based labels such as “Click Continue” without context.

## Provenance

Concept adapted from [westpoint-io/mimik](https://github.com/westpoint-io/mimik), MIT licensed, evaluated at commit `38a2756d03bdc77464bc328d70f27725241bf675` on 2026-12-29. Muse's `guidecap` is an original small implementation; no upstream source or binary is vendored.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

## Alternatives for better results

- If the user wants to record their own clicks interactively, Mimik itself is the better tool on their device.
- If a guide needs voice-over, generate narration separately and mux it with the MP4; do not add an API key to `guidecap` just for that.
