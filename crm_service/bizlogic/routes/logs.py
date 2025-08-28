from flask_restx import Namespace, Resource, fields
import uuid
from flask import g
from dataaccess.log_dao import *

api = Namespace("auditlogs", description="Audit log related operations")

# Update the Swagger model to include the full name and role fields that exist in your table.
audit_log_model = api.model(
    "AuditLog",
    {
        "log_id": fields.String(
            readonly=True,
            description="Unique identifier for the audit log"
        ),
        "action_by_user_uuid": fields.String(
            required=True,
            description="UUID of the user who performed the action"
        ),
        "action_to_uuid": fields.String(
            required=True,
            description="UUID of the entity affected by the action"
        ),
        "after_value": fields.String(
            required=True,
            description="Value after the change"
        ),
        "attribute_name": fields.String(
            required=True,
            description="Name of the attribute that was changed"
        ),
        "before_value": fields.String(
            required=True,
            description="Value before the change"
        ),
        "crud_action": fields.String(
            required=True,
            description="The type of CRUD action performed (Create, Update, Delete)"
        ),
        "action_table": fields.String(
            required=True,
            description="Name of the affected table"
        ),
        "API_path": fields.String(
            required=True,
            description="The API endpoint path that was invoked"
        ),
        "log_type": fields.String(
            required=True,
            description="Log severity (e.g., SUCCESS, WARNING, ERROR)"
        ),
        "date_time": fields.DateTime(
            required=True,
            description="The date and time of the action"
        ),
        "log_message": fields.String(
            required=True,
            description="Detailed log message"
        ),
        "action_by_full_name": fields.String(
            description="Full name of the user who performed the action"
        ),
        "action_by_user_role": fields.String(
            description="Role of the user who performed the action"
        ),
        "managed_by_user_uuid": fields.String(
            description="UUID of the manager of the entity (if applicable)"
        ),
        "managed_by_full_name": fields.String(
            description="Full name of the manager of the entity (if applicable)"
        )
    }
)
@api.route("/<int:limit>")
class AuditLogList(Resource):
    @api.doc("list_latest_audit_logs")
    @api.marshal_list_with(audit_log_model)
    def get(self, limit):
        """Retrieve the latest audit log entries (by limit) with filtering based on user role"""
        # Get logs without applying the limit initially.
        # You may need to adjust get_latest_audit_logs() so that it returns more than "limit" records
        # if the filtering may remove some of them.
        result = get_latest_audit_logs()  # Remove passing limit here.
        if not result["success"]:
            api.abort(400, result["message"])

        logs = result["logs"]

        # Convert binary UUID fields to strings for each log entry.
        for log in logs:
            log.action_by_user_uuid = str(uuid.UUID(bytes=log.action_by_user_uuid))
            if log.action_to_uuid:
                log.action_to_uuid = str(uuid.UUID(bytes=log.action_to_uuid))
            if hasattr(log, "managed_by_user_uuid") and log.managed_by_user_uuid:
                log.managed_by_user_uuid = str(uuid.UUID(bytes=log.managed_by_user_uuid))

        current_user_id = g.user_id  # Assuming this is already in UUID string format

        # Apply role-based filtering.
        if g.user_role == "root":
            filtered_logs = logs
        elif g.user_role == "admin":
            filtered_logs = [
                log for log in logs
                if log.action_by_user_uuid == current_user_id or log.action_by_user_role == "agent"
            ]
        elif g.user_role == "agent":
            filtered_logs = [
                log for log in logs
                if log.action_table in ["Client", "Account"] and 
                   log.log_type != "CALLED" and 
                   log.managed_by_user_uuid == current_user_id
            ]
        else:
            filtered_logs = []

        # Apply the limit after filtering.
        limited_logs = filtered_logs[:limit]

        return limited_logs, 200


@api.route("/email/<string:client_uuid>/<int:limit>")
class AuditLogEmail(Resource):
    @api.doc("list_latest_audit_logs")
    @api.marshal_list_with(audit_log_model)
    def get(self, client_uuid, limit):
        """Retrieve the latest audit log entries (by limit) with filtering based on user role"""
        client_uuid_binary = uuid.UUID(client_uuid).bytes
        result = get_latest_email_logs_by_client_uuid(client_uuid_binary,limit)
        if not result["success"]:
            api.abort(400, result["message"])

        logs = result["logs"]

        # Convert binary UUID fields to strings for each log entry.
        for log in logs:
            log.action_by_user_uuid = str(uuid.UUID(bytes=log.action_by_user_uuid))
            if log.action_to_uuid:
                log.action_to_uuid = str(uuid.UUID(bytes=log.action_to_uuid))
            if log.managed_by_user_uuid:
                log.managed_by_user_uuid = str(uuid.UUID(bytes=log.managed_by_user_uuid))

        return logs, 200

@api.route("/getlogsbyclientuuid/<string:client_uuid>")
@api.response(400, "Audit logs not found")
@api.param("user_uuid", "The unique identifier (UUID) of the user")
class AuditLogByClient(Resource):
    @api.doc("get_audit_logs_by_user")
    @api.marshal_list_with(audit_log_model)
    def get(self, client_uuid):
        """Retrieve all audit logs for a given user UUID"""
        try:
            # Convert the provided user UUID string to binary (16-byte format).
            client_uuid_binary = uuid.UUID(client_uuid).bytes
        except Exception as e:
            api.abort(400, f"Invalid UUID: {e}")
        
        result = get_audit_logs_by_client_uuid(client_uuid_binary)
        if result["success"]:
            logs = result["logs"]
            if logs[0].managed_by_user_uuid != g.user_id and (g.user_role != "root" or g.user_role != "admin"):
                api.abort(401, "You do not have permission to view these logs.")
            for log in logs:
                log.action_by_user_uuid = str(uuid.UUID(bytes=log.action_by_user_uuid))
                #action_to_uuid could be null
                if log.action_to_uuid:
                    log.action_to_uuid = str(uuid.UUID(bytes=log.action_to_uuid))
                #action_by_full_name could be null
                if log.managed_by_user_uuid:
                    log.managed_by_user_uuid = str(uuid.UUID(bytes=log.managed_by_user_uuid))
            return logs, 200
        api.abort(400, result["message"])


@api.route("/getlogsbyaccountuuid/<string:account_uuid>")
@api.response(400, "Audit logs not found")
@api.param("user_uuid", "The unique identifier (UUID) of the user")
class AuditLogByAccount(Resource):
    @api.doc("get_audit_logs_by_user")
    @api.marshal_list_with(audit_log_model)
    def get(self, account_uuid):
        """Retrieve all audit logs for a given user UUID"""
        try:
            # Convert the provided user UUID string to binary (16-byte format).
            account_uuid_binary = uuid.UUID(account_uuid).bytes
        except Exception as e:
            api.abort(400, f"Invalid UUID: {e}")
        
        result = get_audit_logs_by_client_uuid(account_uuid_binary)
        if result["success"]:
            logs = result["logs"]
            if logs[0].managed_by_user_uuid != g.user_id and (g.user_role != "root" or g.user_role != "admin"):
                api.abort(401, "You do not have permission to view these logs.")
            for log in logs:
                log.action_by_user_uuid = str(uuid.UUID(bytes=log.action_by_user_uuid))
                #action_to_uuid could be null
                if log.action_to_uuid:
                    log.action_to_uuid = str(uuid.UUID(bytes=log.action_to_uuid))
                #action_by_full_name could be null
                if log.managed_by_user_uuid:
                    log.managed_by_user_uuid = str(uuid.UUID(bytes=log.managed_by_user_uuid))
            return logs, 200
        api.abort(400, result["message"])