# Program demonstrates the use of Mixins or mixin classes.
# These classes doesn't have constructors but does have attributes,
# and members which can be used in other classes after inheriting them.

from datetime import datetime

class DemoMixin():

    # no constructor initialization

    def mixin_method():
        current_timestamp = datetime.now() 


class UserProfile:
    def __init__(self, gender, city, state, country):
        self.gender = gender 
        self.city = city 
        self.state = state 
        self.country = country 

    def _generate_id(self):
        'Generates unique id for user.'
        pass


class User(UserProfile, DemoMixin):
    def __init__(self, email, password):
        super.init(self.gender, self.city, self.state, self.country)
        self.__email = email 
        self.__password = password

    def register_user(self):
        user_profile = UserProfile(self.gender, self.city, self.state, self.country)
        user_profile._generate_id()
        DemoMixin.mixin_method() 

if __name__ == "__main__":
    pass 


