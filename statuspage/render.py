# Render the status page HTML.
from statuspage.checks import check_all

TEMPLATE = "<html><body>" + "{rows}" + "</body></html>"


def render_status() -> str:
    # Render a tiny HTML status table.
    rows = "".join(
        f"<tr><td>{name}</td><td>{'OK' if ok else 'DOWN'}</td></tr>"
        for name, ok in check_all().items()
    )
    return TEMPLATE.format(rows=rows)
