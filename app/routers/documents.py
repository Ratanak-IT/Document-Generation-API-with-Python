from fastapi import APIRouter, HTTPException, Response, status
from fastapi.responses import HTMLResponse

from app.schemas.document import InvoiceRequest
from app.services.generator import (
    render_invoice_docx,
    render_invoice_html,
    render_invoice_pdf,
)

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post(
    "/html",
    response_class=HTMLResponse,
    status_code=status.HTTP_200_OK,
    summary="Render an invoice as HTML",
)
def generate_html(payload: InvoiceRequest) -> HTMLResponse:
    try:
        html_content = render_invoice_html(payload)
        return HTMLResponse(content=html_content, status_code=status.HTTP_200_OK)
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to render HTML: {exc}",
        ) from exc


@router.post(
    "/pdf",
    status_code=status.HTTP_200_OK,
    summary="Generate a downloadable PDF invoice",
    responses={200: {"content": {"application/pdf": {}}}},
)
def generate_pdf(payload: InvoiceRequest) -> Response:
    try:
        pdf_bytes = render_invoice_pdf(payload)
        filename = f"{payload.invoice_number}.pdf"
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate PDF: {exc}",
        ) from exc


@router.post(
    "/docx",
    status_code=status.HTTP_200_OK,
    summary="Generate a downloadable Word (.docx) invoice",
    responses={
        200: {
            "content": {
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document": {}
            }
        }
    },
)
def generate_docx(payload: InvoiceRequest) -> Response:
    try:
        docx_bytes = render_invoice_docx(payload)
        filename = f"{payload.invoice_number}.docx"
        return Response(
            content=docx_bytes,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )
    except FileNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate Word document: {exc}",
        ) from exc