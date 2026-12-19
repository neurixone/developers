---
title: Test your graphic
description: Validate the manifest against the EBU schemas and run the graphic through its full lifecycle in a real browser.
nav: Test your graphic
section: Guides
order: 4
---

# Test your graphic

A graphic that works in your browser can still fail on air. Two checks catch most problems before they reach a renderer.

## 1. Validate the manifest

Every manifest must pass the official EBU OGraf v1 JSON schemas. The [NeurixOne OGraf templates](https://github.com/neurixone/ograf-templates) repository includes a validator you can reuse:

```bash
git clone https://github.com/neurixone/ograf-templates.git
cd ograf-templates
npm install
# Put your graphic folder inside graphics/, then:
npm run sync
npm run validate
```

It checks every `*.ograf.json` file against the schemas and confirms that the `main` file and every thumbnail exist.

Common failures:

| Message | Fix |
|---|---|
| `must have required property 'pattern'` | Add `"pattern": "^#[0-9a-f]{6}$"` to every `color-rrggbb` field |
| `must have required property 'main'` | Add `"main": "graphic.mjs"` |
| `main file not found` | Check the file name and folder |

## 2. Run the lifecycle

`npm test` opens every graphic in Chromium and runs the sequence a renderer uses:

1. `load()` with the default data
2. `playAction()`: expects `currentStep: 0`
3. `updateAction()`, with and without animation
4. each custom action in the manifest, plus an unknown one that must return `404`
5. a stop and a play sent back to back, to prove interrupted actions are handled
6. `playAction()` again: a one-step graphic must animate off and return `currentStep: undefined`
7. `stopAction()` and `dispose()`

Any browser error or a status outside 200 to 299 fails the run.

## 3. Look at it on a real background

`npm run preview` opens a preview page with a studio backdrop and a transparent checkerboard. Check:

- text stays inside the title-safe area (about 10% in from each edge) at 1920x1080
- long names and headlines shrink or truncate instead of overflowing
- the graphic reads clearly on both bright and dark video

## 4. Add it to CI

The templates repository runs both checks on every pull request with GitHub Actions. Copy [`.github/workflows/ci.yml`](https://github.com/neurixone/ograf-templates/blob/main/.github/workflows/ci.yml) to do the same in your own repository.
