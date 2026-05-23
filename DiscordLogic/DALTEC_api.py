from DiscordLogic.server import Server
from DiscordLogic.ArcaneSettings import Settings,XPSettings,VoiceXP
from DiscordLogic.roles import Role, LevelRole, NonLevelRole
from DiscordLogic.user import User
import json
import os

class DALTEC:

    @staticmethod
    def create_server(curve:str | None, multiplier: int | None, max_level: int|None, stack_rewards:bool|None, stack_boosters:bool|None,
                      msg_min_xp:int|None, msg_max_xp:int|None, msg_cooldown:int|None,
                      voice_min_xp:int|None, voice_max_xp:int|None, voice_cooldown:int|None, is_voice_enabled:bool|None,
                      level_role_list:list[LevelRole]|None, non_level_role_list:list[NonLevelRole]|None) -> Server:
        
        server = Server(
        def_settings = Settings(
            curve = curve if curve!=None else 'Linear' ,
            multiplier = multiplier if multiplier!=None else 1,
            max_level = max_level if max_level!=None else float('inf'),
            stack_rewards = stack_rewards if stack_rewards!=None else True,
            stack_boosters = stack_boosters if stack_boosters!=None else False
        ),
        message_settings = XPSettings(
            min_xp = msg_min_xp if msg_min_xp!=None else 15,
            max_xp = msg_max_xp if msg_max_xp!=None else 40,
            cooldown = msg_cooldown if msg_cooldown!=None else 60
        ),
        voice_settings = VoiceXP(
            min_xp = voice_min_xp if voice_min_xp!=None else 15,
            max_xp = voice_max_xp if voice_max_xp!=None else 40,
            cooldown = voice_cooldown if voice_cooldown!=None else 180,
            voice = is_voice_enabled if is_voice_enabled!=None else True
        ),
        Level_roles_list = level_role_list if level_role_list!=None else [],
        Non_level_roles_list = non_level_role_list if non_level_role_list!=None else []
        )
        
        return server
    
    @staticmethod
    def create_user(level_wanted:int|None, initial_level:int|None, initial_xp:int|None) -> User:
        user = User(
            level_wanted = 60,
            initial_level = 0,
            initial_xp = 0,
            chatperday = 60,
            voiceperweek = 60,
            voteboost = False
        )
        return user
    
    @staticmethod
    def read_json(file_path:str) -> dict:
        
        try:
            with open(file_path, 'r') as file:
                data = json.load(file)

            return data
        except FileNotFoundError:
            raise FileNotFoundError
        
    @staticmethod
    def write_json(new_data:dict,file_path="backup_data.json" ):
        try:
            # 1. Try to read the existing file
            with open(file_path, 'r') as file:
                data = json.load(file)
                print(f"File found at {file_path}. Updating data...")
                
        except (FileNotFoundError):
            # 2. Handle missing or empty/corrupted files
            print(f"File not found. Creating 'backup_data.json' locally...")
            file_path = "backup_data.json" 
            data = {}  # Start with an empty structure
        except (json.JSONDecodeError):
            # 2. Handle missing or empty/corrupted files
            print(f"File invalid. Creating 'backup_data.json' locally...")
            file_path = "backup_data.json" 
            data = {}  # Start with an empty structure


        # 3. Update the dictionary with your new data
        data.update(new_data)

        # 4. Save the combined data back to the file
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
        print(f"Successfully saved to: {os.path.abspath(file_path)}")

            
