import decimal
import uuid
from flask import g
from flask_restx import Namespace, Resource, fields
from emailing.send_email import publish_email_request
from dataaccess.models.models import Account
from dataaccess.account_dao import *
from datetime import datetime
import binascii

api = Namespace("accounts", description="Account related operations")

# Define the account model for Swagger
account_model = api.model(
    "Account",
    {
        "account_uuid": fields.String(
            readonly=True,
            description="The account unique identifier (UUID)"
        ),
        "client_uuid": fields.String(
            required=True,
            description="The unique identifier of the client owning the account"
        ),
        "type": fields.String(
            required=True,
            description="The account type (e.g., checking, savings)"
        ),
        "status": fields.String(
            required=True,
            description="The status of the account (e.g., active, closed)"
        ),
        "opening_date": fields.String(
            readonly=True,
            description="The account opening date"
        ),
        "initial_deposit": fields.Float(
            required=True,
            description="The initial deposit amount for the account"
        ),
        "currency_code": fields.String(
            required=True,
            description="The currency code for the account (e.g., USD, EUR)"
        ),
        "branch_id": fields.String(
            required=True,
            description="The branch identifier where the account is held"
        ),
        "branch": fields.String(
            required=True,
            description="The branch name for the account"
        ),
        "client_full_name": fields.String(
            readonly=True,
            description="The full name of the client associated with the account"
        ),
        "managed_by_user_uuid": fields.String(
            readonly=True,
            description="The unique identifier of the user managing the account"
        ),
        "agent_full_name": fields.String(
            readonly=True,
            description="The full name of the agent managing the account"
        ),
    },
)

@api.route("")
class AccountList(Resource):
    @api.doc("list_accounts")
    @api.marshal_list_with(account_model)
    def get(self):
        """List all accounts"""
        result = get_all_accounts()
        if result["success"]:
            accounts = result["accounts"]
            for account in accounts:
                account.account_uuid = str(uuid.UUID(bytes=account.account_uuid))
                account.client_uuid = str(uuid.UUID(bytes=account.client_uuid))
                account.managed_by_user_uuid = str(uuid.UUID(bytes=account.managed_by_user_uuid))
            if g.user_role not in ("root", "admin"):
                # Filter out accounts not managed by the user
                accounts = [
                    account
                    for account in accounts
                    if account.managed_by_user_uuid == g.user_id
                ]
                return accounts
            return accounts
        api.abort(400, result["message"])

    @api.doc("create_account")
    @api.expect(account_model)
    @api.marshal_with(account_model, code=201)
    def post(self):
        """Create a new account"""
        data = api.payload
        accountid = str(uuid.uuid4())
        new_account = Account(
            account_uuid= uuid.UUID(accountid.replace('-', '')).bytes,
            client_uuid=uuid.UUID(data["client_uuid"].replace('-', '')).bytes,
            type=data["type"],
            status=data["status"],
            opening_date=datetime.now(),
            initial_deposit=decimal.Decimal(data["initial_deposit"]),
            currency_code=data["currency_code"],
            branch_id=data["branch_id"],
        )
        result = add_account(new_account)
        if result["success"]:
            #send email to client
            publish_email_request(
                get_email_by_account_uuid(uuid.UUID(accountid.replace('-', '')).bytes)['email'],
                "Bank Account Created",
                "Your bank account has been successfully created.",
                data["client_uuid"]
            )
            return new_account, 201
        api.abort(400, result["message"])


@api.route("/<account_uuid>")
@api.response(400, "Account not found")
@api.param("account_uuid", "The account unique identifier (UUID)")
class AccountResource(Resource):
    @api.doc("get_account")
    @api.marshal_with(account_model)
    def get(self, account_uuid):
        """Fetch an account given its unique identifier (UUID)"""
        result = get_account_by_id(uuid.UUID(account_uuid).bytes)
        if not result["success"]:
            api.abort(400, result["message"])
        account = result["account"]
        account.account_uuid = str(uuid.UUID(bytes=account.account_uuid))
        account.client_uuid = str(uuid.UUID(bytes=account.client_uuid))
        account.managed_by_user_uuid = str(uuid.UUID(bytes=account.managed_by_user_uuid))
        return account

    @api.doc("delete_account")
    @api.response(200, "Account marked as deleted")
    @api.response(400, "Account not found")
    def delete(self, account_uuid):
        """Soft delete an account by marking the deleted field as True"""
        result = delete_account(uuid.UUID(account_uuid).bytes)
        if result["success"]:
            #send email to client
            publish_email_request(
                get_email_by_account_uuid(uuid.UUID(account_uuid).bytes)['email'],
                "Bank Account Deleted",
                "Your bank account has been successfully deleted. Please contact us if you have any questions.",
                 get_account_by_id(uuid.UUID(account_uuid).bytes)['account'].client_uuid
            )
            return {"message": "Account marked as deleted"}, 200
        return {"message": result["message"]}, 400

    # double check if need update anot
@api.route("/byclientid/<string:client_uuid>")
@api.response(400, "Clients not found")
@api.param("client_uuid", "The UUID of the client")
class AccountbyClientUUIDResource(Resource):
    @api.doc("get_accounts_by_clientid")
    @api.marshal_list_with(account_model)
    def get(self, client_uuid):
        """Fetch all accounts managed by a specific client (UUID)"""
        result = get_accounts_by_clientid(uuid.UUID(client_uuid).bytes)
        if result["success"] and result["accounts"]:
            accounts = result["accounts"]
            if (len(accounts) == 0):
                accounts = []
            for account in accounts:
                account.account_uuid = str(uuid.UUID(bytes=account.account_uuid))
                account.client_uuid = str(uuid.UUID(bytes=account.client_uuid))
                account.managed_by_user_uuid = str(uuid.UUID(bytes=account.managed_by_user_uuid))
            return accounts
        api.abort(400, result.get("message", "No accounts found"))