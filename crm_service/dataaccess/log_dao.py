from .models.models import AuditLogView
from sqlalchemy.exc import SQLAlchemyError
from bizlogic.extensions import db

# def get_all_audit_logs():
#     try:
#         logs = AuditLogView.query.all()
#         return {"success": True, "logs": logs}
#     except SQLAlchemyError as e:
#         return {"success": False, "message": str(e)}

def get_audit_logs_by_client_uuid(client_uuid):
    try:
        logs = AuditLogView.query.filter_by(action_to_uuid=client_uuid,action_table = "Client").all() 
        if logs:
            return {"success": True, "logs": logs}
        return {"success": False, "message": "No logs found for the given user UUID"}
    except SQLAlchemyError as e:
        return {"success": False, "message": "Invalid UUID format"}
    
def get_audit_logs_by_account_uuid(account_uuid):
    try:
        logs = AuditLogView.query.filter_by(action_to_uuid=account_uuid,action_table = "Account").all() 
        if logs:
            return {"success": True, "logs": logs}
        return {"success": False, "message": "No logs found for the given user UUID"}
    except SQLAlchemyError as e:
        return {"success": False, "message": "Invalid UUID format"}

def add_audit_log(audit_log):
    try:
        db.session.add(audit_log)
        db.session.commit()
        return {"success": True, "message": "Audit log added successfully", "log_id": audit_log.log_id}
    except Exception as e:
        db.session.rollback()
        return {"success": False, "message": str(e)}

def get_latest_audit_logs():
    try:
        logs = AuditLogView.query.order_by(AuditLogView.date_time.desc()).all()
        return {"success": True, "logs": logs}
    except SQLAlchemyError as e:
        return {"success": False, "message": str(e)}
    
def get_latest_email_logs_by_client_uuid(client_uuid, limit=200):
    try:
        logs = AuditLogView.query.filter_by(action_to_uuid=client_uuid,log_type = "EMAIL").order_by(AuditLogView.date_time.desc()).limit(limit).all()
        return {"success": True, "logs": logs}
    except SQLAlchemyError as e:
        return {"success": False, "message": str(e)}