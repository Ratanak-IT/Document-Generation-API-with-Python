from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field


class InvoiceItem(BaseModel):
    description: str = Field(..., min_length=1, examples=["FastAPI Backend Setup"])
    quantity: int = Field(..., gt=0, examples=[2])
    unit_price: Decimal = Field(..., gt=0, decimal_places=2, examples=[150.00])

    @computed_field
    @property
    def line_total(self) -> Decimal:
        return (self.quantity * self.unit_price).quantize(Decimal("0.01"))


class InvoiceRequest(BaseModel):
    invoice_number: str = Field(..., examples=["INV-2026-001"])
    issue_date: date = Field(default_factory=date.today)
    client_name: str = Field(..., min_length=1, examples=["Thai Ratanak"])
    client_email: EmailStr = Field(..., examples=["ratanak@example.com"])
    items: list[InvoiceItem] = Field(..., min_length=1)
    tax_rate: Decimal = Field(default=Decimal("0.10"), ge=0, le=1, examples=[0.10])

    @computed_field
    @property
    def subtotal(self) -> Decimal:
        return sum((item.line_total for item in self.items), Decimal("0.00")).quantize(
            Decimal("0.01")
        )

    @computed_field
    @property
    def tax_amount(self) -> Decimal:
        return (self.subtotal * self.tax_rate).quantize(Decimal("0.01"))

    @computed_field
    @property
    def total(self) -> Decimal:
        return (self.subtotal + self.tax_amount).quantize(Decimal("0.01"))

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "invoice_number": "INV-2026-001",
                "issue_date": "2026-12-02",
                "client_name": "Thai Ratanak",
                "client_email": "ratanak@example.com",
                "tax_rate": 0.10,
                "items": [
                    {
                        "description": "FastAPI API Development",
                        "quantity": 1,
                        "unit_price": 500.00,
                    },
                    {
                        "description": "Cloud Deployment & CI/CD",
                        "quantity": 2,
                        "unit_price": 125.50,
                    },
                ],
            }
        }
    )