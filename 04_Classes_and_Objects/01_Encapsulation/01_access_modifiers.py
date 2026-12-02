
class User():

    def __init__(self, username, email, password):
        self.username = username    # public
        self._email = email         # protected 
        self.__password = password  # private

    def __str__(self):
        return f"User details are: username - {self.username}, email - {self._email}, password - {self.__password}"


if __name__ == "__main__":
    user01 = User("irfan_123", "irfan@gmail.com", "password1234")

# below two statement will print results
print(user01.username)
print(user01._email)
# this will throw error
print(user01.__password)

# the __str__ can print all the attributes.
print(user01)