---
title: Describe your template data
description: Use JSON Schema and GDD types so control software builds the right input form for your graphic.
nav: Describe your template data
section: Guides
order: 3
---

# Describe your template data

The `schema` field of an OGraf manifest describes the data your graphic accepts. It is a subset of JSON Schema with **GDD types** (Graphics Data Definition) on top. Control software, including Neurix Live, reads it to build the input form an operator fills in.

## Basic fields

```json
"schema": {
  "type": "object",
  "properties": {
    "name":  { "type": "string",  "title": "Name",  "default": "Emily Carter" },
    "score": { "type": "integer", "title": "Score", "minimum": 0, "default": 0 },
    "live":  { "type": "boolean", "title": "Show LIVE tag", "default": true }
  },
  "required": ["name"]
}
```

Always set a `title` (the label the operator sees) and a sensible `default`.

## GDD types

Add `gddType` to give control software a better input. If it does not understand the type, it falls back to a plain field.

| `gddType` | Base type | Input it gives | Extra rule |
|---|---|---|---|
| `single-line` | string | One-line text box | |
| `multi-line` | string | Text area | |
| `color-rrggbb` | string | Color picker | Requires `"pattern": "^#[0-9a-f]{6}$"` |
| `select` | string, number or integer | Drop-down | Requires `enum` and `gddOptions.labels` |
| `percentage` | number | Percentage slider | |
| `duration-ms` | integer | Duration input | |
| `file-path/image-path` | string | Image picker | Optional `gddOptions.extensions` |

### Color

```json
"accentColor": {
  "type": "string",
  "gddType": "color-rrggbb",
  "pattern": "^#[0-9a-f]{6}$",
  "title": "Accent color",
  "default": "#0088fc"
}
```

The `pattern` is required by the OGraf schema. Without it, validation fails.

### Select

```json
"clockDirection": {
  "type": "string",
  "gddType": "select",
  "enum": ["down", "up"],
  "gddOptions": { "labels": { "down": "Count down", "up": "Count up" } },
  "title": "Clock direction",
  "default": "down"
}
```

### Lists

Arrays of strings or objects work well for tickers and polls:

```json
"options": {
  "type": "array",
  "title": "Answers",
  "maxItems": 5,
  "items": {
    "type": "object",
    "properties": {
      "label": { "type": "string", "gddType": "single-line", "title": "Answer" },
      "votes": { "type": "integer", "title": "Votes", "minimum": 0 }
    },
    "required": ["label", "votes"]
  }
}
```

## Custom actions

Actions beyond play, update and stop go in `customActions`. Each one can have its own schema for its payload, or `null` if it takes none.

```json
"customActions": [
  { "id": "startClock", "name": "Start clock", "schema": null },
  {
    "id": "setClock",
    "name": "Set clock",
    "schema": {
      "type": "object",
      "properties": { "time": { "type": "string", "title": "Time (m:ss)", "pattern": "^\\d{1,3}:[0-5]\\d$" } },
      "required": ["time"]
    }
  }
]
```

## Validate it

Run the manifest against the official schemas before you ship. The [NeurixOne OGraf templates](https://github.com/neurixone/ograf-templates) repository includes a validator (`npm run validate`) that uses the EBU schemas. See [Test your graphic](testing.html).
