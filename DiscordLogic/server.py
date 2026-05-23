from DiscordLogic.ArcaneSettings import Settings, XPSettings, VoiceXP
from DiscordLogic.roles import Role, LevelRole, NonLevelRole


class Server:
    def __init__(self, def_settings=Settings(), message_settings = XPSettings(), 
                 voice_settings = VoiceXP(), Level_roles_list:list[LevelRole]=[], 
                 Non_level_roles_list:list[NonLevelRole] = []):
        self.server_name = "MyServer"
        self.def_settings = def_settings #class obejct | Settings
        self.message_settings = message_settings #class object | XP settings
        self.voice_settings = voice_settings #class object | VoiceXP settings
        self.Level_roles_list = Level_roles_list
        self.Non_level_roles_list = Non_level_roles_list

    @staticmethod
    def preset_default() -> 'Server':
        "Creates a default Arcane (non-premium) server profile and returns it"
        #default main settings
        def_settings = Settings("linear" , 1 , float('inf') , True , False)

        #default message settings
        message_settings = XPSettings(15,40,60)

        #default voice settings
        voice_settings = VoiceXP(0,0,0,0) #voice xp is disabled for the default settings
        voice_settings.voice = False

        #Roles
            #None
        
        default = Server(def_settings, message_settings, voice_settings,[],[])

        #returns a server object
        return default

    @staticmethod
    def preset_premium() -> 'Server':
        "Creates a default premium Arcane server profile and returns it"
        #default premium main settings
        def_settings = Settings("linear" , 1 , float('inf') , True , False)

        #default premium message settings
        message_settings = XPSettings(15,40,60)

        #default premium voice settings
        voice_settings = VoiceXP(15,40,180,2) 

        #Roles
            #None
        
        premium = Server(def_settings, message_settings, voice_settings,[],[])

        #returns a server object
        return  premium

    @staticmethod
    def create_mdds() -> 'Server':       
        "Custom preset for the Murder Drones Discord Server profile and returns it"

        Role.empty_lists() #empty any existing roles in the lists
        #default main settings
        def_settings = Settings("linear" , 1 , float('inf') , False , False)

        #default message settings
        message_settings = XPSettings(15,40,60)

        #default voice settings
        voice_settings = VoiceXP(15,40,180,2) 

        #Roles
        baby_bean = LevelRole('baby_bean',0.1,0)
        worker_drone = LevelRole('worker_drone',0,5)
        murder_drone = LevelRole('murder_drone',0,35)
        cabin_fever_subject = LevelRole('cabin_fever_subject',0,60)
        level_role_list = [baby_bean,worker_drone,murder_drone,cabin_fever_subject]


        jcjenson_shareholder = NonLevelRole('jcjenson_shareholder',0.15)
        non_level_role_list = [jcjenson_shareholder]
        #role lists are stored within the role class
        
        mdds = Server(def_settings,message_settings,voice_settings,level_role_list,non_level_role_list)
        mdds.server_name = 'mdds'
        #returns a server object
        return mdds

    @staticmethod #for terminal UI only
    def create_custom() -> 'Server':
        "Creates a custom preset"

        print("WARNING: The custom server preset method is still WIP. Any data input will be erased when the program ends.")
        print("It requires much refining and polishing, , expect bugs.")

        server_name = input("\nWhat's your server's name?:")
        print("Let's start with the default XP settings:")
        curve = input("Curve (only 'Linear' supported currently):")
        multiplier = int(input("Multiplier (only value 1 supported currently):"))
        max_level = int(input("Max level (enter 0 if no limit):"))
        max_level = float('inf') if max_level == 0 else max_level
        stack_rewards = True if (input("Stack rewards y/n:") in ('y','yes','True')) else False
        stack_boosters = True if (input("Stack boosters y/n:") in ('y','yes','True')) else False

        def_settings = Settings(curve,multiplier,max_level,stack_rewards,stack_boosters)

        print("Onto the message XP settings:")
        min_xp = int(input("Minimum xp gained per message:"))
        max_xp = int(input("Maximum xp gained per message:"))
        cooldown = int(input("Cooldown between xp granting messages: "))

        message_xp = XPSettings(min_xp,max_xp,cooldown)

        check_if_voicexp = input("Do you have voice xp settings? y/n: ")
        if check_if_voicexp in ('y','yes','yeah'):
            voice_min_xp = int(input("Minimum voice xp gained per message:"))
            voice_max_xp = int(input("Maximum voice xp gained per message:"))
            voice_cooldown = int(input("Cooldown between xp being gained:"))
            
            voice_xp = VoiceXP(voice_min_xp,voice_max_xp,voice_cooldown)
        else: 
            voice_xp = VoiceXP(0,0,0,0) #no settings basically
            voice_xp.voice = False

        check_if_lvl_roles = input("Are there level roles (xp boost or not)? y/n:")
        level_role_list = []
        if check_if_lvl_roles in ('y','yes','yeah'):
            counter = 0
            next_role = None
            
            print("Let's begin adding the level roles.\nFORMAT: <name>,<xpboost(float)>,<level>")
            print("Type 'end' to stop adding new roles")
            while(next_role != "end"):
                counter+=1
                next_role = input(f"Level Role {counter}:")
                if next_role == "end":
                    break
                name , boost, level = next_role.strip().split(",")
                level_role_list.append(LevelRole(name,float(boost),int(level)))

        check_if_nonlvl_roles = input("Are there non level roles that grant an xp boost? y/n:")
        non_level_role_list = []
        if check_if_nonlvl_roles in ('y','yes','yeah'):
            counter = 0
            next_role = None
            
            print("Let's begin adding the non level roles.\nFORMAT: <name>,<xpboost>")
            print("Type 'end' to stop adding new roles")
            while(next_role != "end"):
                counter+=1
                next_role = input(f"Non Level Role {counter}:")
                if next_role == "end":
                    break
                name , boost, level = next_role.strip().split(",")
                non_level_role_list.append(NonLevelRole(name,float(boost)))
        
        custom = Server(def_settings,message_xp,voice_xp,level_role_list,non_level_role_list)
        custom.server_name = server_name
        
        return custom
        
        
    
    @staticmethod
    def experimental() -> 'Server':       
        "Custom preset for the Murder Drones Discord Server profile and returns it"

        Role.empty_lists() #empty any existing roles in the lists
        #default main settings
        def_settings = Settings("linear" , 1 , float('inf') , False , False)

        #default message settings
        message_settings = XPSettings(15,40,60)

        #default voice settings
        voice_settings = VoiceXP(15,40,180,2) 

        #Roles
        baby_bean = LevelRole('baby_bean',0.1,1)
        worker_drone = LevelRole('worker_drone',0.1,5)
        murder_drone = LevelRole('murder_drone',0,35)
        cabin_fever_subject = LevelRole('cabin_fever_subject',0,60)
        level_role_list = [baby_bean,worker_drone,murder_drone,cabin_fever_subject]


        jcjenson_shareholder = NonLevelRole('jcjenson_shareholder',0.15)
        non_level_role_list = [jcjenson_shareholder]
        #role lists are stored within the role class
        
        mdds = Server(def_settings,message_settings,voice_settings,level_role_list,non_level_role_list)
        mdds.server_name = 'mdds'
        #returns a server object
        return mdds

    @staticmethod
    def my_own_custom():
        "TEMPLATE METHOD"
        "feel free to edit the content of this method to add your own server to the selection!"
        "You can follow the same format as the 'create_mdds()' method if you wish"

        #create your default main settings
        def_settings = Settings() #make sure to add the right attribute values

        #default message settings
        message_settings = XPSettings() #fill in your values

        #default voice settings
        voice_settings = VoiceXP() #fill in your values. Put 0 everywhere if your server doesn't have voice xp
        voice_settings.voice = True #set this to False if your server doesn't have voice xp enabled

        #Roles
        # lvlrole1 = LevelRole("rolename","xpboost(float)","level gained at")
        # levelrole2 = ...etc.
        level_role_list = [] #add all your lvl roles to that list

        # nonlvlrole1 = NonLevelRole("rolename","xpboost(float)")
        # nonlvelrole2 = ...etc.
        non_level_role_list = [] #add all your non-level roles in there
        # it is recommended to add only the roles which grant an xp boost for the non-level ones

        # Creating the server , no changes to this code required
        custom_server = Server(def_settings,message_settings,voice_settings,level_role_list,non_level_role_list)
        custom_server.server_name = "enter your server's name here"

        return custom_server

    def serialize(self) -> dict:
        "Converts the server's attributes into a dictionary"
        # serialize the level role list
        serialized_level_role_list = [role.get_all() for role in self.Level_roles_list]
        serialized_non_level_role_list = [role.get_all() for role in self.Non_level_roles_list]

        return {
            'server_name':self.server_name,
            'def_settings':self.def_settings.serialize(), 
            'message_settings':self.message_settings.serialize(), 
            'voice_settings':self.voice_settings.serialize(), 
            'level_roles_list':serialized_level_role_list,
            'non_level_roles_list':serialized_non_level_role_list
        }
    
    @staticmethod
    def deserialize(server_data:dict) -> Server:
        server = Server(
            Settings.deserialize(server_data['def_settings']),
            XPSettings.deserialize(server_data['message_settings']),
            VoiceXP.deserialize(server_data['voice_settings']),
            [LevelRole.deserialize(role_data) for role_data in server_data['level_roles_list']],
            [NonLevelRole.deserialize(role_data) for role_data in server_data['non_level_roles_list']],
        )
        server.server_name = server_data['server_name']
        return server