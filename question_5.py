class AccountLockError(Exception):
    pass

class LoginSystem:
    __password = "python123"
    __attempts = 3

    def login(self, password):
        if self.__attempts <= 0:
            raise AccountLockError("account is locked due to fail attempt")
        
        if password == self.__password:
            print("Login successfully")
        else:
            self.__attempts -= 1
            print(f"Incorrect password. {self.__attempts} attempts remaining.")

            if self.__attempts <= 0:
                raise AccountLockError("Account is locked due to meny attenmpt")  

user = LoginSystem()
try:    
    user.login("adb")
    user.login("123")
    user.login("pass")
except AccountLockError as e:
    print(e)