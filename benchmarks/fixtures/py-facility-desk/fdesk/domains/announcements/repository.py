# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from fdesk.core.crud import Repository

from .models import Announcement

announcements = Repository(Announcement)
