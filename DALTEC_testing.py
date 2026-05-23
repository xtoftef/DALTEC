from DiscordLogic.server import Server
from DiscordLogic.user import User
from DiscordLogic.ArcaneSettings import Settings, XPSettings, VoiceXP
from DiscordLogic.roles import LevelRole, NonLevelRole
from DiscordLogic.calculator import Calculator
from DiscordLogic.DALTEC_api import DALTEC

def main():
    user = User(
        level_wanted = 60,
        initial_level = 0,
        initial_xp = 0,
        chatperday = 60,
        voiceperweek = 60,
        voteboost = False
    )

    server = Server(
        def_settings = Settings(
            curve = 'Linear',
            multiplier = 1,
            max_level = float('inf'),
            stack_rewards = True,
            stack_boosters = False
        ),
        message_settings = XPSettings(
            min_xp=15,
            max_xp=40,
            cooldown=60
        ),
        voice_settings = VoiceXP(
            min_xp=15,
            max_xp=40,
            cooldown= 180,
            voice=True
        ),
        Level_roles_list = [
            LevelRole('blub', 0.1, 20), #Add level roles here 
            LevelRole('toby', 0.0, 40)
        ],
        Non_level_roles_list = [

        ]
    )
    
    server.server_name = "MyServer"

    results = Calculator.calculate_estimate(server, user)

    server_data = server.serialize()
    user_data = user.serialize()
    all_data = {'server_data':server_data, 'user_data':user_data}
    DALTEC.write_json(all_data,"C:\\Users\\xtoft\\Documents\\GitHub\\DALTEC\\DALTEC_settings.json")

    for k in results:
        print(f"Results: {k} - {results[k]}")
    
def read_test():
    all_data = DALTEC.read_json("C:\\Users\\xtoft\\Documents\\GitHub\\DALTEC\\DALTEC_settings.json")
    server = Server.deserialize(all_data['server_data'])
    user = User.deserialize(all_data['user_data'])
    print("Successfully read the file and created objects!")

    results = Calculator.calculate_estimate(server, user)
    for k in results:
        print(f"Results: {k} - {results[k]}")


if __name__ == '__main__':
    main()
    read_test()


