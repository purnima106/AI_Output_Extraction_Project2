from models import InvoiceExtraction

invoice = InvoiceExtraction(
    invoice_number="INV-1001",
    vendor_name="Amazon",
    invoice_date="2026-07-01",
    currency="INR",
    line_items=[
        {
            "description": "Keyboard",
            "quantity": 2,
            "unit_price": 500,
            "total": 1000,
        }
    ],
    subtotal=1000,
    tax_amount=180,
    total_amount=1180,
)

print(invoice.model_dump())