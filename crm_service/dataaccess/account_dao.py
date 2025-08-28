import uuid
from datetime import datetime
from flask import g
from .models.models import Account, AccountView, AuditLog, ClientView
from bizlogic.extensions import db

def get_account_by_id(account_uuid):
    account = AccountView.query.get(account_uuid)
    if account:
        return {"success": True, "account": account}
    return {"success": False, "message": "Account not found"}

def get_accounts_by_clientid(client_uuid):
    try:
        accounts = AccountView.query.filter_by(client_uuid=client_uuid).all()
        if accounts:
            return {"success": True, "accounts": accounts}
        return {"success": False, "message": "No accounts found for the given client UUID"}
    except ValueError:
        return {"success": False, "message": "Invalid UUID format"}

def get_all_accounts():
    accounts = AccountView.query.all()
    return {"success": True, "accounts": accounts}

def add_account(account):
    try:
        # Add new account and flush to generate values (like account_uuid)
        # if client not verified, return error
        res = ClientView.query.filter_by(client_uuid=account.client_uuid).first()
        if res:
            if res.verified == False:
                return {"success": False, "message": "Client not verified"}
        
        db.session.add(account)
        db.session.flush()

        # Get the current user's UUID in binary (16-byte) format.
        action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes

        # Build a change summary for Create.
        # Here, all non-null field values are concatenated. Adjust as needed.
        changes = []
        for column in account.__table__.columns:
            attr = column.name
            value = getattr(account, attr)
            if value is not None:
                changes.append(str(value))
        after_value_str = " | ".join(changes)
        attribute_names = " | ".join(
            [column.name for column in account.__table__.columns if getattr(account, column.name) is not None]
        )

        # Create an audit log entry for the Create action.
        audit_log = AuditLog(
            action_by_user_uuid=action_by_user_uuid,
            action_to_uuid=account.account_uuid,
            after_value=after_value_str,
            attribute_name=attribute_names,
            crud_action="Create",
            action_table="Account",
            log_type="SUCCESS",
            date_time=datetime.now(),
            log_message="Account added successfully"
        )
        db.session.add(audit_log)
        db.session.commit()
        return {"success": True, "message": "Account added successfully"}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def delete_account(account_uuid):
    account = Account.query.get(account_uuid)
    if not account:
        return {"success": False, "message": "Account not found"}

    action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes
    changes_before = []
    changes_after = []
    attributes_changed = []

    # Soft delete: update the deleted flag if not already set.
    if not account.status == "Closed":
        changes_before.append(str(account.status))
        account.status = "Closed"
        changes_after.append(str(account.status))
        attributes_changed.append("status")

    if changes_after:
        audit_log = AuditLog(
            action_by_user_uuid=action_by_user_uuid,
            action_to_uuid=account_uuid,
            before_value=" | ".join(changes_before),
            after_value=" | ".join(changes_after),
            attribute_name=" | ".join(attributes_changed),
            crud_action="Delete",
            action_table="Account",
            log_type="SUCCESS",
            date_time=datetime.now(),
            log_message="Account marked as deleted"
        )
        db.session.add(audit_log)

    try:
        db.session.commit()
        return {"success": True, "message": "Account marked as deleted"}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def update_account(account_uuid, data):
    account = Account.query.get(account_uuid)
    if not account:
        return {"success": False, "message": "Account not found"}
    
    action_by_user_uuid = uuid.UUID(g.user_id.replace("-", "")).bytes
    changes_before = []
    changes_after = []
    attributes_changed = []

    # Process each field update provided in data.
    for key, new_value in data.items():
        if hasattr(account, key):
            # Add special handling if needed, e.g. date conversion.
            old_value = getattr(account, key)
            if old_value != new_value:
                setattr(account, key, new_value)
                changes_before.append(str(old_value))
                changes_after.append(str(new_value))
                attributes_changed.append(key)

    if not changes_after:
        return {"success": True, "message": "No changes detected", "account": account}

    # Create a summary audit log entry for the update.
    audit_log = AuditLog(
        action_by_user_uuid=action_by_user_uuid,
        action_to_uuid=account_uuid,
        before_value=" | ".join(changes_before),
        after_value=" | ".join(changes_after),
        attribute_name=" | ".join(attributes_changed),
        crud_action="Update",
        action_table="Account",
        log_type="SUCCESS",
        date_time=datetime.now(),
        log_message="Account updated: " + " | ".join(
            f"{attr}: {before} → {after}"
            for attr, before, after in zip(attributes_changed, changes_before, changes_after)
        )
    )
    db.session.add(audit_log)

    try:
        db.session.commit()
        return {"success": True, "message": "Account updated successfully", "account": account}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def get_email_by_account_uuid(account_uuid):
    account = AccountView.query.get(account_uuid)
    if account:
        return {"success": True, "email": account.email}
    return {"success": False, "message": "Account not found"}