from bizlogic.extensions import db
from .models.models import RootAdmin, RootAdminView
from uuid import UUID

class RootAdminDAO:
    @staticmethod
    def get_root_admin():
        """
        Get the root admin from the database. Since there will only be one root admin,
        this will return that record.
        """
        # return RootAdminView.query.first()  # Assuming only one root admin exists
        return RootAdminView.query.all()
    
    @staticmethod
    def get_root_admin_by_uuid(user_uuid: str):
        """
        Fetch the root admin record based on a given UUID.
        
        :param user_uuid: The unique identifier for the root user.
        :return: The RootAdmin object if found, otherwise None.
        """
        try:
            # Convert string UUID to binary format
            binary_uuid = UUID(user_uuid).bytes
            return RootAdminView.query.filter_by(user_uuid=binary_uuid).first()
        except ValueError:
            # Handle invalid UUID format
            return None

    @staticmethod
    def set_session_token_by_uuid(user_uuid: str, new_session_token: str):
        """
        Set (update) the session_token for the root admin identified by user_uuid.
        
        :param user_uuid: The UUID of the root admin.
        :param new_session_token: The new session token value to set.
        :return: The updated RootAdmin object.
        :raises ValueError: If no root admin is found for the given UUID.
        """
        admin = RootAdminDAO.get_root_admin_by_uuid(user_uuid)
        if not admin:
            raise ValueError("Root admin with the specified UUID was not found.")
        
        # Update the session_token field.
        admin.session_token = new_session_token
        
        # Commit the change to the database.
        db.session.commit()
        return admin