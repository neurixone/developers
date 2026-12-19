---
title: Build your first OGraf graphic
description: Create a lower third that runs in any EBU OGraf renderer, step by step.
nav: Build your first graphic
section: Guides
order: 2
---

# Build your first OGraf graphic

An OGraf graphic is a folder with two files: a **manifest** that describes the graphic, and a **JavaScript module** that draws it. In this guide you build a simple lower third that animates on, updates on air and animates off.

## 1. Create the folder

```
my-lower-third/
  my-lower-third.ograf.json
  graphic.mjs
```

The manifest file name must end in `.ograf.json`.

## 2. Write the manifest

```json
{
  "$schema": "https://ograf.ebu.io/v1/specification/json-schemas/graphics/schema.json",
  "id": "com.example.my-lower-third",
  "version": "1.0.0",
  "name": "My Lower Third",
  "main": "graphic.mjs",
  "supportsRealTime": true,
  "supportsNonRealTime": false,
  "stepCount": 1,
  "schema": {
    "type": "object",
    "properties": {
      "name": { "type": "string", "gddType": "single-line", "title": "Name", "default": "Emily Carter" },
      "title": { "type": "string", "gddType": "single-line", "title": "Title", "default": "Reporter" }
    }
  }
}
```

| Field | Why it matters |
|---|---|
| `id` | A unique id. Reverse domain names keep it unique. |
| `main` | The module that exports the graphic. |
| `supportsRealTime` | `true` for live playout. |
| `stepCount` | `1` means one step: the first play animates on, the next play animates off. |
| `schema` | Describes the data fields, so control software can build the input form for you. See [Describe your template data](template-data.html). |

## 3. Write the graphic

The module default-exports a class that extends `HTMLElement`. The renderer calls `load()` first, then the action methods.

```js
export default class MyLowerThird extends HTMLElement {
  async load({ data }) {
    this.attachShadow({ mode: "open" }).innerHTML = `
      <style>
        .box { position: absolute; left: 7%; bottom: 14%; padding: 0.6em 1.2em;
               font: 700 4vh system-ui; color: #fff; background: #0d2c4f;
               transform: translateX(-120%); }
        .title { font-weight: 500; font-size: 0.6em; opacity: 0.8; }
      </style>
      <div class="box"><div class="name"></div><div class="title"></div></div>`;
    this.box = this.shadowRoot.querySelector(".box");
    this.render(data || {});
  }

  render(data) {
    if (data.name !== undefined) this.shadowRoot.querySelector(".name").textContent = data.name;
    if (data.title !== undefined) this.shadowRoot.querySelector(".title").textContent = data.title;
  }

  async playAction({ skipAnimation } = {}) {
    if (this.visible) return this.stopAction({ skipAnimation });
    this.visible = true;
    await this.move("translateX(0)", skipAnimation);
    return { statusCode: 200, currentStep: 0 };
  }

  async stopAction({ skipAnimation } = {}) {
    this.visible = false;
    await this.move("translateX(-120%)", skipAnimation);
    return { statusCode: 200, currentStep: undefined };
  }

  async updateAction({ data }) {
    this.render(data || {});
    return { statusCode: 200 };
  }

  async customAction() {
    return { statusCode: 404 };
  }

  async dispose() {
    this.shadowRoot.innerHTML = "";
    return { statusCode: 200 };
  }

  move(transform, skip) {
    const anim = this.box.animate([{ transform }], { duration: skip ? 0 : 600, easing: "cubic-bezier(0.16, 1, 0.3, 1)", fill: "forwards" });
    return anim.finished;
  }
}
```

## 4. Rules that keep it working everywhere

- **Do not draw before `load()`.** Build the DOM inside `load()` and resolve its promise only when the graphic is ready.
- **Never ignore an action.** If a play arrives while a stop is still animating, handle it. Interrupting the running animation is fine.
- **Keep everything in the folder.** Fonts, images and scripts should load from the folder with paths relative to the module, so the graphic works with no internet on air.
- **Return a status.** Every action returns `{ statusCode: 200 }` on success. Unknown custom actions return `404`.

## 5. Test it

Copy the folder into any OGraf renderer, or use the preview page and test runner from the [NeurixOne OGraf templates](https://github.com/neurixone/ograf-templates). See [Test your graphic](testing.html).

## Next

- [Describe your template data](template-data.html)
- Start from a finished template: [neurixone/ograf-templates](https://github.com/neurixone/ograf-templates)
- Read the full [EBU OGraf specification](https://ograf.ebu.io)
