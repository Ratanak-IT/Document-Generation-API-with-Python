from io import BytesIO
from pathlib import Path
from docxtpl import DocxTemplate
from jinja2 import Environment, FileSystemLoader, TemplateNotFound, select_autoescape
from weasyprint import HTML

from app.schemas.document import InvoiceRequest

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

jinja_env = Environment(
    loader=FileSystemLoader(TEMPLATES_DIR),
    autoescape=select_autoescape(["html", "xml"]),
)


def render_invoice_html(data: InvoiceRequest) -> str:
    try:
        template = jinja_env.get_template("invoice.html")
    except TemplateNotFound as exc:
        raise FileNotFoundError("HTML template 'invoice.html' not found.") from exc

    return template.render(**data.model_dump())


def render_invoice_pdf(data: InvoiceRequest) -> bytes:
    html_content = render_invoice_html(data)
    return HTML(string=html_content).write_pdf()


def render_invoice_docx(data: InvoiceRequest) -> bytes:
    template_path = TEMPLATES_DIR / "invoice.docx"
    if not template_path.exists():
        raise FileNotFoundError("Word template 'invoice.docx' not found.")

    doc = DocxTemplate(template_path)
    doc.render(data.model_dump(mode="json"))

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.getvalue()