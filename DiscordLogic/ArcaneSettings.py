class Settings:
    def __init__(self,curve = 'Linear',multiplier = 1, max_level = float('inf'),stack_rewards = True,stack_boosters = False):
        self.curve = curve
        self.multiplier = multiplier
        self.max_level = max_level
        self.stack_rewards = stack_rewards
        self.stack_boosters = stack_boosters

    def serialize(self):
        "converts the attributes into a dictionary"
        return {
            'curve':self.curve, 
            'multiplier':self.multiplier,
            'max_level':self.max_level,
            'stack_rewards':self.stack_rewards,
            'stack_boosters':self.stack_boosters
        }
    
    @staticmethod
    def deserialize(settings_data:dict) -> Settings:
        return Settings(
            settings_data['curve'],
            settings_data['multiplier'],
            settings_data['max_level'],
            settings_data['stack_rewards'],
            settings_data['stack_boosters']
        )

class XPSettings:
    def __init__(self,min_xp=15,max_xp=40,cooldown=60):
        "cooldown in seconds"
        self.min_xp = min_xp
        self.max_xp = max_xp
        self.cooldown = cooldown #in seconds

    def serialize(self):
        return {
            'min_xp': self.min_xp,
            'max_xp': self.max_xp,
            'cooldown': self.cooldown
        }
    
    @staticmethod
    def deserialize(xp_settings_data:dict) -> XPSettings:
        return XPSettings(
            xp_settings_data['min_xp'],
            xp_settings_data['max_xp'],
            xp_settings_data['cooldown'],
        )

class VoiceXP(XPSettings):
    def __init__(self,min_xp=15,max_xp=40,cooldown=180,min_members=5, voice=True):
        super().__init__(min_xp,max_xp,cooldown)
        self.min_members = min_members
        self.voice = voice


    def serialize(self) -> dict:
        return {
            'min_xp': self.min_xp,
            'max_xp': self.max_xp,
            'cooldown': self.cooldown,
            'min_members': self.min_members,
            'voice':self.voice
        }
    
    @staticmethod
    def deserialize(xp_settings_data:dict) -> VoiceXP:
        return VoiceXP(
            xp_settings_data['min_xp'],
            xp_settings_data['max_xp'],
            xp_settings_data['cooldown'],
            xp_settings_data['min_members'],
            xp_settings_data['voice']
        )