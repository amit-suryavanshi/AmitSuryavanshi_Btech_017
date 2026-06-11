class UnderAgeError(Exception):
    pass

class InvalidAgeError(Exception):
    pass

class AgeVerification:
    def set_age(self,age):
        try:
            if age < 0:
                raise ValueError("age cannot be negative")
            if age < 18:
                raise UnderAgeError("age is less then 18")
            if age>100:
                raise InvalidAgeError("Age cant pe possible")
            else:
                print("Valid age")

        except ValueError as ve:
            print("ValueError:", ve)

        except UnderAgeError as ue:
            print("UnderAgeError:", ue)

        except InvalidAgeError as ie:
            print("InvalidAgeError:", ie)

        finally:
            print("Age verification completed.")

obj = AgeVerification()
obj.set_age(-5)
obj.set_age(15)
obj.set_age(120)
obj.set_age(25)