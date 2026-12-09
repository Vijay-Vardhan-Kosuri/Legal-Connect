"""Invoice creation and PDF generation services."""
import io
from django.utils import timezone
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from .models import Invoice, InvoiceStatus


def create_invoice_for_payment(payment) -> Invoice:
    """Create or return a paid invoice for a verified payment."""
    if hasattr(payment, "invoice") and payment.invoice:
        return payment.invoice
    apt_ref = payment.appointment.appointment_number if payment.appointment else payment.transaction_ref
    return Invoice.objects.create(
        payment=payment,
        client=payment.client,
        lawyer=payment.lawyer,
        case=payment.case,
        title=f"Legal Consultation ({apt_ref})",
        subtotal=payment.amount,
        tax_rate=0,
        status=InvoiceStatus.PAID,
        paid_at=timezone.now(),
    )


def generate_invoice_pdf(invoice: Invoice) -> bytes:
    """Render a clean PDF invoice using ReportLab."""
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, height - 60, "LEGALCONNECT")
    p.setFont("Helvetica", 10)
    p.drawString(50, height - 78, "Enterprise Legal Services & Case Management Platform")

    p.setFont("Helvetica-Bold", 14)
    p.drawString(400, height - 60, f"INVOICE #{invoice.invoice_number}")
    p.setFont("Helvetica", 10)
    p.drawString(400, height - 78, f"Status: {invoice.status}")

    p.line(50, height - 95, width - 50, height - 95)

    y = height - 130
    p.setFont("Helvetica-Bold", 11)
    p.drawString(50, y, "Billed To:")
    p.setFont("Helvetica", 10)
    p.drawString(50, y - 16, invoice.client.user.full_name)
    p.drawString(50, y - 32, invoice.client.user.email)

    if invoice.lawyer:
        p.setFont("Helvetica-Bold", 11)
        p.drawString(320, y, "Legal Counsel:")
        p.setFont("Helvetica", 10)
        p.drawString(320, y - 16, f"Adv. {invoice.lawyer.user.full_name}")
        p.drawString(320, y - 32, f"Bar Reg: {invoice.lawyer.bar_registration_number}")

    y -= 75
    p.setFont("Helvetica-Bold", 11)
    p.drawString(50, y, "Description")
    p.drawString(420, y, "Amount (INR)")
    p.line(50, y - 6, width - 50, y - 6)

    y -= 26
    p.setFont("Helvetica", 10)
    p.drawString(50, y, invoice.title)
    p.drawString(420, y, f"{invoice.subtotal:.2f}")

    y -= 24
    p.drawString(50, y, f"Tax ({invoice.tax_rate}%)")
    p.drawString(420, y, f"{invoice.tax_amount:.2f}")

    y -= 28
    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "Total Amount")
    p.drawString(420, y, f"INR {invoice.total_amount:.2f}")

    p.showPage()
    p.save()
    return buffer.getvalue()
