from .models.models import Currency

def get_all_currency():
    currency = Currency.query.all()
    return {"success": True, "currency": currency}