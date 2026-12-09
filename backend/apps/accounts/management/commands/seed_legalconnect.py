"""Idempotent seed command for LegalConnect demonstration data."""
from datetime import date, time, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from apps.accounts.models import User, UserProfile
from apps.appointments.models import Appointment, AppointmentStatus, AvailabilitySlot, ConsultationType
from apps.audit.models import SystemSetting
from apps.cases.models import Case, CaseAssignment, CaseCategory, CasePriority, CaseStatus, CaseUpdate
from apps.clients.models import ClientProfile, LegalAssistantProfile, SupportTicket
from apps.hearings.models import Hearing, HearingStatus
from apps.invoicing.services import create_invoice_for_payment
from apps.lawyers.models import LawyerCredential, LawyerProfile, LawyerSpecialization, VerificationStatus
from apps.messaging.models import Conversation, Message
from apps.notifications.models import Notification, NotificationType
from apps.payments.models import Payment, PaymentStatus
from apps.permissions.models import RoleChoices
from apps.permissions.services import seed_roles_and_permissions
from apps.reviews.models import Review


class Command(BaseCommand):
    help = "Seed LegalConnect roles, permissions, demo accounts, and realistic legal data."

    @transaction.atomic
    def handle(self, *args, **options):
        roles = seed_roles_and_permissions()
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(roles)} RBAC roles."))

        specializations_data = [
            ("Civil Law", "civil-law"),
            ("Criminal Law", "criminal-law"),
            ("Family Law", "family-law"),
            ("Corporate Law", "corporate-law"),
            ("Property Law", "property-law"),
            ("Labour Law", "labour-law"),
            ("Consumer Protection", "consumer-protection"),
            ("Intellectual Property", "intellectual-property"),
            ("Tax Law", "tax-law"),
            ("Cyber Law", "cyber-law"),
            ("Constitutional Law", "constitutional-law"),
        ]
        spec_objs = {}
        for name, slug in specializations_data:
            spec, _ = LawyerSpecialization.objects.get_or_create(
                slug=slug, defaults={"name": name, "description": f"Practice in {name}"}
            )
            spec_objs[slug] = spec
            CaseCategory.objects.get_or_create(
                slug=slug, defaults={"name": name, "description": f"Legal cases under {name}"}
            )

        demo_accounts = [
            ("superadmin@legalconnect.in", "Arjun", "Mehta", RoleChoices.SUPER_ADMIN, True),
            ("admin@legalconnect.in", "Priya", "Sharma", RoleChoices.ADMIN, False),
            ("lawyer1@legalconnect.in", "Vikram", "Rathore", RoleChoices.LAWYER, False),
            ("lawyer2@legalconnect.in", "Ananya", "Deshmukh", RoleChoices.LAWYER, False),
            ("client1@legalconnect.in", "Rohan", "Kapoor", RoleChoices.CLIENT, False),
            ("paralegal@legalconnect.in", "Sneha", "Iyer", RoleChoices.LEGAL_ASSISTANT, False),
            ("reception@legalconnect.in", "Karan", "Malhotra", RoleChoices.RECEPTIONIST, False),
            ("finance@legalconnect.in", "Neha", "Verma", RoleChoices.FINANCE_MANAGER, False),
        ]
        users = {}
        for email, fn, ln, role_code, is_su in demo_accounts:
            user = User.objects.filter(email=email).first()
            if not user:
                user = User.objects.create_user(
                    email=email,
                    password="LegalConnect@2026",
                    first_name=fn,
                    last_name=ln,
                    role=roles[role_code],
                    is_verified=True,
                    is_staff=is_su or role_code == RoleChoices.ADMIN,
                    is_superuser=is_su,
                    phone="+91-9876543210",
                )
            UserProfile.objects.get_or_create(user=user, defaults={"city": "New Delhi", "country": "India"})
            users[email] = user

        # Lawyers
        l1, _ = LawyerProfile.objects.get_or_create(
            user=users["lawyer1@legalconnect.in"],
            defaults={
                "bar_registration_number": "D/1842/2014",
                "headline": "Senior Corporate & Intellectual Property Advocate",
                "bio": "12+ years advising technology enterprises, M&A transactions, and High Court IP litigation.",
                "years_of_experience": 12,
                "consultation_fee": Decimal("2500.00"),
                "city": "New Delhi",
                "state": "Delhi",
                "courts_practicing": "Delhi High Court, Supreme Court of India",
                "languages": ["English", "Hindi"],
                "verification_status": VerificationStatus.APPROVED,
                "verified_by": users["admin@legalconnect.in"],
                "verified_at": timezone.now(),
            },
        )
        l1.specializations.add(spec_objs["corporate-law"], spec_objs["intellectual-property"], spec_objs["cyber-law"])
        LawyerCredential.objects.get_or_create(
            lawyer=l1,
            title="Bar Council of Delhi Enrollment Certificate",
            defaults={
                "issuing_authority": "Bar Council of Delhi",
                "credential_number": "D/1842/2014",
                "issued_year": 2014,
                "is_verified": True,
            },
        )

        l2, _ = LawyerProfile.objects.get_or_create(
            user=users["lawyer2@legalconnect.in"],
            defaults={
                "bar_registration_number": "MH/3091/2017",
                "headline": "Family, Property & Civil Litigation Counsel",
                "bio": "Dedicated civil and family law counsel representing clients in Bombay High Court.",
                "years_of_experience": 9,
                "consultation_fee": Decimal("1800.00"),
                "city": "Mumbai",
                "state": "Maharashtra",
                "courts_practicing": "Bombay High Court, Family Court Bandra",
                "languages": ["English", "Hindi", "Marathi"],
                "verification_status": VerificationStatus.APPROVED,
                "verified_by": users["admin@legalconnect.in"],
                "verified_at": timezone.now(),
            },
        )
        l2.specializations.add(spec_objs["family-law"], spec_objs["property-law"], spec_objs["civil-law"])

        # Availability slots
        for day in range(0, 5):
            AvailabilitySlot.objects.get_or_create(
                lawyer=l1, day_of_week=day, start_time=time(10, 0), end_time=time(13, 0)
            )
            AvailabilitySlot.objects.get_or_create(
                lawyer=l2, day_of_week=day, start_time=time(14, 0), end_time=time(18, 0)
            )

        # Client & Paralegal
        c1, _ = ClientProfile.objects.get_or_create(
            user=users["client1@legalconnect.in"],
            defaults={"company_name": "Kapoor Ventures Pvt Ltd", "occupation": "Director", "city": "New Delhi"},
        )
        LegalAssistantProfile.objects.get_or_create(
            user=users["paralegal@legalconnect.in"],
            defaults={"supervising_lawyer": l1, "qualification": "LL.B., Certified Paralegal"},
        )

        # Sample Appointments
        today = date.today()
        apt1, _ = Appointment.objects.get_or_create(
            client=c1,
            lawyer=l1,
            scheduled_date=today + timedelta(days=2),
            start_time=time(10, 30),
            end_time=time(11, 0),
            defaults={
                "consultation_type": ConsultationType.ONLINE,
                "status": AppointmentStatus.CONFIRMED,
                "reason": "SaaS IP Licensing & Trademark Dispute Consultation",
                "fee_amount": l1.consultation_fee,
                "is_paid": True,
                "meeting_link": "https://meet.legalconnect.local/demo-room-101",
            },
        )
        apt2, _ = Appointment.objects.get_or_create(
            client=c1,
            lawyer=l2,
            scheduled_date=today - timedelta(days=3),
            start_time=time(15, 0),
            end_time=time(15, 30),
            defaults={
                "consultation_type": ConsultationType.IN_PERSON,
                "status": AppointmentStatus.COMPLETED,
                "reason": "Commercial Property Title Verification",
                "fee_amount": l2.consultation_fee,
                "is_paid": True,
            },
        )

        # Sample Case
        corp_cat = CaseCategory.objects.get(slug="corporate-law")
        case1, _ = Case.objects.get_or_create(
            title="Kapoor Ventures SaaS Trademark Infringement",
            client=c1,
            defaults={
                "category": corp_cat,
                "subcategory": "Trademark & Brand Protection",
                "description": "Cease and desist and High Court injunction regarding unauthorized SaaS mark usage.",
                "primary_lawyer": l1,
                "status": CaseStatus.ACTIVE,
                "priority": CasePriority.HIGH,
                "court_name": "Delhi High Court",
                "opposing_party_name": "ApexSoft Technologies Pvt Ltd",
                "filing_date": today - timedelta(days=10),
                "next_deadline": today + timedelta(days=14),
                "progress_percentage": 45,
                "created_by": users["lawyer1@legalconnect.in"],
            },
        )
        CaseAssignment.objects.get_or_create(
            case=case1,
            user=users["paralegal@legalconnect.in"],
            defaults={"role_in_case": "LEGAL_ASSISTANT", "assigned_by": users["lawyer1@legalconnect.in"]},
        )
        CaseUpdate.objects.get_or_create(
            case=case1,
            new_status=CaseStatus.ACTIVE,
            summary="Injunction petition admitted for hearing",
            defaults={"updated_by": users["lawyer1@legalconnect.in"], "previous_status": CaseStatus.REGISTERED},
        )

        # Hearing
        Hearing.objects.get_or_create(
            case=case1,
            title="Preliminary Injunction Hearing",
            hearing_date=today + timedelta(days=7),
            hearing_time=time(11, 30),
            defaults={
                "court_name": "Delhi High Court",
                "courtroom": "Courtroom 14",
                "judge_name": "Hon. Justice R. K. Verma",
                "status": HearingStatus.SCHEDULED,
                "created_by": users["lawyer1@legalconnect.in"],
            },
        )

        # Payment, Invoice, Review, Conversation, Notification
        pay1, _ = Payment.objects.get_or_create(
            appointment=apt1,
            defaults={
                "client": c1,
                "lawyer": l1,
                "case": case1,
                "amount": l1.consultation_fee,
                "status": PaymentStatus.SUCCESS,
                "gateway_order_id": "order_seed_1001",
                "gateway_payment_id": "pay_seed_1001",
                "paid_at": timezone.now(),
            },
        )
        create_invoice_for_payment(pay1)

        Review.objects.get_or_create(
            appointment=apt2,
            defaults={
                "client": c1,
                "lawyer": l2,
                "rating": 5,
                "title": "Thorough and prompt property review",
                "comment": "Adv. Ananya Deshmukh reviewed all title deeds clearly and gave actionable advice.",
            },
        )

        conv, conv_created = Conversation.objects.get_or_create(
            subject="Trademark Filing Strategy",
            case=case1,
        )
        if conv_created:
            conv.participants.add(users["client1@legalconnect.in"], users["lawyer1@legalconnect.in"])
            Message.objects.create(
                conversation=conv,
                sender=users["lawyer1@legalconnect.in"],
                body="Welcome to LegalConnect. Please review the draft cease-and-desist notice.",
            )

        Notification.objects.get_or_create(
            recipient=users["client1@legalconnect.in"],
            title="Appointment Confirmed",
            defaults={
                "notification_type": NotificationType.APPOINTMENT,
                "message": f"Your consultation with Adv. Vikram Rathore is confirmed for {apt1.scheduled_date}.",
                "action_url": "/appointments",
            },
        )

        SupportTicket.objects.get_or_create(
            user=users["client1@legalconnect.in"],
            subject="Invoice GST Update Request",
            defaults={"category": "Billing", "description": "Please include company GSTIN on future invoices."},
        )

        SystemSetting.objects.get_or_create(
            key="platform.maintenance_mode",
            defaults={"value": {"enabled": False}, "category": "general", "is_public": True},
        )

        self.stdout.write(self.style.SUCCESS("LegalConnect seed data successfully populated!"))
