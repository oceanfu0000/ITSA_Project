import uuid
from flask import g
from flask_restx import Namespace, Resource, fields
from dataaccess.models.models import Client
from dataaccess.client_dao import *
from datetime import datetime
import boto3
from flask import request, send_file
from werkzeug.utils import secure_filename
import io

from emailing.send_email import publish_email_request

api = Namespace("clients", description="Client related operations")

# Define the client model for Swagger
client_model = api.model(
    "Client",
    {
        "client_uuid": fields.String(
            readonly=True,
            description="The client unique identifier (UUID)"
        ),
        "first_name": fields.String(
            required=True,
            description="The client's first name"
        ),
        "last_name": fields.String(
            required=True,
            description="The client's last name"
        ),
        "date_of_birth": fields.String(
            required=True,
            description="The client's date of birth"
        ),
        "gender": fields.String(
            required=True,
            description="The client's gender"
        ),
        "email": fields.String(
            required=True,
            description="The client's email address"
        ),
        "phone": fields.String(
            required=True,
            description="The client's phone number"
        ),
        "address": fields.String(
            required=True,
            description="The client's physical address"
        ),
        "city": fields.String(
            required=True,
            description="The client's city"
        ),
        "state": fields.String(
            required=True,
            description="The client's state"
        ),
        "country": fields.String(
            required=True,
            description="The client's country"
        ),
        "postal_code": fields.String(
            required=True,
            description="The client's postal code"
        ),
        "created_datetime": fields.String(
            readonly=True,
            description="The date and time when the client record was created"
        ),
        "created_by_user_uuid": fields.String(
            readonly=True,
            description="The UUID of the user who created this client record"
        ),
        "managed_by_user_uuid": fields.String(
            readonly=True,
            description="The UUID of the user managing this client record"
        ),
        "deleted": fields.Boolean(
            readonly=True,
            description="Indicates whether the client is deleted"
        ),
        "verified": fields.Boolean(
            required=True,
            description="Indicates if the client has been verified"
        ),
        "created_full_name": fields.String(
            readonly=True,
            description="The full name of the user who created the client record"
        ),
        "managed_full_name": fields.String(
            readonly=True,
            description="The full name of the user managing the client record"
        ),
        "client_full_name": fields.String(
            readonly=True,
            description="The full name of the client"
        ),
    },
)

file_upload_model = api.model('FileUpload', {
    'file_name': fields.String(required=True, description='Name of the uploaded file'),
    'file_type': fields.String(required=True, description='Type of the file'),
    'upload_datetime': fields.DateTime(readonly=True),
})

@api.route("")
class ClientList(Resource):
    @api.doc("list_clients")
    @api.marshal_list_with(client_model)
    def get(self):
        """List all clients"""
        # return {"message": f"{g.user_role}"}, 200
        print("g.user_id", g.user_id)
        print("g.user_role", g.user_role)
         # Retrieve the user ID stored in g from the before_request hook.
        result = get_all_clients()
        #change all uuid to string
        if result["success"]:
            clients = result["clients"]
            for client in clients:
                client.client_uuid = str(uuid.UUID(bytes=client.client_uuid))
                client.created_by_user_uuid = str(uuid.UUID(bytes=client.created_by_user_uuid))
                client.managed_by_user_uuid = str(uuid.UUID(bytes=client.managed_by_user_uuid))
                # client.message = f"{g.user_role} & {g.user_id}"
                # user_role = g.user_role
            if g.user_role not in ("root", "admin"):
                processed_clients = [
                    client for client in clients
                    if client.managed_by_user_uuid == g.user_id
                ]
                return processed_clients,200
            return clients,200
        api.abort(400, result["message"])

    @api.doc("create_client") #need send email
    @api.expect(client_model)
    @api.marshal_with(client_model, code=201)
    def post(self):
        """Create a new client"""
        data = api.payload
        clientid =  str(uuid.uuid4())
        new_client = Client(
            client_uuid=uuid.UUID((clientid.replace('-', ''))).bytes,
            first_name=data["first_name"],
            last_name=data["last_name"],
            date_of_birth=datetime.strptime(data["date_of_birth"], "%Y-%m-%d").date(),
            gender=data["gender"],
            email=data["email"],
            phone=data["phone"],
            address=data["address"],
            city=data["city"],
            state=data["state"],
            country=data["country"],
            postal_code=data["postal_code"],
            created_datetime=datetime.now(),
            created_by_user_uuid=  uuid.UUID(g.user_id).bytes,
            managed_by_user_uuid= uuid.UUID(g.user_id).bytes,
            deleted=0,
            verified=data["verified"] if "verified" in data else 0
        )
        result = add_client(new_client)
        if result["success"]:
            #send email here
            publish_email_request(
            data["email"], # to be changed
            "Your Client Account has been Created",
            "Your client account has been successfully created.",
            clientid
        )
            return new_client, 201
        api.abort(400, result["message"])


@api.route("/<string:client_uuid>")
@api.response(400, "Client not found")
@api.param("client_uuid", "The client unique identifier (UUID)")
class ClientResource(Resource):
    @api.doc("get_client")
    @api.marshal_with(client_model)
    def get(self, client_uuid):
        """Fetch a client given its unique identifier (UUID)"""
        result = get_client_by_id(uuid.UUID(client_uuid).bytes)
        if result["success"]:
            client = result["client"]
            client.client_uuid = str(uuid.UUID(bytes=client.client_uuid))
            client.created_by_user_uuid = str(uuid.UUID(bytes=client.created_by_user_uuid))
            client.managed_by_user_uuid = str(uuid.UUID(bytes=client.managed_by_user_uuid))
            return client
        api.abort(400, result["message"])

    @api.doc("delete_client") #need send email
    @api.response(200, "Client marked as deleted")
    @api.response(400, "Client not found")
    def delete(self, client_uuid):
        """Soft delete a client by marking the deleted field as True"""
        result = delete_client(uuid.UUID(client_uuid).bytes)
        if result["success"]:
            #send email here
            publish_email_request(
            get_email_by_client_uuid(uuid.UUID(client_uuid).bytes)['email'], 
            "Your Client Account has been Deleted",
            "Your client account has been successfully deleted. Please contact your agent for more information if not under your request.",
            client_uuid
        )
            return {"message": result["message"]}, 200
        api.abort(400, result["message"])

    @api.doc("update_client")# need send email
    @api.expect(client_model)
    @api.marshal_with(client_model)
    def put(self, client_uuid):
        """Update a client's information"""
        data = api.payload  # Get the data from the request payload
        # managed_full_name
        data["managed_by_user_uuid"] = uuid.UUID(data["managed_by_user_uuid"]).bytes
        
        # Call the update_client function
        result = update_client(uuid.UUID(client_uuid).bytes, data)

        if result["success"]:
            #send email here
            publish_email_request(
            get_email_by_client_uuid(uuid.UUID(client_uuid).bytes)['email'],
            "Your Client Account has been Updated",
            "Your client account has been successfully updated.",
            client_uuid
        )
            client = result["client"]
            client.client_uuid = str(uuid.UUID(bytes=client.client_uuid))
            client.created_by_user_uuid = str(uuid.UUID(bytes=client.created_by_user_uuid))
            client.managed_by_user_uuid = str(uuid.UUID(bytes=client.managed_by_user_uuid))
            return client
        api.abort(400, result["message"])

@api.route("/client_verify/<string:client_uuid>/<string:verified>")
@api.param("client_uuid", "The client unique identifier (UUID)")
@api.param("verified", "The verification status to set (true/false)")
@api.response(200, "Client verify status updated")
@api.response(400, "Client not found")
class ClientVerifyResource(Resource):
    @api.doc("client_verify")
    @api.marshal_with(client_model)
    def put(self, client_uuid, verified): #need send email
        """Update client verification status"""
        # Convert string 'true'/'false' to boolean
        verified_bool = verified.lower() == 'true'
        
        # Update the client using the existing update_client function
        result = update_client(
            uuid.UUID(client_uuid).bytes,
            {"verified": verified_bool}
        )

        if not result["success"]:
            #send email here
            publish_email_request(
            get_email_by_client_uuid(uuid.UUID(client_uuid).bytes)['email'],
            f"Your Client Account Verification Status has been {verified_bool}",
            "Your client account verification status has been successfully updated.",
            client_uuid
        )
            api.abort(400, result["message"])

        client = result["client"]
        # Convert UUIDs to string format for response
        client.client_uuid = str(uuid.UUID(bytes=client.client_uuid))
        client.created_by_user_uuid = str(uuid.UUID(bytes=client.created_by_user_uuid))
        client.managed_by_user_uuid = str(uuid.UUID(bytes=client.managed_by_user_uuid))
        
        return client

@api.route("/<string:client_uuid>/files")
@api.param("client_uuid", "The client unique identifier (UUID)")
class ClientFiles(Resource):
    @api.doc("upload_client_file")
    @api.response(201, "File uploaded successfully")
    @api.response(400, "Invalid file")
    def post(self, client_uuid):
        """Upload a file for a specific client"""
        if 'file' not in request.files:
            api.abort(400, "No file provided")
        
        file = request.files['file']
        if file.filename == '':
            api.abort(400, "No file selected")

        if file:
            try:
                # Upload file to S3
                s3_client = boto3.client('s3')
                filename = secure_filename(file.filename)
                file_key = f"{client_uuid}/{filename}"
                
                s3_client.upload_fileobj(
                    file,
                    "cs301-t3-store-crm-documents",
                    file_key
                )

                # Update client's verified status to false
                response = update_client(
                    uuid.UUID(client_uuid).bytes,
                    {"verified": False}
                )
                if not response["success"]:
                    api.abort(400, response["message"])
                
                #send email here
                publish_email_request(
                get_email_by_client_uuid(uuid.UUID(client_uuid).bytes)['email'],
                "Your Client Account has been Updated, File Uploaded",
                "Your client account has been successfully updated and a file has been uploaded.",
                client_uuid
            )
                return {
                    "message": "File uploaded successfully",
                    "file_name": filename,
                    "file_key": file_key
                }, 201
            except Exception as e:
                api.abort(500, f"Error uploading file: {str(e)}")

    @api.doc("list_client_files")
    def get(self, client_uuid):
        """List all files for a specific client"""
        try:
            s3_client = boto3.client('s3')
            response = s3_client.list_objects_v2(
                Bucket="cs301-t3-store-crm-documents",
                Prefix=f"{client_uuid}/"
            )
            
            files = []
            if 'Contents' in response:
                for obj in response['Contents']:
                    files.append({
                        "file_name": obj['Key'].split('/')[-1],
                        "file_key": obj['Key'],
                        "size": obj['Size'],
                        "last_modified": obj['LastModified'].isoformat()
                    })
            
            return {"files": files}, 200
        except Exception as e:
            api.abort(500, f"Error listing files: {str(e)}")

@api.route("/<string:client_uuid>/files/<path:file_key>")
@api.param("client_uuid", "The client unique identifier (UUID)")
@api.param("file_key", "The file key in S3")
class ClientFile(Resource):
    @api.doc("get_client_file")
    def get(self, client_uuid, file_key):
        """Get a specific file for a client"""
        try:
            s3_client = boto3.client('s3')
            
            # Ensure the file belongs to the correct client
            if not file_key.startswith(f"{client_uuid}/"):
                api.abort(401, "Access denied")
            
            # Get file from S3
            file_obj = s3_client.get_object(
                Bucket="cs301-t3-store-crm-documents",
                Key=file_key
            )
            
            # Create a file-like object to send
            file_data = io.BytesIO(file_obj['Body'].read())
            
            return send_file(
                file_data,
                download_name=file_key.split('/')[-1],
                mimetype=file_obj['ContentType']
            )
        except Exception as e:
            api.abort(500, f"Error retrieving file: {str(e)}")