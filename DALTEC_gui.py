from tkinter import * 
from DALTEC_main import *
from time import sleep
import os

#XPSettings()

defFont = 'Serif'

#All variables

global chosenPresetVar, wantedLevelVar, initialLevelVar, initialXpVar, chatPerDayVar, voicePerWeekVar, voteBoostVar


class Page(Frame):
    
    activePages = []
    topPage = None

    def __init__(self, parent = None, *args, **kwargs):
            super().__init__(parent, *args, **kwargs)
            self.parent = root

            Page.activePages.append(self)
            self.place(relheight=1,relwidth=1,relx=0.5,rely=0.5,anchor='center')

    def raisepg(self):
        self.tkraise()
        Page.topPage = self

class PopUp(Frame):
    def __init__(self, parent = None, *args, **kwargs):
            super().__init__(parent, *args, **kwargs)
            self.parent = root
            self.config(height=200,width=200,bg='grey')

    def open(self):
        self.place(anchor='center',relx=0.5,rely=0.5)
        self.grab_set() #prevents unwanted interactions until the popup is closed

    def close(self):
        self.destroy()

class MultiDropdownPopup(Listbox):
    """Maybe a better system is to obtain the role list, role names, and then each time generate the 
    list of roles. Then selection in the backend is done via index matching or dictionary key-value pai.
    When the checkbox is checked, it sets the value to 1."""
    def __init__(self, parent = None, options = None,*args, **kwargs):
            super().__init__(parent, selectmode=MULTIPLE,height=len(options), *args, **kwargs)
            #self.popup = None
            self.popup = Frame(parent,bg='red',height='200px',width='200px')
            self.parent = self.popup
            self.options = options
            self.selection = []
            self.config(font='Arial 16')
            
            

            #populate the listbox
            for item in self.options:
                self.insert(END, item)

            

            self.pack()
            

    

    def open(self):
        "opens the popup"
        self.popup.place(relx=0.5,rely=0.5,anchor='center')
        self.popup.tkraise()
        

    def get_selected_items(self):
        """Retrieves the text of all selected items in the listbox."""
        selected_indices = self.curselection()
        self.selection = [self.get(i) for i in selected_indices]
        

    def confirmSelection(self):
        "returns the selection and closes the popup"
        self.get_selected_items()
        self.popup.destroy()

def mainManager():
    #create the window and pages
        #declare as global for access everywhere
    global root,page1,page2

        #object creation
    root = Tk()
    page1 = Page(bg='lightgrey') #welcome page
    page2 = Page() #calculator
    
        #Starting with page 1
    page1.raisepg()

        #customizing the root
    root.title('DALTEC')
    root.state('zoomed')
    root.minsize(1000,500)

    #global control 
        #fullscreen control
    root.bind('<F11>', lambda event: fullScreenControl())
    root.bind('<Escape>', lambda event: root.attributes('-fullscreen', False))

    #page1
    page1Filler()

    #page2
    page2Filler()


    #page navigation
    if Page.topPage == page1:
        page1.bind('<Button-1>',lambda event: page2.raisepg())
    
    def testthing():
        enterinp = ''
        while enterinp != '0':
            ("enter 0 to cancel inputing, this is for the development purpose")
            enterinp = input()
            #you may enter some functions you want to test below
            #inputFrame.clearFrame()
            (inputFrame.chosenPresetVar.get())
    #testthing()

    root.mainloop()
    

def page1Filler():
    "fills page 1 with the required widgets and all"
    #title
    welcomeTitle = Label(page1,text = 'Discord Arcane Level\nTime Estimate Calculator', fg = 'red', font = 'Arial 60',bg = 'lightgrey')
    welcomeTitle.place(anchor='center',relx=0.5,rely=0.3)

    #click anywhere prompt
    clickAnywhere = Label(page1,text='Click anywhere to proceed!',fg='grey',font='Arial 15',bg='lightgrey')
    clickAnywhere.place(anchor='center',relx=0.5,rely=0.8)

    #developed by
    dev = Label(page1,text='Developed by @toftef',fg='grey',font='Arial 15',bg='lightgrey')
    dev.place(anchor='center',relx=0.9,rely=0.9)

    #about this program button
    aboutThisProg = Button(page1,text='About This Program',command=openReadMe)
    aboutThisProg.place(anchor='center',relx=0.1,rely=0.9)

def page2Filler():
    #global variables:
    global resultFrame,resultVar

    #Upper frame:
    upperFrame = Frame(page2,bg='red')
    Label(page2,text = 'Discord Arcane Level Time Estimate Calculator', fg = 'red', font = 'Arial 30').pack(side=TOP,pady=10)
    
    
    
    global inputFrame
    #createInputBoxes(upperFrame,LEFT)
    inputFrame = InputFrame(upperFrame)
    inputFrame.pack(side=LEFT,padx=15)
    
    #create another frame

    resultFrame = Frame(upperFrame,bg='lightblue',height=300,width=300) 
    Label(resultFrame,text='Estimate:',font='Helvetica 20 bold italic',bg='lightblue').pack(side=TOP)

    resultVar = StringVar(value='result will be displayed here') 
    displayResult = Label(resultFrame,textvariable=resultVar,justify='left',bg='lightblue')
    displayResult.pack(side=TOP,padx=15)


    resultFrame.pack(side=LEFT)
    upperFrame.pack(side=TOP)    

    #Button Frame
    buttonFrame = Frame(page2)

    #creation of Calculate button
    calculateButton = Button(buttonFrame,text="Click To Calculate",command=calculateTime)
    calculateButton.pack(side=LEFT,pady=5,padx=5)

    #dummy button
    dummyButton = Button(buttonFrame,text='Reset')
    dummyButton.pack(side=LEFT,padx=5)

    buttonFrame.pack(side=TOP,pady=5)

def openReadMe():
    "opens the read me for the program"
    
    try:
        # Source - https://stackoverflow.com/a
        # Posted by André Caron, modified by community. See post 'Timeline' for change history
        # Retrieved 2025-11-21, License - CC BY-SA 4.0

        __location__ = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(__file__)))

        readme = open(os.path.join(__location__, 'README.md'))
        readmelines = readme.readlines()
        textDisplay = ''
        for line in readmelines:
            textDisplay+= line
        readme.close()
    except:
        textDisplay='ERROR: File missing or corrupted'

    popUp = Frame(page1,bd=2)

    
    popUp.place(anchor='center',relx=0.5,rely=0.5)
    popUp.grab_set() #prevents unwanted interactions until the popup is closed
    exitButton = Button(popUp,text=' X ',command=popUp.destroy)
    exitButton.pack(side=TOP,anchor='w')
    #content = Text(popUp,text=textDisplay,wraplength=400,font='Arial 15')

    # Create a vertical scrollbar
    v_scrollbar = Scrollbar(popUp, orient='vertical')
    v_scrollbar.pack(side='right', fill='y')

    # Create a Text widget
    content = Text(popUp, wrap='word', yscrollcommand=v_scrollbar.set,font='Arial 15',height=10)
    content.pack(side='left', fill='both', expand=True)

    # Link the scrollbar's command to the Text widget's yview
    v_scrollbar.config(command=content.yview)

    # Insert some sample text
    for line in readmelines:
        content.insert(END, line)

    
    content.pack()
    content.config(state='disabled')
    


def fullScreenControl(): # Fullscreen control
    if root.wm_attributes('-fullscreen')==0:
        return root.attributes('-fullscreen', True)
    else:
        return root.attributes('-fullscreen', False)

def changeForm():
    pass

class InputFrame(Frame):
    def __init__(self, parent = None, *args, **kwargs):
            super().__init__(parent, *args, **kwargs)
            self.parent = parent
            self.loadedCustomServers = []
            

            #Selected Values variables
            self.chosenPresetVar = StringVar(value='Default') ; self.preset_options = ['Premium','MDDS','Custom']
            self.wantedLevelVar = IntVar()
            self.initialLevelVar = IntVar()    
            self.initialXpVar = IntVar()
            self.chatPerDayVar = IntVar()
            self.voicePerWeekVar = IntVar()
            self.voteBoostVar = BooleanVar()
            self.nonLevelRolesVar = []

            #always have the preset selector
            self.preset = Label(self,text='Server/Preset :',font='Arial 12')
            self.preset.grid(row=1,column=2,padx=5,pady=5,sticky=E)
            self.preset_dropdown = OptionMenu(self,self.chosenPresetVar,'Default',*self.preset_options,command=self.switchScreen)
            self.preset_dropdown.grid(row=1,column=3)
            self.protectedWidgets = [self.preset,self.preset_dropdown]

            #initializes the frame
            self.defaultFree()
            
            #finally place it in the parent

    def clearFrame(self): #kills all the children widgets except protected ones
        for widget in self.winfo_children():
            (widget,self.preset,self.preset_dropdown)
            if str(widget) in [str(x) for x in self.protectedWidgets]:
                continue
            widget.destroy()

    def switchScreen(self,nothing):
        "Destroys all child widgets and then repopulates with the preset's widget"

        self.clearFrame()
        if self.chosenPresetVar.get() == 'Default':     
            return self.defaultFree()
        elif self.chosenPresetVar.get() == 'Premium':
            return self.defaultPremium()
        elif self.chosenPresetVar.get() == 'MDDS':
            return self.mdds()
        elif self.chosenPresetVar.get() == 'Custom':
            'currently WIP'  
    
   

    def defaultFree(self):
        #back button for page2
        backbutton = Button(self,text='<-',command=page1.raisepg)
        self.protectedWidgets.append(backbutton)
        backbutton.grid(row=1,column=1,sticky=NW,rowspan=2)


        #the LEVEL the person WANTS
        wantedLevel = Label(self,text='Wanted Level :',font='Arial 12')
        self.protectedWidgets.append(wantedLevel)
        wantedLevel.grid(row=2,column=2,padx=5,pady=5,sticky=E)
        enter_wantedLevel = Entry(self,textvariable=self.wantedLevelVar) 
        enter_wantedLevel.grid(row=2,column=3)
        

        #The LEVEL the person is CURRENTLY at
        initialLevel = Label(self,text='Current Level :',font='Arial 12') 
        self.protectedWidgets.append(initialLevel)
        initialLevel.grid(row=3,column=2,padx=5,pady=5,sticky=E)
        enter_initialLevel = Entry(self,textvariable=self.initialLevelVar) ; 
        enter_initialLevel.grid(row=3,column=3)


        #The XP the person is CURRENTLY at
        initialXp = Label(self,text='Current XP :',font='Arial 12') 
        self.protectedWidgets.append(initialXp)
        initialXp.grid(row=4,column=2,padx=5,pady=5,sticky=E)
        enter_initialXp = Entry(self,textvariable=self.initialXpVar) 
        enter_initialXp.grid(row=4,column=3)
        

        #TEXT chatting per day in minutes
        chatPerDay = Label(self,text='Minutes spent text chatting DAILY :',font='Arial 12') 
        self.protectedWidgets.append(chatPerDay)
        chatPerDay.grid(row=5,column=1,columnspan=2,padx=5,pady=5,sticky=E)
        enter_chatPerDay = Entry(self,textvariable=self.chatPerDayVar) 
        enter_chatPerDay.grid(row=5,column=3)


        #VOTEBOOST
        voteBoost = Label(self,text='10% vote boost :',font='Arial 12') 
        self.protectedWidgets.append(voteBoost)
        voteBoost.grid(row=10,column=2,padx=5,pady=5,sticky=E)
        voteBoostCheck = Checkbutton(self,variable=self.voteBoostVar,font='Arial 1',height=10,width=9,bg='Grey',onvalue=True,offvalue=False) 
        voteBoostCheck.grid(row=10,column=3)

    def defaultPremium(self):

        #can use the free default as a base
        self.defaultFree()

    #add premium settings
        #VOICE chat minutes per week
        voicePerWeek = Label(self,text='Minutes spent voice chatting WEEKLY :',font='Arial 12') 
        voicePerWeek.grid(row=6,column=1,columnspan=2,padx=5,pady=5,sticky=E)
        enter_voicePerWeek = Entry(self,textvariable=self.voicePerWeekVar) 
        enter_voicePerWeek.grid(row=6,column=3)

    def mdds(self):
        self.defaultPremium()
        if 'mdds' not in [x.server_name for x in self.loadedCustomServers]:
            mdds = Server.create_mdds()
            self.loadedCustomServers.append(mdds)
        else:
            for server in self.loadedCustomServers:
                if server.server_name == 'mdds':
                    mdds = server
                    break
        
        def selectionNLR():
            "Allows the selection of non-level roles for server presets"
            selectionNLR_popup = PopUp(page2)

            


            #populate the popup
            title = Label(selectionNLR_popup,text='Select your roles:',font='Arial 18')
            title.pack(side=TOP,pady=5)
            selector = MultiDropdownPopup(selectionNLR_popup,mdds.Non_level_roles_list)
            selector.pack()

            def selectNclose(): 
                selector.confirmSelection() ; ([type(x) for x in selector.selection])
                selectionNLR_popup.destroy()

            selectButton = Button(selectionNLR_popup,text='Click to Confirm',font='Arial 18',command=selectNclose)
            selectButton.pack(side=BOTTOM,pady=5)
            
            selectionNLR_popup.open()

        #non-level role (NLR) selection dropdown
        #popup = MultiDropdownPopup(page2,mdds.Non_level_roles_list)
        popupButtonNLR = Button(self,text='Click to Select Roles',command = selectionNLR)
        
        popupButtonNLR.grid(row=8,column=2,rowspan=2)
        
        

    def custom(self):
        pass

def createInputBoxes(frame,packSide=None): #create bunch of inputs and labels
    global defaultInputFrame
    #Declare the input boxes as global to obtain their data outside of this function
    global chosenPresetVar, wantedLevelVar, initialLevelVar, initialXpVar, chatPerDayVar, voicePerWeekVar, voteBoostVar
    
    
    #put everything under an upper frame, for easier management
    defaultInputFrame = Frame(frame)
    
    #back button for page2
    backbutton = Button(defaultInputFrame,text='<-',command=page1.raisepg)
    backbutton.grid(row=1,column=1,sticky=NW,rowspan=2)

    #Preset/server selection
    preset = Label(defaultInputFrame,text='Server/Preset :',font='Arial 12')
    preset.grid(row=1,column=2,padx=5,pady=5,sticky=E)
    chosenPresetVar = StringVar(value='Default') ; preset_options = ['Premium','MDDS','Custom']
    preset_dropdown = OptionMenu(defaultInputFrame,chosenPresetVar,'Default',*preset_options,command=changeForm)
    preset_dropdown.grid(row=1,column=3)
    

    #the LEVEL the person WANTS
    wantedLevel = Label(defaultInputFrame,text='Wanted Level :',font='Arial 12')
    wantedLevel.grid(row=2,column=2,padx=5,pady=5,sticky=E)
    wantedLevelVar = IntVar()
    enter_wantedLevel = Entry(defaultInputFrame,textvariable=wantedLevelVar) 
    enter_wantedLevel.grid(row=2,column=3)
    

    #The LEVEL the person is CURRENTLY at
    initialLevel = Label(defaultInputFrame,text='Current Level :',font='Arial 12') 
    initialLevel.grid(row=3,column=2,padx=5,pady=5,sticky=E)
    initialLevelVar = IntVar()
    enter_initialLevel = Entry(defaultInputFrame,textvariable=initialLevelVar) ; 
    enter_initialLevel.grid(row=3,column=3)


    #The XP the person is CURRENTLY at
    initialXp = Label(defaultInputFrame,text='Current XP :',font='Arial 12') 
    initialXp.grid(row=4,column=2,padx=5,pady=5,sticky=E)
    initialXpVar = IntVar()
    enter_initialXp = Entry(defaultInputFrame,textvariable=initialXpVar) 
    enter_initialXp.grid(row=4,column=3)
    

    #TEXT chatting per day in minutes
    chatPerDay = Label(defaultInputFrame,text='Minutes spent text chatting DAILY :',font='Arial 12') 
    chatPerDay.grid(row=5,column=1,columnspan=2,padx=5,pady=5,sticky=E)
    chatPerDayVar = IntVar()
    enter_chatPerDay = Entry(defaultInputFrame,textvariable=chatPerDayVar) 
    enter_chatPerDay.grid(row=5,column=3)


    #VOICE chat minutes per week
    voicePerWeek = Label(defaultInputFrame,text='Minutes spent voice chatting WEEKLY :',font='Arial 12') 
    voicePerWeek.grid(row=6,column=1,columnspan=2,padx=5,pady=5,sticky=E)
    voicePerWeekVar = IntVar()
    enter_voicePerWeek = Entry(defaultInputFrame,textvariable=voicePerWeekVar) 
    enter_voicePerWeek.grid(row=6,column=3)


    #VOTEBOOST
    voteBoost = Label(defaultInputFrame,text='10% vote boost :',font='Arial 12') 
    voteBoost.grid(row=7,column=2,padx=5,pady=5,sticky=E)
    voteBoostVar = BooleanVar()
    voteBoostCheck = Checkbutton(defaultInputFrame,variable=voteBoostVar,font='Arial 1',height=10,width=9,bg='Grey',onvalue=True,offvalue=False) 
    voteBoostCheck.grid(row=7,column=3)



    defaultInputFrame.pack(side=packSide) #pack it nicely into the root frame
    




def calculateTime():
    #First obtain the values
    chosen_preset = inputFrame.chosenPresetVar.get()
    wantedLevel = inputFrame.wantedLevelVar.get()
    initialLevel = inputFrame.initialLevelVar.get()
    initialXp = inputFrame.initialXpVar.get()
    chatPerDay = inputFrame.chatPerDayVar.get()
    voicePerWeek = inputFrame.voicePerWeekVar.get()
    voteBoost = inputFrame.voteBoostVar.get()
    
    
    #Obtain adequate preset
    def obtainPreset():
        if chosen_preset == 'Default':
            sever = Server.preset_default() ; sever.voice_settings.voice = False
            
        elif chosen_preset == 'Premium':
            sever = Server.preset_premium()
            
        elif chosen_preset == 'MDDS':
            sever = Server.create_mdds()
            
        elif chosen_preset == 'Custom':
            'currently WIP'
        return sever
    
    server = obtainPreset() #this creates the server object
    
    #Run value checks
    def checkValues():
        "returns TRUE if ALL entries are valid, else False"
        valid = True
    
        if wantedLevel <= 0 : 'Level cannot be negative' ;valid = False
        elif wantedLevel < initialLevel : 'Desired level must be higher than current level';valid = False
        elif (server.def_settings.max_level == None): 
            if (wantedLevel > server.def_settings.max_level):'Desired level cannot exceed given limit' ;valid = False

        if initialLevel < 0: 'Level cannot be negative';valid = False

        if initialXp < 0: 'XP cannot be negative';valid = False

        if chatPerDay < 0: 'Minutes cannot be negative';valid = False

        if voicePerWeek < 0: 'Minutes cannot be negative';valid = False

        return valid

    if not checkValues: return #temporary exit, will add QoL later




    user = User(wantedLevel,initialLevel,initialXp,chatPerDay,voicePerWeek,voteBoost) #create user object
    #server object created a bit above
    user.target_xp(server) #obtain the total xp needed + xp per segment
    time_sum = user.message_xp_time(server) #obtain the time estimate in days
    resultVar.set(user.display_time_estimate(time_sum,server)) #obtain and set the new result




def mainWindow():
    global mainScreen
    mainScreen = Tk(className=" DALTEC")
    mainScreen.state('zoomed')
    

    title = Label(mainScreen,text='Discord Arcane Level Time Estimate Calculator',fg='red',font=(defFont,20)) ; title.pack(side=TOP)

    # Fullscreen control
    def fullScreenControl():

        if mainScreen.wm_attributes('-fullscreen')==0:
            ('good')
            return mainScreen.attributes('-fullscreen', True)
        else:
            ('guh')
            return mainScreen.attributes('-fullscreen', False)

    mainScreen.bind('<F11>', lambda event: fullScreenControl())
    mainScreen.bind('<Escape>', lambda event: mainScreen.attributes('-fullscreen', False))



    
    mainScreen.mainloop()

def welcomeScreen():
    welcomePage = Page()
    #welcomePage.rowconfigure()

    title = Label(welcomePage,text="Discord Arcane Level Time Estimate Calculator",font=(defFont,20),fg='red')
    #title.grid(rowspan=20,columnspan=20,row=10,column=0,sticky=NW)
    title.pack(side=TOP)

    (root.winfo_width(),root.winfo_screenwidth(),root.winfo_screenmmwidth())
    #welcomePage.place(anchor='center',relx=0.5,rely=0.5,height=root.winfo_screenheight(),width=root.winfo_screenwidth())
    welcomePage.place(anchor='center',relx=0.5,rely=0.5)

def screenTwo():
    pageTwo = Page()

    title = Label(pageTwo,text=f'This is page two and there are {len(Page.activePages)} pages active')
    title.pack()

    pageTwo.pack()

def fullscreenMessage(window):
    #unused since idk how to make this yet
    container = Frame(window,bg='black',width=100,height=50)
    message=Label(container,text='Press F11 to enter or\nexit fullscreen',justify='center')
    
    container.pack(anchor='center',fill='both',)
    container.mainloop()
    sleep(2)
    container.destroy()

if __name__ == '__main__':
    mainManager()
    
    enterinp = input()
    while enterinp != '0':
        ("enter 0 to cancel inputing, this is for the development purpose")
        #you may enter some functions you want to test below
        inputFrame.clearFrame()

