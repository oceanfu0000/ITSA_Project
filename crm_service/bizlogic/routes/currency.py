from flask_restx import Namespace, Resource, fields
from dataaccess.models.models import Currency
from dataaccess.currency_dao import *

api = Namespace("currencies", description="Currency related operations")

# Define the currency model for Swagger
currency_model = api.model(
    "Currency",
    {
        "name": fields.String(
            required=True, description="The name of the currency"
        ),
        "code": fields.String(
            readonly=True, description="The currency code (3-letter)"
        ),
        "symbol": fields.String(
            required=True, description="The symbol of the currency"
        ),
    },
)

@api.route("")
class CurrencyList(Resource):
    @api.doc("list_currencies")
    @api.marshal_list_with(currency_model)
    def get(self):
        """List all currencies"""
        result = get_all_currency()
        if result["success"]:
            return result["currency"]
        api.abort(400, result["message"])
    
    
