# Document Generation API (HTML, PDF & Word)

**Author:** Thai Ratanak  
A FastAPI application that validates invoice data with Pydantic v2 and generates downloadable documents in **HTML**, **PDF**, and **Word (.docx)** formats.

## Libraries Used
- **FastAPI** — Web framework with `APIRouter` and interactive Swagger UI (`/docs`)
- **Pydantic v2** — Request validation (`EmailStr`, `Field`, `@computed_field` for automatic totals)
- **Jinja2** — Renders HTML invoices from `app/templates/invoice.html`
- **WeasyPrint** — Converts rendered HTML/CSS into PDF files
- **docxtpl** — Generates Word (`.docx`) files from `app/templates/invoice.docx`

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd file-generator
   ```

2. **Create and activate a virtual environment (Python 3.12+ recommended):**
   ```bash
   python3 -m venv .venv
   # Linux / macOS:
   source .venv/bin/activate
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate the Word template (run once):**
   ```bash
   python create_docx_template.py
   ```
   *(Expected output: `Created Word template at app/templates/invoice.docx`)*

5. **Run the FastAPI server:**
   ```bash
   fastapi dev app/main.py
   ```
   *(Or using Uvicorn: `uvicorn app.main:app --reload`)*

6. **Open Swagger UI:**
   Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to test all endpoints interactively.

---

## Example Requests

### 1. Generate HTML (`POST /documents/html`)
Returns rendered HTML (`text/html`).
```bash
curl -X POST "http://127.0.0.1:8000/documents/html" \
  -H "Content-Type: application/json" \
  -d '{
    "invoice_number": "INV-2026-001",
    "issue_date": "2026-12-03",
    "client_name": "Thai Ratanak",
    "client_email": "ratanak@example.com",
    "tax_rate": 0.10,
    "items": [
      {
        "description": "FastAPI API Development",
        "quantity": 1,
        "unit_price": 500.00
      },
      {
        "description": "Cloud Deployment & CI/CD",
        "quantity": 2,
        "unit_price": 125.50
      }
    ]
  }'
```

### 2. Generate PDF (`POST /documents/pdf`)
Downloads a generated PDF file (`INV-2026-001.pdf`).
```bash
curl -X POST "http://127.0.0.1:8000/documents/pdf" \
  -H "Content-Type: application/json" \
  -o INV-2026-001.pdf \
  -d '{
    "invoice_number": "INV-2026-001",
    "issue_date": "2026-12-03",
    "client_name": "Thai Ratanak",
    "client_email": "ratanak@example.com",
    "tax_rate": 0.10,
    "items": [
      {
        "description": "FastAPI API Development",
        "quantity": 1,
        "unit_price": 500.00
      }
    ]
  }'
```

### 3. Generate Word Document (`POST /documents/docx`)
Downloads a generated Word file (`INV-2026-001.docx`).
```bash
curl -X POST "http://127.0.0.1:8000/documents/docx" \
  -H "Content-Type: application/json" \
  -o INV-2026-001.docx \
  -d '{
    "invoice_number": "INV-2026-001",
    "issue_date": "2026-12-03",
    "client_name": "Thai Ratanak",
    "client_email": "ratanak@example.com",
    "tax_rate": 0.10,
    "items": [
      {
        "description": "FastAPI API Development",
        "quantity": 1,
        "unit_price": 500.00
      }
    ]
  }'
```

### 4. Validation Error Example (`422 Unprocessable Entity`)
Sending an invalid email or `quantity <= 0` triggers automatic Pydantic validation:
```bash
curl -X POST "http://127.0.0.1:8000/documents/html" \
  -H "Content-Type: application/json" \
  -d '{
    "invoice_number": "INV-2026-001",
    "client_name": "Thai Ratanak",
    "client_email": "invalid-email",
    "items": [
      {
        "description": "Test Item",
        "quantity": -1,
        "unit_price": 10.00
      }
    ]
  }'
```

## Error Handling
- **`422 Unprocessable Entity`**: Invalid request payload (e.g., invalid `client_email`, `quantity <= 0`, empty `items`).
- **`404 Not Found`**: Missing template file (`invoice.html` or `invoice.docx`).
- **`500 Internal Server Error`**: Unexpected rendering or document conversion error.