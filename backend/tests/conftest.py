"""Shared pytest fixtures for LegalConnect backend test suite."""
import pytest
from datetime import date, time, timedelta
from decimal import Decimal
from rest_framework.test import APIClient
from apps.accounts.models import User, UserProfile
from apps.appointments.models import Appointment, AppointmentStatus, AvailabilitySlot
from apps.cases.models import Case, CaseAssignment, CaseCategory, CasePriority, CaseStatus
from apps.clients.models import ClientProfile, LegalAssistantProfile
from apps.lawyers.models import LawyerProfile, LawyerSpecialization, VerificationStatus
from apps.permissions.models import RoleChoices
from apps.permissions.services import seed_roles_and_permissions


@pytest.fixture
def seeded_roles(db):
    return seed_roles_and_permissions()


@pytest.fixture
def make_user(db, seeded_roles):
    def _create(email, role_code, first_name="Test", last_name="User", is_superuser=False):
        user = User.objects.create_user(
            email=email,
            password="Password@123",
            first_name=first_name,
            last_name=last_name,
            role=seeded_roles[role_code],
            is_verified=True,
            is_superuser=is_superuser,
            is_staff=is_superuser or role_code == RoleChoices.ADMIN,
        )
        UserProfile.objects.create(user=user, city="New Delhi")
        return user

    return _create


@pytest.fixture
def role_users(make_user):
    return {
        "super_admin": make_user("sa@test.in", RoleChoices.SUPER_ADMIN, "Super", "Admin", is_superuser=True),
        "admin": make_user("admin@test.in", RoleChoices.ADMIN, "Platform", "Admin"),
        "lawyer1": make_user("lawyer1@test.in", RoleChoices.LAWYER, "Vikram", "Rathore"),
        "lawyer2": make_user("lawyer2@test.in", RoleChoices.LAWYER, "Ananya", "Deshmukh"),
        "client1": make_user("client1@test.in", RoleChoices.CLIENT, "Rohan", "Kapoor"),
        "client2": make_user("client2@test.in", RoleChoices.CLIENT, "Meera", "Nair"),
        "paralegal": make_user("para@test.in", RoleChoices.LEGAL_ASSISTANT, "Sneha", "Iyer"),
        "receptionist": make_user("rec@test.in", RoleChoices.RECEPTIONIST, "Karan", "Malhotra"),
        "finance": make_user("fin@test.in", RoleChoices.FINANCE_MANAGER, "Neha", "Verma"),
    }


@pytest.fixture
def auth_client():
    def _client(user):
        client = APIClient()
        client.force_authenticate(user=user)
        return client

    return _client


@pytest.fixture
def sample_lawyers(db, role_users):
    spec, _ = LawyerSpecialization.objects.get_or_create(slug="corporate-law", defaults={"name": "Corporate Law"})
    l1 = LawyerProfile.objects.create(
        user=role_users["lawyer1"],
        bar_registration_number="BAR-TEST-001",
        years_of_experience=10,
        consultation_fee=Decimal("2000.00"),
        city="New Delhi",
        verification_status=VerificationStatus.APPROVED,
    )
    l1.specializations.add(spec)
    AvailabilitySlot.objects.create(lawyer=l1, day_of_week=0, start_time=time(10, 0), end_time=time(13, 0))

    l2 = LawyerProfile.objects.create(
        user=role_users["lawyer2"],
        bar_registration_number="BAR-TEST-002",
        years_of_experience=5,
        consultation_fee=Decimal("1500.00"),
        city="Mumbai",
        verification_status=VerificationStatus.PENDING,
    )
    return {"lawyer1": l1, "lawyer2": l2}


@pytest.fixture
def sample_clients(db, role_users):
    c1 = ClientProfile.objects.create(user=role_users["client1"], city="New Delhi")
    c2 = ClientProfile.objects.create(user=role_users["client2"], city="Mumbai")
    return {"client1": c1, "client2": c2}


@pytest.fixture
def sample_case(db, role_users, sample_lawyers, sample_clients):
    cat, _ = CaseCategory.objects.get_or_create(slug="corporate-law", defaults={"name": "Corporate Law"})
    case = Case.objects.create(
        title="Test Corporate Dispute",
        category=cat,
        description="Contract breach matter",
        client=sample_clients["client1"],
        primary_lawyer=sample_lawyers["lawyer1"],
        status=CaseStatus.ACTIVE,
        priority=CasePriority.HIGH,
        created_by=role_users["lawyer1"],
    )
    LegalAssistantProfile.objects.create(user=role_users["paralegal"], supervising_lawyer=sample_lawyers["lawyer1"])
    CaseAssignment.objects.create(case=case, user=role_users["paralegal"], role_in_case="LEGAL_ASSISTANT")
    return case


@pytest.fixture
def sample_appointment(db, sample_lawyers, sample_clients):
    return Appointment.objects.create(
        client=sample_clients["client1"],
        lawyer=sample_lawyers["lawyer1"],
        scheduled_date=date.today() + timedelta(days=3),
        start_time=time(11, 0),
        end_time=time(11, 30),
        status=AppointmentStatus.CONFIRMED,
        reason="Initial Case Review",
    )
