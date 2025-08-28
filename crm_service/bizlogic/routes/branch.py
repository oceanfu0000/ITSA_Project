from flask_restx import Namespace, Resource, fields
from dataaccess.models.models import Branch
from dataaccess.branch_dao import *

api = Namespace("branches", description="Branch related operations")

# Define the branch model for Swagger
branch_model = api.model(
    "Branch",
    {
        "branch_id": fields.Integer(
            readonly=True, description="The unique identifier of the branch"
        ),
        "branch": fields.String(
            required=True, description="The name of the branch"
        ),
    },
)

@api.route("")
class BranchList(Resource):
    @api.doc("list_branches")
    @api.marshal_list_with(branch_model)
    def get(self):
        """List all branches"""
        result = get_all_branches()
        if result["success"]:
            return result["branch"]
        api.abort(400, result["message"])
