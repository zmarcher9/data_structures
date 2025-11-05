import hashlib
# Dictionary to store usernames and their corresponding hashed passwords
password_table = {}
#Function to hash a plain text password using SHA-2256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
#Function to save a new user's passwrod
def save_password(username, password):
    if username in password_table:
        return "Username already exists." #Prevents overwriting existing users
    password_table[username] = hash_password(password) # Stores hash password
    return "Password saved successfully."
# Checks if a password matches the stored for a username
def compare_password(username, password):
    if username not in password_table:
        return False
    return password_table[username] == hash_password(password)
#Changing a user's password after verifying current password
def change_password(username, current_password, new_password): 
    if not compare_password(username, current_password):
        return "Current password is incorrect."
    password_table[username] = hash_password(new_password) #Updates new password
    return "Password changed successfully."
#Example and testing
print(save_password("alice", "mypassword"))
print(compare_password("alice", "mypassword"))
print(change_password("alice", "wrong", "newpass"))
print(change_password("alice", "mypassword", "newpass"))
print(compare_password("alice", "newpass"))