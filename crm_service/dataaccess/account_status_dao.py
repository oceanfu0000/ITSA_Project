from .models.models import AccountStatus

def get_all_account_status():
    account_status = AccountStatus.query.all()
    return {"success": True, "account_status": account_status}