from flask_restx import Namespace, Resource, fields
from dataaccess.models.models import AccountStatus
from dataaccess.account_status_dao import *

api = Namespace("account_statuses", description="Account Status related operations")

# Define the account status model for Swagger
account_status_model = api.model(
    "AccountStatus",
    {
        "status": fields.String(
            readonly=True, description="The status of the account"
        ),
    },
)

@api.route("")
class AccountStatusList(Resource):
    @api.doc("list_account_statuses")
    @api.marshal_list_with(account_status_model)
    def get(self):
        """List all account statuses"""
        result =  get_all_account_status()
        if result["success"]:
            return result["account_status"]
        api.abort(400, result["message"])        
    
