# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
from sqlalchemy.orm import Session

from fdesk.core import audit
from fdesk.core.crud import apply_updates
from fdesk.core.errors import NotFound
from fdesk.domains.users.models import User

from .models import OrgSetting
from .repository import org_settings
from .schemas import OrgSettingCreate, OrgSettingUpdate


def create_org_setting(db: Session, user: User, payload: OrgSettingCreate) -> OrgSetting:
    data = payload.model_dump()
    obj = org_settings.create(db, user.org_id, data)
    audit.record(db, user, "create", "org_setting", obj.id)
    return obj


def update_org_setting(db: Session, user: User, item_id: int, payload: OrgSettingUpdate) -> OrgSetting:
    obj = org_settings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("org setting")
    data = payload.model_dump(exclude_unset=True)
    apply_updates(obj, data)
    audit.record(db, user, "update", "org_setting", obj.id, {"fields": sorted(data)})
    return obj


def delete_org_setting(db: Session, user: User, item_id: int) -> None:
    obj = org_settings.get_for_org(db, user.org_id, item_id)
    if obj is None:
        raise NotFound("org setting")
    org_settings.delete(db, obj)
    audit.record(db, user, "delete", "org_setting", item_id)
