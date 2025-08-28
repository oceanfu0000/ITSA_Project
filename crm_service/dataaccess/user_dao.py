import uuid
from datetime import datetime
from flask import g
from .models.models import ClientView, User, UserView, AuditLog
from bizlogic.extensions import db

def get_user_by_id(user_uuid):
    user = UserView.query.get(user_uuid)
    if user:
        return {"success": True, "user": user}
    return {"success": False, "message": "User not found"}

def get_all_users():
    users = UserView.query.all()
    return {"success": True, "users": users}

def get_all_agentsdropdown():
    users = UserView.query.with_entities(UserView.user_uuid, UserView.email).filter(UserView.user_role == 'agent').all()
    return {"success": True, "users": users}

def add_user(user):
    try:
        # Add the new user record and flush so generated fields (like user_uuid) are available.
        db.session.add(user)
        db.session.flush()

        # Get the acting user's UUID from g.user_id in 16-byte binary format.
        action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes

        # Build a change summary for creation by concatenating all non-null field values.
        changes = []
        for column in user.__table__.columns:
            attr = column.name
            value = getattr(user, attr)
            if value is not None:
                changes.append(str(value))
        after_value_str = " | ".join(changes)
        attribute_names = " | ".join(
            [column.name for column in user.__table__.columns if getattr(user, column.name) is not None]
        )

        # Create an audit log entry for the Create action.
        audit_log = AuditLog(
            action_by_user_uuid=action_by_user_uuid,
            action_to_uuid=user.user_uuid,
            after_value=after_value_str,
            attribute_name=attribute_names,
            crud_action="Create",
            action_table="User",
            log_type="SUCCESS",
            date_time=datetime.now(),
            log_message="User added successfully"
        )
        db.session.add(audit_log)
        db.session.commit()
        return {"success": True, "message": "User added successfully"}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def delete_user(user_uuid):
    user = User.query.get(user_uuid)
    if not user:
        return {"success": False, "message": "User not found"}
    
    if user.user_role == "agent":
        clients = ClientView.query.filter_by(managed_by_user_uuid = user.user_uuid).all()
        if clients:
            return {"success": False, "message": "Cannot delete agent with active clients"}

    # Convert the acting user's id from g.user_id into binary.
    action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes

    changes_before = []
    changes_after = []
    attributes_changed = []

    # Perform a soft-delete: mark the user as deleted if not already.
    if not user.deleted:
        changes_before.append(str(user.deleted))
        user.deleted = True
        changes_after.append(str(user.deleted))
        attributes_changed.append("deleted")
    
    # Create an audit log entry capturing the change.
    audit_log = AuditLog(
        action_by_user_uuid=action_by_user_uuid,
        action_to_uuid=user_uuid,
        before_value=" | ".join(changes_before),
        after_value=" | ".join(changes_after),
        attribute_name=" | ".join(attributes_changed),
        crud_action="Delete",
        action_table="User",
        log_type="SUCCESS",
        date_time=datetime.now(),
        log_message="User marked as deleted"
    )
    db.session.add(audit_log)
    
    try:
        db.session.commit()
        return {"success": True, "message": "User marked as deleted"}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def update_user(user_uuid, data):
    user = User.query.get(user_uuid)
    if not user:
        return {"success": False, "message": "User not found"}

    # Get the acting user's UUID for audit logging.
    action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes

    changes_before = []
    changes_after = []
    attributes_changed = []

    # Loop over data, updating only valid attributes and capturing changes.
    for key, new_value in data.items():
        if hasattr(user, key):
            old_value = getattr(user, key)
            if old_value != new_value:
                setattr(user, key, new_value)
                changes_before.append(str(old_value))
                changes_after.append(str(new_value))
                attributes_changed.append(key)

    if not changes_after:
        return {"success": True, "message": "No changes detected", "user": user}

    # Create an audit log entry summarizing all updates.
    audit_log = AuditLog(
        action_by_user_uuid=action_by_user_uuid,
        action_to_uuid=user_uuid,
        before_value=" | ".join(changes_before),
        after_value=" | ".join(changes_after),
        attribute_name=" | ".join(attributes_changed),
        crud_action="Update",
        action_table="User",
        log_type="SUCCESS",
        date_time=datetime.now(),
        log_message="User updated: " + " | ".join(
            f"{attr}: {before} → {after}"
            for attr, before, after in zip(attributes_changed, changes_before, changes_after)
        )
    )
    db.session.add(audit_log)

    try:
        db.session.commit()
        return {"success": True, "message": "User updated successfully", "user": user}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}
