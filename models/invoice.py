from datetime import date
from enum import Enum

from pydantic import BaseModel, Field, model_validator


class Currency(str, Enum):
    INR = "INR"
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"


class LineItem(BaseModel):
    description: str
    quantity: float = Field(gt=0)
    unit_price: float = Field(ge=0)
    total: float = Field(ge=0)

    @model_validator(mode="after")
    def validate_total(self):
        expected_total = round(
            self.quantity * self.unit_price,
            2,
        )

        if abs(self.total - expected_total) > 0.05:
            raise ValueError(
                f"Expected total {expected_total}, got {self.total}"
            )

        return self


class InvoiceExtraction(BaseModel):

    invoice_number: str

    vendor_name: str

    invoice_date: date

    due_date: date | None = None

    currency: Currency

    line_items: list[LineItem]

    subtotal: float = Field(ge=0)

    tax_amount: float = Field(default=0, ge=0)

    total_amount: float = Field(ge=0)

    @model_validator(mode="after")
    def validate_invoice_total(self):
        expected_total = round(
            self.subtotal + self.tax_amount,
            2,
        )

        if abs(self.total_amount - expected_total) > 0.5:
            raise ValueError(
                f"Expected total_amount {expected_total}, got {self.total_amount}"
            )

        return self