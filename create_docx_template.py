from pathlib import Path
from docx import Document

output_path = Path("app/templates/invoice.docx")
output_path.parent.mkdir(parents=True, exist_ok=True)

doc = Document()
doc.add_heading("INVOICE", level=0)

doc.add_paragraph("Invoice #: {{ invoice_number }}")
doc.add_paragraph("Date: {{ issue_date }}")
doc.add_paragraph("Billed To: {{ client_name }} ({{ client_email }})")

# ដាក់ 4 rows: Header, Loop Start, Data, Loop End
table = doc.add_table(rows=4, cols=4)
table.style = "Table Grid"

headers = ["Description", "Qty", "Unit Price", "Total"]
for idx, text in enumerate(headers):
    table.rows[0].cells[idx].text = text

# Row 1: បើក loop
table.rows[1].cells[0].text = "{%tr for item in items %}"

# Row 2: ដាក់ទិន្នន័យ
table.rows[2].cells[0].text = "{{ item.description }}"
table.rows[2].cells[1].text = "{{ item.quantity }}"
table.rows[2].cells[2].text = "${{ item.unit_price }}"
table.rows[2].cells[3].text = "${{ item.line_total }}"

# Row 3: បិទ loop
table.rows[3].cells[0].text = "{%tr endfor %}"

doc.add_paragraph("")
doc.add_paragraph("Subtotal: ${{ subtotal }}")
doc.add_paragraph("Tax: ${{ tax_amount }}")
p = doc.add_paragraph()
p.add_run("Total: ${{ total }}").bold = True

doc.save(output_path)
print(f"Created Word template at {output_path}")