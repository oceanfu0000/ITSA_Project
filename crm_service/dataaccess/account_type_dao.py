from .models.models import AccountType

def get_all_account_types():
    account_type = AccountType.query.all()
    return {"success": True, "account_type": account_type}