from DiscordLogic.server import Server
from DiscordLogic.user import User
from DiscordLogic.roles import Role
from typing import TypedDict, Any

class InvalidUserDataException(Exception):
    def __init__(self) -> None:
        self.exceptions:dict[str,Exception] = {}
        super().__init__()
    
    def add_exception(self,name:str,exception:Exception):
        self.exceptions[name] = exception

    def get_exceptions_dict(self):
        return self.exceptions

    def __str__(self) -> str:
        msg = "ERROR: User data validation failed for the following reasons:"
        for error in self.exceptions:
            msg += ("\n\t" + str(self.exceptions[error]))
        return msg

class InvalidServerDataException(Exception):
    def __init__(self) -> None:
        self.exceptions:dict[str,Exception] = {}
        super().__init__()
    
    def add_exception(self,name:str,exception:Exception):
        self.exceptions[name] = exception

    def get_exceptions_dict(self):
        return self.exceptions

    def __str__(self) -> str:
        msg = "ERROR: Server data validation failed for the following reasons:"
        for error in self.exceptions:
            msg += ("\n\t" + str(self.exceptions[error]))
        return msg


class Calculator:


    @staticmethod
    def calculate_estimate(server: Server, user: User) -> dict:
        results = {}  

        # TODO Calculator.validate_server(server)
        # TODO Calculator.validate_user(user)


        # We just calculate the results and add them to the dictionary each time.
        results.update(Calculator._target_xp(user, server))
        results.update(Calculator._message_xp_time(user, server, results))
        results.update(Calculator._calculate_time_estimate(user, server, results))


        return results
        
    @staticmethod
    def _target_xp(user:User, server : Server) -> dict: #calculates the total and segment xp needed
        """Calculates and sets the user's total xp needed and xp needed for each level segment
        Returns a tuple (total XP needed,xp segment list). Those values are each attributes of user class"""
        
        '''
        general forumla for linear sum of xp till level n is:
        sum_till_n=50*(n**2)+125*n+75 where n>0 | scratch this formula, it's flawed
        better formula: S(n)= n/2 * [150 + (n - 1) * 100]
        where n is the level we want to reach
        '''
        #start by checking if level role stacks, if yes, use a stack algo

        sum_till_initial_xp = user.initial_level / 2 * (150 + (user.initial_level - 1) * 100) + user.initial_xp
        
        sum_till_wanted_xp = user.level_wanted / 2 * (150 + (user.level_wanted - 1) * 100)
        
        user.total_xp_needed = sum_till_wanted_xp - sum_till_initial_xp 
        

        #calculate sum of xp till next level role boundary

        previous_role_level = user.initial_level #not exactly previous role level but we need to initialise it
        previous_xp_sum = sum_till_initial_xp  #initialise the previous xp sum
        #keep track of which level roles were traversed


        for role in server.Level_roles_list:
            #print(role.get_level,self.initial_level,self.level_wanted)
            
            if role.get_level < user.initial_level: #skip any roles below the user's current level
                #print(f"{role.get_level} < {self.initial_level}")
                previous_role_level = role.get_level
                continue

            if user.initial_level > previous_role_level: #
                #print(f"{self.initial_level} > {previous_role_level}")
                if user.level_wanted < role.get_level: #if the person wants a level below the next role level, we can simply append the total xp needed and break
                    
                    
                    user.xp_segment_list.append(user.total_xp_needed)
                    break

                previous_role_level = user.initial_level
            

            if user.level_wanted < role.get_level:
                sum_till_next_level = user.level_wanted / 2 * (150 + (user.level_wanted - 1) * 100) - previous_role_level / 2 * (150 + (previous_role_level - 1) * 100)
                user.xp_segment_list.append(sum_till_next_level)
                #print(f"{self.level_wanted} < {role.get_level}")
                break

            sum_till_next_level = role.get_level / 2 * (150 + (role.get_level - 1) * 100) - previous_role_level / 2 * (150 + (previous_role_level - 1) * 100) #calculate the xp needed for the next role
            previous_role_level = role.get_level
           
            previous_xp_sum = sum_till_next_level
            user.roles_traversed.append(role)
            user.xp_segment_list.append(sum_till_next_level) #append the xp needed to the list

            if server.Level_roles_list[-1] == role and user.level_wanted > role.get_level: #if the loop is on the last role and the wanted level is above the level of the role
                
                sum_xp_above_last_role = user.level_wanted / 2 * (150 + (user.level_wanted - 1) * 100) - previous_role_level / 2 * (150 + (previous_role_level - 1) * 100)
                user.xp_segment_list.append(sum_xp_above_last_role)

        if user.xp_segment_list == []: #if the list is still empty
            user.xp_segment_list.append(user.total_xp_needed) #go with max xp needed

        data = {
            'total_xp_needed': user.total_xp_needed,
            'xp_segment_list':user.xp_segment_list,
        }

        #by now we have the total xp needed and the xp needed for each segment(from one specific level to another)  
        return  data 

 
    @staticmethod
    def _message_xp_time(user:User, server  : Server, data:dict) -> dict: #function to calculate msg xp
        """Calculates and returns the time taken to reach the desired level in xp/day units
        More complex method that takes into account roles and whether they or boosts stack.
        \nDEPENDS ON SEGMENT XP LIST"""

        if len(data['xp_segment_list']) == 0: #catch in the event where segment list wasn't calculated yet
            user.target_xp(server)

        time_per_segment_list = []

        def_settings = server.def_settings
        xp_settings = server.message_settings
        voice_settings = server.voice_settings
        

        #start with the message xp settings
        mmin_xp = xp_settings.min_xp ; mmax_xp = xp_settings.max_xp ; mcooldown = xp_settings.cooldown
        vmin_xp = voice_settings.min_xp ; vmax_xp = voice_settings.max_xp ; vcooldown = voice_settings.cooldown 

        # Find the average boost (each boost per segment is averaged and then you multiply the total xp)
        #keep track of which roles the user has for each segment and apply relevant boosts.
        # add vote boost for as last

        maverage_xp = (mmax_xp + mmin_xp) / 2
        vaverage_xp = (vmax_xp + vmin_xp) / 2


        try:
            message_average_rate = maverage_xp / (mcooldown/60) #message xp per minute
        except ZeroDivisionError:
            message_average_rate = maverage_xp
        
        try:    
            voice_average_rate = vaverage_xp / (vcooldown/60) #voice xp per minute
        except ZeroDivisionError:
            voice_average_rate = vaverage_xp


        daily_message_rate = message_average_rate * user.chatperday #daily msg xp
        daily_voice_rate = voice_average_rate * (user.voiceperweek/7) #daily voice xp
        daily_xp_rate = daily_message_rate + daily_voice_rate

        xp_multiplier = 1.1 if user.voteboost == True else 1.0 #+10% multiplier if voteboost

        user.current_level = user.initial_level
        user.current_xp = user.initial_xp

        time_sum = 0
        print(data['xp_segment_list'])
        #worth noting that stack reward is taken into account in the update_level_roles function
        #first condition is if boosts stack (excluding voteboost)
        if def_settings.stack_boosters:
            
            for segment in data['xp_segment_list']:
                
                user.update_level_roles(server) #updates the user's roles based on current level for a segment
                #print([x.get_name for x in self.user_roles],[x.get_name for x in server.Level_roles_list]) ; print(server.Level_roles_list.index(self.user_roles[-1]) + 1,print(self.user_roles[-1].get_name),print())
                try:
                    user.current_level = server.Level_roles_list[server.Level_roles_list.index(user.user_roles[-1]) + 1].get_level #set the current level to the next level role
                except IndexError:
                    pass #index error means the user has the highest level role

                boosted_multiplier = xp_multiplier
                for role in user.user_roles: #add the boost from every role
                    boosted_multiplier += role.xpboost ; print(role)
                    
                
                boosted_daily_rate = daily_xp_rate * boosted_multiplier
                
                time_for_segment = segment / boosted_daily_rate #time in minutes for the segment
                print(f"time for {user.user_roles}: {time_for_segment}")
                #increment the time sum
                time_per_segment_list.append(time_for_segment)
                time_sum += time_for_segment
            
        else: #if boosts don't stack
            print(data['xp_segment_list'])
            for segment in data['xp_segment_list']:
                
                user.update_level_roles(server) #updates the user's roles based on current level for a segment
                #print([x.get_name for x in self.user_roles],[x.get_name for x in server.Level_roles_list]) ; print(server.Level_roles_list.index(self.user_roles[-1]) + 1,print(self.user_roles[-1].get_name),print())
                try:
                    user.current_level = server.Level_roles_list[server.Level_roles_list.index(user.user_roles[-1]) + 1].get_level #set the current level to the next level role
                except IndexError:
                    try:
                        #index error means the user has the highest level role or no roles at all
                        if user.current_level >= server.Level_roles_list[0].get_level:
                            #get my brain to work on this cuz im lost
                            user.current_level >= server.Level_roles_list[0].get_level
                    except IndexError:
                        # It can happen that a server has no level roles.
                        pass




                
                #print(f"role before boost: {self.user_roles[0]}")
                largest_boost = Role.find_largest_boost(user.user_roles) #find the largest boost from the user's roles
                print(largest_boost)
                boosted_multiplier = xp_multiplier + largest_boost
                
                boosted_daily_rate = daily_xp_rate * boosted_multiplier
                try:
                    time_for_segment = segment / boosted_daily_rate #time in minutes for the segment
                except ZeroDivisionError:
                    raise Exception("You can't gain xp if you don't chat or speak in vc.")
                
                try: print(f"time for {user.user_roles[0]}: {time_for_segment}") 
                except:pass
                #increment the time sum
                time_sum += time_for_segment
                time_per_segment_list.append(time_for_segment)
                
        results_data = {
            'time_sum' : time_sum, #time in days
            'time_per_segment_list': time_per_segment_list,
        }


        return results_data 


    @staticmethod
    def _calculate_time_estimate(user:User,server : Server, data:dict) -> dict: #requires cleaning
        """### This method returns a dictionary with the following entries:
            -\t'min_avg_chat_time': float , 
            -\t'min_avg_voice_time': float , 
            -\t'min_avg_time': float, 
        """
        "Simple calcuation, that does not take into considerations roles"
        
        mmin_xp = server.message_settings.min_xp ; mmax_xp = server.message_settings.max_xp ; mcooldown = server.message_settings.cooldown #msg xp settings
        
        try: avg_m_xp = ((mmin_xp + mmax_xp)/2)/(mcooldown/60) #handling if cooldown = 0 or max xp = 0
        except ZeroDivisionError: 
            raise Exception("fraudulent value, cooldown cannot be 0 and max_xp >0 and  > minxp")
        
        if user.voteboost: avg_m_xp *= 1.1

        minavg_chat_time = data['total_xp_needed'] / (avg_m_xp ) #minutes worth of xp, msg only
        
        if server.voice_settings.voice: #if voice xp settings present and enabled
            
            vmin_xp = server.voice_settings.min_xp ; vmax_xp = server.voice_settings.max_xp ; vcooldown = server.voice_settings.cooldown #voice xp settings
            
            try: avg_v_xp = ((vmin_xp + vmax_xp)/2)/(vcooldown/60) #handling if cooldown = 0 or max xp = 0    
            except ZeroDivisionError: 
                raise Exception("fraudulent value, voice cooldown cannot be 0 and voice max_xp >0 and  > minxp") 
                
            if user.voteboost: avg_v_xp *= 1.1
            
            
            minavg_voice_time = data['total_xp_needed'] / (avg_v_xp ) #minutes worth of xp, voice only
            minavg_time = data['total_xp_needed'] / (avg_m_xp + avg_v_xp) #minutes worth of xp, msg and voice

        else: # in the event where no voice settings
            minavg_voice_time = 0.0 #no time estimate if no voice
            minavg_time = minavg_chat_time #set to the time estimate to that of the regular chatting one
            
        results_data = {
            'min_avg_chat_time':minavg_chat_time , 
            'min_avg_voice_time':minavg_voice_time , 
            'min_avg_time':minavg_time, 
        }

        return results_data
    

