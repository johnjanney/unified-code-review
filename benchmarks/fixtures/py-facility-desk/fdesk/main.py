# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Application factory."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

from fdesk.config import settings
from fdesk.core import errors
from fdesk.core import logging as fdesk_logging
from fdesk.domains.auth.routes import router as auth_router
from fdesk.domains.users.routes import router as users_router
from fdesk.domains.organizations.routes import router as organization_router
from fdesk.domains.buildings.routes import router as buildings_router
from fdesk.domains.units.routes import router as units_router
from fdesk.domains.tenants.routes import router as tenants_router
from fdesk.domains.assets.routes import router as assets_router
from fdesk.domains.vendors.routes import router as vendors_router
from fdesk.domains.work_orders.routes import router as work_orders_router
from fdesk.domains.schedules.routes import router as schedules_router
from fdesk.domains.comments.routes import router as comments_router
from fdesk.domains.inspections.routes import router as inspections_router
from fdesk.domains.invoices.routes import router as invoices_router
from fdesk.domains.attachments.routes import router as attachments_router
from fdesk.domains.notifications.routes import router as notifications_router
from fdesk.domains.reports.routes import router as reports_router
from fdesk.domains.imports.routes import router as imports_router
from fdesk.domains.integrations.routes import router as integrations_router
from fdesk.domains.org_settings.routes import router as org_settings_router
from fdesk.domains.audit_log.routes import router as audit_log_router
from fdesk.domains.contracts.routes import router as contracts_router
from fdesk.domains.meters.routes import router as meters_router
from fdesk.domains.keys.routes import router as keys_router
from fdesk.domains.leases.routes import router as leases_router
from fdesk.domains.rent_charges.routes import router as rent_charges_router
from fdesk.domains.parking.routes import router as parking_router
from fdesk.domains.packages.routes import router as packages_router
from fdesk.domains.visitors.routes import router as visitors_router
from fdesk.domains.amenities.routes import router as amenities_router
from fdesk.domains.bookings.routes import router as bookings_router
from fdesk.domains.purchase_orders.routes import router as purchase_orders_router
from fdesk.domains.parts.routes import router as parts_router
from fdesk.domains.part_usages.routes import router as part_usages_router
from fdesk.domains.budgets.routes import router as budgets_router
from fdesk.domains.incidents.routes import router as incidents_router
from fdesk.domains.claims.routes import router as claims_router
from fdesk.domains.certificates.routes import router as certificates_router
from fdesk.domains.permits.routes import router as permits_router
from fdesk.domains.documents.routes import router as documents_router
from fdesk.domains.announcements.routes import router as announcements_router
from fdesk.domains.surveys.routes import router as surveys_router
from fdesk.domains.survey_responses.routes import router as survey_responses_router
from fdesk.domains.move_events.routes import router as move_events_router
from fdesk.domains.violations.routes import router as violations_router
from fdesk.domains.pets.routes import router as pets_router
from fdesk.domains.vehicles.routes import router as vehicles_router
from fdesk.domains.cleaning.routes import router as cleaning_router
from fdesk.domains.energy.routes import router as energy_router
from fdesk.domains.work_orders.status_routes import router as work_order_status_router
from fdesk.domains.inspections.photo_routes import router as inspection_photos_router


def create_app() -> FastAPI:
    fdesk_logging.configure(settings.debug)
    app = FastAPI(
        title="Facility Desk",
        version="2.8.1",
        docs_url="/docs" if settings.debug else None,
        redoc_url=None,
        openapi_url="/openapi.json" if settings.debug else None,
    )
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=[settings.public_base_url.split("://", 1)[-1].split("/")[0], "localhost"])
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.public_base_url],
        allow_credentials=False,
        allow_methods=["GET", "POST", "PATCH", "DELETE"],
        allow_headers=["Authorization", "Content-Type"],
    )
    errors.install(app)
    app.include_router(auth_router)
    app.include_router(users_router)
    app.include_router(organization_router)
    app.include_router(buildings_router)
    app.include_router(units_router)
    app.include_router(tenants_router)
    app.include_router(assets_router)
    app.include_router(vendors_router)
    app.include_router(work_orders_router)
    app.include_router(schedules_router)
    app.include_router(comments_router)
    app.include_router(inspections_router)
    app.include_router(invoices_router)
    app.include_router(attachments_router)
    app.include_router(notifications_router)
    app.include_router(reports_router)
    app.include_router(imports_router)
    app.include_router(integrations_router)
    app.include_router(org_settings_router)
    app.include_router(audit_log_router)
    app.include_router(contracts_router)
    app.include_router(meters_router)
    app.include_router(keys_router)
    app.include_router(leases_router)
    app.include_router(rent_charges_router)
    app.include_router(parking_router)
    app.include_router(packages_router)
    app.include_router(visitors_router)
    app.include_router(amenities_router)
    app.include_router(bookings_router)
    app.include_router(purchase_orders_router)
    app.include_router(parts_router)
    app.include_router(part_usages_router)
    app.include_router(budgets_router)
    app.include_router(incidents_router)
    app.include_router(claims_router)
    app.include_router(certificates_router)
    app.include_router(permits_router)
    app.include_router(documents_router)
    app.include_router(announcements_router)
    app.include_router(surveys_router)
    app.include_router(survey_responses_router)
    app.include_router(move_events_router)
    app.include_router(violations_router)
    app.include_router(pets_router)
    app.include_router(vehicles_router)
    app.include_router(cleaning_router)
    app.include_router(energy_router)
    app.include_router(work_order_status_router)
    app.include_router(inspection_photos_router)

    @app.get("/health")
    def health() -> dict:
        return {"ok": True}

    return app


app = create_app()
