class Role: #We need a role class since arcane allows some role to have xp boosts and so can take them into consideration for a more accurate result

    Level_roles = [] #list of roles which are given at specific levels
    Non_level_roles = [] #list of roles which are not given at specific levels but provide an xp boost

    def __init__(self, rolename:str, xpboost:float):
        self.rolename = rolename #name of the role in the server
        self.xpboost = xpboost #xp boost in decimal(10%=0.1)

    @property
    def get_name(self): #method to obtain the name of the role
        return self.rolename
    
    @property
    def get_boost(self): #method to obtain the role's xp boost
        return self.xpboost
    
    def get_all(self): #method to obtain all the role's attributes
        result = {
            "rolename":self.rolename,
            "xpboost":self.xpboost,
            }
        
        return result



    @staticmethod
    def empty_lists(): #method to empty the level and non-level role lists
        Role.Level_roles = []
        Role.Non_level_roles = []

    @staticmethod #adapted for the role
    def find_largest_boost(role_list):
        #this function finds the largest role boost in a list of role objects
        if not role_list:  # Handle empty list case
            return 0
        
        largest_so_far = role_list[0].xpboost  # Assume the first element is the largest initially
        for role in role_list:
            if role.xpboost > largest_so_far:
                largest_so_far = role.xpboost
        return largest_so_far


    def __str__(self):
        return f'{self.rolename}'

class LevelRole(Role):
    def __init__(self,rolename:str, xpboost:float, levelgranted:int):
        super().__init__(rolename,xpboost)
        self.levelgranted = levelgranted #level at which the role is given
        Role.Level_roles.append(self) #add the role to the level roles list

    @property
    def get_level(self): #method to obtain the level at which the role is given
        return self.levelgranted
    
    
    def get_all(self): #method to obtain all the role's attributes
        result = {
            "rolename":self.rolename,
            "xpboost":self.xpboost,
            "levelgranted": self.levelgranted,
            }
        return result
    
    @staticmethod
    def deserialize(role_data:dict) -> LevelRole:
        return LevelRole(
            role_data['rolename'],
            role_data['xpboost'],
            role_data['levelgranted'],
        )

    def __str__(self):
        return f'{self.rolename}'
    
class NonLevelRole(Role):
    def __init__(self,rolename:str,xpboost:float):
        super().__init__(rolename,xpboost)
        Role.Non_level_roles.append(self) #add the role to the non-level roles list

    @staticmethod
    def deserialize(role_data:dict) -> NonLevelRole:
        return NonLevelRole(
            role_data['rolename'],
            role_data['xpboost'],
        )


    def __str__(self):
        return f'{self.rolename}'

