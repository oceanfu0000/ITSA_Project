from .models.models import Branch

def get_all_branches():
    branch = Branch.query.all()
    return {"success": True, "branch": branch}