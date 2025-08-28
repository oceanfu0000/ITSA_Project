from datetime import datetime
import os
import uuid
import boto3
from flask import Flask, jsonify, request, redirect, g, make_response

# from flask_cors import CORS
from flask_restx import Api, Resource, Namespace
from bizlogic.config import Config
from bizlogic.extensions import db, init_db
from dataaccess.log_dao import add_audit_log
from dataaccess.user_dao import get_user_by_id
from dataaccess.models.models import AuditLog
import jwt

# Import the namespaces from the routes
from bizlogic.routes.accounts import api as accounts_ns
from bizlogic.routes.accountstatus import api as accountstatus_ns
from bizlogic.routes.accounttypes import api as accounttypes_ns
from bizlogic.routes.branch import api as branch_ns
from bizlogic.routes.clients import api as clients_ns
from bizlogic.routes.currency import api as currency_ns
from bizlogic.routes.users import api as users_ns
from bizlogic.routes.logs import api as logs_ns

from uuid import UUID
import secrets 
import hashlib
import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create a namespace for login
login_ns = Namespace("login", description="Login Redirect")


@login_ns.route("")
class Login(Resource):
    def get(self):
        return redirect("https://www.itsag1t3.com", code=302)
        

logout_ns = Namespace("logout", description="Logout clear cookies")
@logout_ns.route("")
class Logout(Resource):
    def get(self):
        response = make_response(jsonify({'status': 'logged out'}))
        # Clear ALB auth cookies
        # response.set_cookie('AWSELBAuthSessionCookie-0', path='/', max_age=-3600)
        # response.set_cookie('AWSELBAuthSessionCookie-1', path='/', max_age=-3600)
        # response.set_cookie('AWSALBAuthNonce', path='/', max_age=-3600)
        response.set_cookie('AWSELBAuthSessionCookie-0', "empty", max_age=-3600)
        response.set_cookie('AWSELBAuthSessionCookie-1', "empty", max_age=-3600)
        response.set_cookie('AWSALBAuthNonce', "empty", max_age=-3600)
        response.set_cookie('session_token', "empty", max_age=-3600)
        # Important: stop caching
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response

# Create a namespace for health check
health_ns = Namespace("health", description="Health check endpoint")


@health_ns.route("")
class HealthCheck(Resource):
    def get(self):
        """Health check endpoint"""
        return {"status": "healthy"}, 200


# Create a namespace for testing OIDC data (for testing purposes only)
GetOIDC_ns = Namespace("get-oidc-data", description="Get aws oidc data")


@GetOIDC_ns.route("")
class GetOIDC(Resource):
    def get(self):
        """Display for testing x-amzn-oidc-data"""
        oidc = request.headers.get("x-amzn-oidc-data")
        nonce = request.headers.get("AWSALBAuthNonce")
        sess0 = request.headers.get("AWSELBAuthSessionCookie-0")
        sess1 = request.headers.get("AWSELBAuthSessionCookie-1")
        cookie = request.headers.get("Cookie")
        return {
            "oidc": oidc,
            "nonce": nonce,
            "sess0": sess0,
            "sess1": sess1,
            "cookie": cookie,
        }, 200


################# TEsts
from dataaccess.root_admin_dao import RootAdminDAO
root_ns = Namespace("root")

@root_ns.route("/login")
class RootLogin(Resource):
    def post(self):
        try:
            # Get password from request body
            data = request.get_json()
            if not data or 'password' not in data:
                return {'error': 'Password is required'}, 400

            submitted_password = data['password']
            
            admin = RootAdminDAO.get_root_admin_by_uuid(g.user_id)
            if not admin:
                return {'error': 'Root admin not found'}, 400

            stored_password = admin.password
            stored_salt = admin.salt

            # Hash the submitted password with the stored salt
            hashed_password = hashlib.sha256((stored_salt + submitted_password).encode()).hexdigest()

            # Compare hashed passwords
            if hashed_password != stored_password:
                return {'error': 'Invalid password'}, 401
            
            # Generate new session token
            new_session_token = secrets.token_hex(32)  # 64 characters long
            
            # Update session token in database
            admin = RootAdminDAO.set_session_token_by_uuid(
                str(UUID(bytes=admin.user_uuid)), 
                new_session_token
            )
            
            return jsonify({
                'status': 'success',
                'session_token': admin.session_token if admin.session_token else None
            })
        except Exception as e:
            return {'error': str(e)}, 500

# @root_ns.route("")
# class Root(Resource):
#     def get(self):
#         """Get all root admin information"""
#         try:
#             root_admins = RootAdminDAO.get_root_admin()
#             return jsonify([{
#                 'user_uuid': str(UUID(bytes=admin.user_uuid)) if admin.user_uuid else None,
#                 'session_token': admin.session_token if admin.session_token else None,
#                 'password': admin.password if admin.password else None,
#                 'salt': admin.salt if admin.salt else None
#             } for admin in root_admins])
#         except Exception as e:
#             return {'error': str(e)}, 500
# @root_ns.route("/<string:uuid>")
# class RootByUUID(Resource):
#     def get(self, uuid):
#         """Get root admin by UUID"""
#         try:
#             admin = RootAdminDAO.get_root_admin_by_uuid(uuid)
#             if not admin:
#                 return {'error': 'Not root: ' + uuid}, 400
            
#             return jsonify({
#                 'user_uuid': str(UUID(bytes=admin.user_uuid)) if admin.user_uuid else None,
#                 'session_token': admin.session_token if admin.session_token else None
#             })
#         except Exception as e:
#             return {'error': str(e)}, 500

#     def put(self, uuid):
#         """Update session token for root admin"""
#         try:
#             data = request.get_json()
#             if not data or '' not in data:
#                 return {'error': 'session_token is required'}, 400

#             admin = RootAdminDAO.set_session_token_by_uuid(uuid, data['session_token'])
#             return jsonify({
#                 'user_uuid': str(UUID(bytes=admin.user_uuid)) if admin.user_uuid else None,
#                 'message': 'Session token updated successfully'
#             })
#         except ValueError as ve:
#             return {'error': str(ve)}, 400
#         except Exception as e:
#             return {'error': str(e)}, 500
###################

# Flag to control whether to initialize the database
USE_DB = True  # Set this to False if you do not have a database yet

# AWS Cognito configuration using environment variables
USER_POOL_ID = os.getenv("USER_POOL_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
REGION_NAME = os.getenv("REGION_NAME")
client = boto3.client(
    "cognito-idp",
    region_name=REGION_NAME,
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
)


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS
    # CORS(app)

    # Initialize the API
    # Swagger UI will be at /crm-api/v1/swagger
    api = Api(app, doc="/swagger", prefix="/crm-api/v1")
    api.add_namespace(accounts_ns)
    api.add_namespace(accountstatus_ns)
    api.add_namespace(accounttypes_ns)
    api.add_namespace(branch_ns)
    api.add_namespace(clients_ns)
    api.add_namespace(currency_ns)
    api.add_namespace(users_ns)
    api.add_namespace(logs_ns)
    api.add_namespace(health_ns, path="/health")
    api.add_namespace(GetOIDC_ns, path="/get-oidc-data")
    api.add_namespace(login_ns, path="/login")
    api.add_namespace(logout_ns, path="/logout")
    api.add_namespace(root_ns, path="/root")

    if USE_DB:
        # Initialize the database with the app if USE_DB is True
        init_db(app)

    # Move the before_request handler here
    @app.before_request
    def before_every_request():
        # List paths that bypass token validation.

        excluded_paths = (
            "/crm-api/v1/health",
            "/crm-api/v1/login",
            "/swagger",
            "/crm-api/v1/swagger.json",
            "/crm-api/v1/logout"
        )

        # Check if the request path should be excluded.
        if request.path in excluded_paths or request.path.startswith("/swaggerui/"):
            return None

        # Retrieve token from header.
        token = request.headers.get("x-amzn-oidc-data")
        if not token:
            return jsonify({"error": "x-amzn-oidc-data not found"}), 401

        try:
            payload = jwt.decode(token, options={"verify_signature": False})
        except Exception as e:
            return jsonify({"error": "Invalid token"}), 401

        # Get user id from payload and store it.
        userid = payload.get("sub")
        if not userid:
            return jsonify({"error": "User ID missing in token"}), 401

        g.user_id = userid

        # Lookup the user in the database.
        user_result = get_user_by_id(uuid.UUID(userid.replace("-", "")).bytes)
        if not user_result.get("success"):
            return jsonify({"error": "not authorized - user does not exist"}), 401

        user = user_result["user"]
        if(user.deleted):
            Logout.get()
            return jsonify({"error": "not authorized - user is deleted"}), 401
        g.user_role = user.user_role

        # Create a baseline audit log entry.
        log_data = AuditLog(
            action_by_user_uuid=uuid.UUID(userid.replace("-", "")).bytes,
            API_path=f"{request.method} | {request.path}",
            log_type="CALLED",
            date_time=datetime.now(),
        )

        def unauthorized(msg=""):
            """Helper to log and return an unauthorized response."""
            log_data.log_type = "ERROR"
            log_data.log_message = "not authorized"
            add_audit_log(log_data)
            return jsonify({"error": "not authorized - " + msg}), 401

        # Special case: Root admin must have session_token cookie set
        if request.path == "/crm-api/v1/root/login" or request.path == "/crm-api/v1/get-oidc-data" or request.path == "/crm-api/v1/users/profile":
            return None
        if g.user_role == 'root':
            session_token = request.cookies.get('session_token')
            if not session_token:
                return unauthorized("No session token provided")
            
            # Get root admin from database
            admin = RootAdminDAO.get_root_admin_by_uuid(g.user_id)
            if not admin:
                return unauthorized("Root admin not found")
            
            # Verify session token matches
            if admin.session_token != session_token:
                return unauthorized("Invalid session token")

        # Special case: Only agent allowed to call /crm-api/v1/users/getAgentDropdown.
        if request.path == "/crm-api/v1/users/getAgentDropdown":
            if g.user_role != "agent":
                return unauthorized("Only agents allowed to access this endpoint")
            else:
                log_data.log_message = "Agent dropdown accessed"
                add_audit_log(log_data)
                return None
            # Otherwise, continue processing (audit log will be recorded below).

        # Authorization logic:
        # For endpoints under "accounts" or "clients": if the user is root/admin, only allow GET.
        if request.path.startswith(("/crm-api/v1/accounts", "/crm-api/v1/clients")):
            if g.user_role in ("root", "admin") and request.method != "GET":
                return unauthorized()

        # For endpoints under "users":
        if request.path.startswith("/crm-api/v1/users"):
            # Allow profile retrieval.
            if request.path != "/crm-api/v1/users/profile" and g.user_role not in ("root", "admin"):
                return unauthorized()

        # Record the audit log for successful calls and let the request proceed.
        add_audit_log(log_data)
        return None


    return app


def init_db_and_run():
    app = create_app()
    # Run the app
    app.run(host="0.0.0.0", port=80)


if __name__ == "__main__":
    init_db_and_run()
