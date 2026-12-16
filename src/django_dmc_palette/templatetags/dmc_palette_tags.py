"""Zero-credit-link Django template tags for DMC color swatches and cross-stitch fabric cards."""

from django import template
from django.utils.html import escape, format_html, format_html_join

from ..fabric import calculate_fabric_size
from ..palette import get_color, nearest_colors

register = template.Library()


@register.simple_tag
def dmc_swatch(code: str):
    """Render a self-contained swatch badge for a community DMC code (zero external links)."""
    entry = get_color(str(code))
    if entry is None:
        return format_html(
            '<span class="dmc-swatch dmc-swatch--missing">Unknown DMC code: {}</span>',
            escape(code),
        )
    return format_html(
        '<span class="dmc-swatch" data-dmc-code="{code}" data-dmc-hex="{hex}">'
        '<span class="dmc-swatch__chip" style="display:inline-block;width:12px;height:12px;border-radius:2px;background:{hex};border:1px solid #cbd5e1;vertical-align:middle;margin-right:6px;"></span>'
        '<strong>DMC {code}</strong> {name} ({hex})'
        "</span>",
        code=entry.code,
        name=entry.name,
        hex=entry.hex,
    )


@register.simple_tag
def dmc_nearest_floss(hex_color: str, limit: int = 3, metric: str = "ciede2000"):
    """Render nearest community DMC shades as an offline HTML list (zero external links)."""
    matches = nearest_colors(str(hex_color), limit=int(limit), metric=str(metric))
    items = format_html_join(
        "",
        '<li data-dmc-code="{code}">'
        '<span style="display:inline-block;width:12px;height:12px;border-radius:2px;background:{hex};border:1px solid #cbd5e1;vertical-align:middle;margin-right:6px;"></span>'
        "<strong>DMC {code}</strong> {name} ({hex}) &mdash; &Delta;E {de}"
        "</li>",
        (
            {
                "code": m.code,
                "name": m.name,
                "hex": m.hex,
                "de": f"{m.delta_e:.2f}",
            }
            for m in matches
        ),
    )
    return format_html(
        '<div class="dmc-nearest-list" data-metric="{metric}">'
        "<ul>{items}</ul>"
        '<p class="dmc-notice"><small>Community-sourced approximate RGB references (MIT, Paul Makes Stuff). Independent; not affiliated with DMC.</small></p>'
        "</div>",
        metric=metric,
        items=items,
    )


@register.simple_tag
def fabric_size_card(
    width: int = 100,
    height: int = 120,
    count: float = 14,
    over: int = 1,
    margin: float = 3.0,
    unit: str = "in",
    strands: int = 2,
    price_per_skein=None,
):
    """Render a cross-stitch fabric size and floss summary card (zero external links)."""
    fab = calculate_fabric_size(
        width_stitches=int(width),
        height_stitches=int(height),
        fabric_count=float(count),
        over_threads=int(over),
        margin=float(margin),
        margin_unit=str(unit),
        strands=int(strands),
        price_per_skein=None if price_per_skein is None else float(price_per_skein),
    )
    cost_row = (
        format_html(
            "<dt>Estimated floss cost</dt><dd>{cost} (at caller-supplied {unit_price}/skein)</dd>",
            cost=f"{fab.estimated_cost:.2f}",
            unit_price=f"{fab.price_per_skein:.2f}",
        )
        if fab.estimated_cost is not None
        else ""
    )
    return format_html(
        '<div class="dmc-fabric-card">'
        "<dl>"
        "<dt>Finished design</dt><dd>{dw_in} &times; {dh_in} in ({dw_cm} &times; {dh_cm} cm)</dd>"
        "<dt>Cut fabric</dt><dd>{cw_in} &times; {ch_in} in ({cw_cm} &times; {ch_cm} cm)</dd>"
        "<dt>Density</dt><dd>{spi} stitches/in ({total} stitches)</dd>"
        "<dt>Floss estimate</dt><dd>{skeins} skeins ({meters} m, {strands} strands)</dd>"
        "{cost_row}"
        "</dl>"
        "</div>",
        dw_in=f"{fab.design_width_in:.1f}",
        dh_in=f"{fab.design_height_in:.1f}",
        dw_cm=f"{fab.design_width_cm:.1f}",
        dh_cm=f"{fab.design_height_cm:.1f}",
        cw_in=f"{fab.cut_width_in:.1f}",
        ch_in=f"{fab.cut_height_in:.1f}",
        cw_cm=f"{fab.cut_width_cm:.1f}",
        ch_cm=f"{fab.cut_height_cm:.1f}",
        spi=f"{fab.stitches_per_inch:g}",
        total=f"{fab.total_stitches:,}",
        skeins=fab.skeins,
        meters=f"{fab.floss_meters:.1f}",
        strands=strands,
        cost_row=cost_row,
    )
