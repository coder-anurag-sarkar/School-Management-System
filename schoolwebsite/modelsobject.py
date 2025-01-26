from django.contrib.auth.hashers import check_password  # Optional if you want to hash passwords
from .models import ErpLogin

def authenticate_erp_user(userid, password):
    try:
        # Retrieve the user object with the provided userid and password
        erp_user = ErpLogin.objects.filter(userid=userid, password= password)

        if erp_user:
            return erp_user  # Authentication successful, return the user object
        else:
            return None  # Authentication failed
    except ErpLogin.DoesNotExist:
        return None  # User not found