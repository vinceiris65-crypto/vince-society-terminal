# Theme Guide

Themes are JSON files stored at the repository root.

```json
{
  "name": "Matrix",
  "version": "1.0",
  "author": "Vince Society",
  "colors": {
    "primary": "green",
    "secondary": "black",
    "accent": "light_green"
  },
  "prompt": {
    "style": "cyber",
    "format": "{branding}-[{user}@{host}]-[{path}]"
  },
  "ascii": "matrix_logo",
  "effects": ["typing_animation", "scan_effect"],
  "banner": "Vince Society Terminal System"
}
```

Supported color names include `black`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white`, `gray`, and light variants such as `light_green`.

Prompt variables:

- `{branding}`
- `{user}`
- `{host}`
- `{path}`
