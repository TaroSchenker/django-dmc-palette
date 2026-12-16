# django-dmc-palette

Reusable offline Django application providing:

- **Form & model validators** for 454 community approximate DMC floss codes (`validate_dmc_code`), `#RRGGBB` hex colors (`validate_hex_color`), and cross-stitch Aida/evenweave/linen fabric counts (`validate_fabric_count`).
- **Pure-Python CIELAB (D65) / CIEDE2000 & CIE76** perceptual nearest-floss matching and cross-stitch fabric cut-size & skein estimation.
- **Zero-credit-link template tags** (`dmc_swatch`, `dmc_nearest_floss`, `fabric_size_card`) that render self-contained HTML with zero external links, zero network calls, and zero tracking scripts.

Companion open-source package to [Stitchpaper](https://stitchpaper.com/) ([DMC Color Chart](https://stitchpaper.com/dmc-color-chart/) · [Cross Stitch Fabric Calculator](https://stitchpaper.com/cross-stitch-fabric-calculator/)).

> **Attribution & Independence Notice:** The bundled 454-color table consists of **community-sourced approximate RGB references** derived from `PaulMakesStuff/Python_Cross_Stitch` under the MIT License (`Copyright (c) 2018 Paul Makes Stuff`, preserved verbatim in `THIRD-PARTY-NOTICES.txt` and `NOTICE`). Independent software; not affiliated with, endorsed by, or calibrated by DMC. Verify shades against physical thread before stitching.

## Installation & Setup

```python
INSTALLED_APPS = [
    ...,
    "django_dmc_palette",
]
```

## Template Tags (Zero External Links)

```django
{% load dmc_palette_tags %}
{% dmc_swatch "336" %}
{% dmc_nearest_floss "#22407a" limit=3 %}
{% fabric_size_card width=100 height=120 count=14 over=1 margin=3 unit="in" %}
```
