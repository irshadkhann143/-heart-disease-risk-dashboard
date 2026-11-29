
"""Authentication helpers: validation, password hashing, register and login."""
import re
import bcrypt
from database.db import create_user, get_user
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,49}$")
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,20}$")
EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
def hash_password(password):
   """Return a salted bcrypt hash (bytes) of the password."""
   return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
def verify_password(password, password_hash):
   """Check a plain password against a stored bcrypt hash."""
   try:
     return bcrypt.checkpw(password.encode("utf-8"), password_hash)
   except (ValueError, TypeError):
     return False
def validate_signup(full_name, username, email, password, confirm_password):
   """Return a list of error messages (empty list means the input is valid)."""
   errors = []
   if not NAME_PATTERN.match(full_name.strip()):
      errors.append(
         "Full name must be 2-50 characters and contain only letters, "
         "spaces, dots, apostrophes or hyphens."
        )
   if not USERNAME_PATTERN.match(username.strip()):
      errors.append(
          "Username must be 3-20 characters: letters, numbers and underscore only."

        )
   if not EMAIL_PATTERN.match(email.strip()):
      errors.append("Please enter a valid email address.")
   if not 8 <= len(password) <= 64:
      errors.append("Password must be 8-64 characters long.")
   if not re.search(r"[A-Z]", password):
      errors.append("Password must contain at least one uppercase letter.")
   if not re.search(r"[a-z]", password):
      errors.append("Password must contain at least one lowercase letter.")
   if not re.search(r"[0-9]", password):
      errors.append("Password must contain at least one number.")
   if password != confirm_password:
      errors.append("Password and confirm password do not match.")
   return errors
def register_user(full_name, username, email, password, confirm_password):
   """Validate, hash the password and store the user. Returns (success, messages)."""
   errors = validate_signup(full_name, username, email, password, confirm_password)
   if errors:
      return False, errors
   success, message = create_user(
       full_name.strip(),
       username.strip().lower(),
       email.strip().lower(),
       hash_password(password),
    )
   return success, [message]
def login_user(identifier, password):
   """Check credentials. Returns (success, message, user_dict_or_None)."""
   if not identifier.strip() or not password:
     return False, "Please enter your username/email and password.", None
   user = get_user(identifier)
 # One generic message for both cases, so attackers cannot tell which part was wrong.
   if user is None or not verify_password(password, user["password_hash"]):
     return False, "Invalid username/email or password.", None
   return True, "Login successful.", user
