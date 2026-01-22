from io import BytesIO

from django.conf import settings
from django.template.loader import render_to_string
from weasyprint import CSS, HTML


def _page_css(paper):
    width_mm = 58 if paper == '58' else 80
    max_width = 52 if paper == '58' else 72
    return f"""
    @page {{
        size: {width_mm}mm auto;
        margin: 6mm;
    }}
    .invoice-box {{
        max-width: {max_width}mm;
        margin: 0 auto;
    }}
    """


def build_invoice_pdf(invoice, business_profile, paper='80'):
    buffer = BytesIO()
    html = render_to_string(
        'invoices/invoice.html',
        {
            'invoice': invoice,
            'business_profile': business_profile,
            'paper': paper,
        },
    )
    HTML(string=html, base_url=str(settings.BASE_DIR)).write_pdf(
        buffer,
        stylesheets=[CSS(string=_page_css(paper))],
    )
    buffer.seek(0)
    return buffer
