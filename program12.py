import random


def otp_validator(func):
    def wrapper():
       
        otp = random.randint(100000, 999999)
        print(f"Generated OTP: {otp}")  
        
        user_otp = int(input("Enter the OTP: "))
        
        if user_otp == otp:
            print(" OTP Verified Successfully!")
            func()
        else:
            print(" Invalid OTP. Access Denied.")
    return wrapper


@otp_validator
def access_account():
    print("Welcome! You have successfully logged in.")


access_account()

