from flask_restx import Namespace, Resource, fields
from flask import g
from dataaccess.models.models import User
from dataaccess.user_dao import *
from datetime import datetime
import uuid
import os
import boto3

api = Namespace("users", description="User related operations")

# Define the user model for Swagger
user_model = api.model(
    "User",
    {
        "user_uuid": fields.String(
            readonly=True, 
            description="The user unique identifier (UUID)"
        ),
        "first_name": fields.String(
            required=True, 
            description="The user's first name"
        ),
        "last_name": fields.String(
            required=True, 
            description="The user's last name"
        ),
        "email": fields.String(
            required=True, 
            description="The user's email address"
        ),
        "created_datetime": fields.String(
            readonly=True, 
            description="The date and time when the user account was created"
        ),
        "created_by_uuid": fields.String(
            readonly=True, 
            description="The unique identifier of the user who created this account"
        ),
        "user_role": fields.String(
            required=True, 
            description="The user's role"
        ),
        "deleted": fields.Boolean(
            readonly=True, 
            description="Indicates whether the user is deleted"
        ),
        "created_full_name": fields.String(
            readonly=True, 
            description="The full name of the user who created this record"
        )
        ,"user_full_name": fields.String(
            readonly=True, 
            description="The full name of the user"
        ),
    },
)

USER_POOL_ID = os.getenv("USER_POOL_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
REGION_NAME = os.getenv("REGION_NAME")
client = boto3.client("cognito-idp", region_name=REGION_NAME,
    aws_access_key_id= os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key= os.getenv("AWS_SECRET_ACCESS_KEY"))


@api.route("")
class UserList(Resource):
    @api.doc("list_users")
    @api.marshal_list_with(user_model)
    def get(self):
        """List all users"""
        result = get_all_users()  # Assume this returns a dict with "success" and "users" keys
        if result["success"]:
            users = result["users"]
            # Process each user to convert UUID fields
            
            for user in users:
                # print(user.managed_full_name)
                user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
                user.created_by_uuid = str(uuid.UUID(bytes=user.created_by_uuid))
            
            # If the logged-in user's role is admin, only return agent users.
            # For root users, all users are returned.
            processuser = []
            if g.user_role == "admin":
                processuser = [
                    user for user in users if user.user_role == "agent"
                ]
            
                return processuser, 200
            return users, 200
        
        # If no users are found or there is an error, abort with a 400
        api.abort(400, result["message"])

    @api.doc("create_user")
    @api.expect(user_model)
    @api.marshal_with(user_model, code=201)
    def post(self):
        """Create a new user"""
        data = api.payload
        # poolData = {USER_POOL_ID, CLIENT_ID}
        if g.user_role == "admin" and (data["user_role"] == "admin" or data["user_role"] == "root"):
            api.abort(400, "Admin or root users cannot be created by admin")

        username = data["email"]
        email = data["email"]
        password = data["password"]
        response = client.admin_create_user(
            UserPoolId=USER_POOL_ID,
            Username=username,
            UserAttributes=[
                {"Name": "email", "Value": email},
                {"Name": "email_verified", "Value": "true"},
            ],
            TemporaryPassword=password,
            MessageAction="SUPPRESS",  # Prevents default Cognito email
        )
        new_user = User(
            user_uuid=uuid.UUID((str(response['User']['Attributes'][2]['Value']).replace('-', ''))).bytes,
            # user_uuid=uuid.UUID((str(data["created_by_uuid"]).replace('-', ''))).bytes,
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            created_datetime=datetime.now(),
            created_by_uuid=uuid.UUID(g.user_id).bytes,
            user_role=data["user_role"],
            deleted=False
        )

        result = add_user(new_user)
        if result["success"]:
            #new_user.uuid #what the fuck is this kevin
            return new_user, 201
        api.abort(400, result["message"])



@api.route("/<string:user_uuid>")
@api.response(400, "User not found")
@api.param("user_uuid", "The user unique identifier (UUID)")
class Users(Resource):
    @api.doc("get_user")
    @api.marshal_with(user_model)
    def get(self, user_uuid):
        """Fetch a user given its unique identifier (UUID)"""
        result = get_user_by_id(uuid.UUID(user_uuid).bytes)
        if result["success"]:
            user = result["user"]
            user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
            user.created_by_uuid = str(uuid.UUID(bytes=user.created_by_uuid))
            return user
        api.abort(400, result["message"])

    @api.doc("delete_user")
    @api.response(200, "User marked as deleted")
    @api.response(400, "User not found")
    def delete(self, user_uuid):
        """Soft delete a user by marking the deleted field as True"""
        # cannot be delete if they got client under them.
        result = delete_user(uuid.UUID(user_uuid).bytes)
        if result["success"]:
            return {"message": result["message"]}, 200
        api.abort(400, result["message"])

    # @api.doc("disable_user")
    # @api.response(200, "User disabled successfully")
    # @api.response(400, "User not found")
    # def disable(self, user_uuid):
    #     """Disable a user by marking the deleted field as True or another relevant field (e.g., active=False)"""
    #     result = disable_user(user_uuid)  # You will need to implement this function
    #     if result["success"]:
    #         return {"message": result["message"]}, 200
    #     api.abort(400, result["message"])

    @api.doc("update_user")
    @api.expect(user_model)
    @api.marshal_with(user_model)
    def put(self, user_uuid):
        """Update a user's information"""
        data = api.payload  # Get the data from the request payload
        if g.user_role == "admin" and (data["user_role"] == "admin" or data["user_role"] == "root"):
                    api.abort(400, "Admin or root users cannot be created by admin")
        # Call the update_user function
        result = update_user(uuid.UUID(user_uuid).bytes, data)

        if result["success"]:
            user = result["user"]
            user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
            return result["user"]
        api.abort(400, result["message"])

@api.route("/profile")
@api.response(400, "User not found")
class UserProfile(Resource):
    @api.doc("get_profile")
    @api.marshal_with(user_model)
    def get(self):
        """Fetch the profile of the logged-in user"""
        try:
            # Convert g.user_id (assumed to be a UUID string, e.g., with dashes) to binary.
            user_uuid_binary = uuid.UUID(g.user_id).bytes
        except Exception as e:
            api.abort(400, f"Invalid user id: {e}")

        result = get_user_by_id(user_uuid_binary)
        if result["success"]:
            user = result["user"]
            # Convert binary UUID fields to string.
            user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
            user.created_by_uuid = str(uuid.UUID(bytes=user.created_by_uuid))
            return user
        api.abort(400, result["message"])

    @api.doc("update_profile")
    @api.expect(user_model)
    @api.marshal_with(user_model)
    def put(self):
        """Update a user's information"""
        data = api.payload  # Get the data from the request payload
        if g.user_role == "admin" and (data["user_role"] == "admin" or data["user_role"] == "root"):
                    api.abort(400, "Admin or root users cannot be created by admin")
        # Call the update_user function
        user_uuid_binary = uuid.UUID(g.user_id).bytes
        result = update_user(user_uuid_binary, data)

        if result["success"]:
            user = result["user"]
            user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
            return result["user"]
        api.abort(400, result["message"])
    


@api.route("/getAgentDropdown")
@api.response(400, "User not found")
class UserProfile(Resource):
    @api.doc("get_agentdropdown")
    @api.marshal_with(user_model)
    def get(self):
        result = get_all_users()  # Assume this returns a dict with "success" and "users" keys
        if result["success"]:
            users = result["users"]
            # Process each user to convert UUID fields
            
            for user in users:
                # print(user.managed_full_name)
                user.user_uuid = str(uuid.UUID(bytes=user.user_uuid))
            
            return users, 200
        
        # If no users are found or there is an error, abort with a 400
        api.abort(400, result["message"])