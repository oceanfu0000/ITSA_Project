from flask_restx import Namespace, Resource, fields
from dataaccess.models.models import AccountType
from dataaccess.account_type_dao import *

api = Namespace("account_types", description="Account Type related operations")

# Define the account type model for Swagger
account_type_model = api.model(
    "AccountType",
    {
        "type": fields.String(
            readonly=True, description="The type of the account"
        ),
    },
)

@api.route("")
class AccountTypeList(Resource):
    @api.doc("list_account_types")
    @api.marshal_list_with(account_type_model)
    def get(self):
        """List all account types"""
        result =  get_all_account_types()
        if result["success"]:
            return result["account_type"]
        api.abort(400, result["message"])
