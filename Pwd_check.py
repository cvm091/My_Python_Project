password_policy="""
1. The password should be at least 8 characters long.
2.Contains both uppercase and lowercase letters.
3.Contains at least one digit [0-9].
4. Contains at least one special character [ !, @, #, $, %]"""

password=input('Enter your Password: ')
strong_password=(any(char.isdigit() for char in password)
                 and any(char.isupper() for char in password)
                 and any(char.islower() for char in password)
                 and any(char in '!@#$%' for char in password)
                 and len(password)==8
                 )
if strong_password:
    print(True)
else:
    print(False,password_policy)