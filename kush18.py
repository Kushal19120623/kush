
#inheritence
class user:
    def __init__(self,username):
            self.username =username
            
    def login(self):
        print(f"{self.username} logged in")

class admin(user):
    def delete_user(self):
        print("admin deleted the user")

a =admin("kush")

a.login()