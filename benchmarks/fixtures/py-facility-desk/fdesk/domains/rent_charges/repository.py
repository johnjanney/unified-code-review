# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fdesk.core.crud import Repository

from .models import RentCharge

rent_charges = Repository(RentCharge)
