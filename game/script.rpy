style default:
    font "fonts/font.ttf"

style button_text:
    font "fonts/font.ttf"

style label_text:
    font "fonts/font.ttf"

style say_dialogue:
    font "fonts/font.ttf"

style say_label:
    font "fonts/font.ttf"

style input:
    font "fonts/font.ttf"

style quick_button_text:
    font "fonts/font.ttf"
    size 24
    idle_color "#ffffff"
    hover_color "#ffd27a"

style choice_button_text:
    font "fonts/font.ttf"
    size 40
    color "#ffffff"
    hover_color "#ffd27a"

define config.default_textshader = "typewriter"
default preferences.text_cps = 40

define s = Character("Sonny")
define g = Character("Granny")
define c = Character("Clara")
define b = Character("Bailey")
define v = Character("Deep Voice")
define l = Character("Lana")
define a = Character("Dr Armstrong")
define r = Character("Dr Richards")
define k = Character("Dr Katz")
define so = Character("Sophia")
define aj = Character("Ajay")
define p = Character("Policeman")
define w = Character("Policewoman")
define t = Character("Dr Charleston")
define ch = Character("Chris")
define i = Character("India")

default kindness = 0
default honesty = 0
default courage = 0
default generosity = 0
default humility = 0
default pacience = 0
default loyalty = 0
default freinds = False
default optimism = 0
default healthy = 0

image bg bedroom = im.Scale("images/bg bedroom.jpg", 1920, 1080)
image bg bus = im.Scale("images/bg bus.jpg", 1920, 1080)
image bg reception = im.Scale("images/reception.png", 1920, 1080)
image bg therapy = im.Scale("images/therapy_room.png", 1920, 1080)
image bg therapy_entry = im.Scale("images/therapy_entry.png", 1920, 1080)
image bg black = im.Scale("images/black.png", 1920, 1080)
image bg white = im.Scale("images/white.png", 1920, 1080)

# start of AI section

init python:
    import pygame_sdl2 as pygame

    class SignaturePad(renpy.Displayable):
        def __init__(self, w=700, h=250, **kwargs):
            super(SignaturePad, self).__init__(**kwargs)
            self.w = w
            self.h = h
            self.strokes = []
            self.drawing = False
        
        def render(self, width, height, st, at):
            r = renpy.Render(self.w, self.h)
            c = r.canvas()
            c.rect("#1a1a6e", (0, 0, self.w, self.h))
            c.rect("#ffffff", (4, 4, self.w - 8, self.h - 8))
            for stroke in self.strokes:
                for (px, py) in stroke:
                    c.circle("#1a1a6e", (int(px), int(py)), 2)
            return r

        def event(self, ev, x, y, st):
            inside = 0 <= x < self.w and 0 <= y < self.h
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and inside:
                self.drawing = True
                self.strokes.append([(x, y)])
                renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEMOTION and self.drawing and inside:
                lx, ly = self.strokes[-1][-1]
                dist = max(abs(x - lx), abs(y - ly))
                steps = max(1, int(dist / 1.5))
                for i in range(1, steps + 1):
                    t = i / float(steps)
                    self.strokes[-1].append((lx + (x - lx) * t, ly + (y - ly) * t))
                renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONUP:
                self.drawing = False
            return None

        def clear(self):
            self.strokes = []
            self.drawing = False
            renpy.redraw(self, 0)

        def submit(self):
            if sum(len(s) for s in self.strokes) > 5:
                return True
            return None

define sigpad = SignaturePad()

screen sign_nda():
    modal True
    add Solid("#000000aa")
    frame:
        align (0.5, 0.5)
        padding (40, 30)
        vbox:
            spacing 20
            text "NEW DAWN STUDIOS: NDA" size 32
            text "I agree not to share any information about the Immerse Studio or its technology, or any confidnetial data I come across when working. This includes names/sensitive date of pacients and anything else." size 24
            text "Sign below:" size 24
            add sigpad
            hbox:
                spacing 30
                textbutton "Clear" action Function(sigpad.clear)
                textbutton "Sign" action Function(sigpad.submit)

# end of AI section


# start of the story ayyy

label start:
    scene bg bedroom
    s "You wake up, energised for the day"
    s "after 6 years of training in university, your ready for your first day on the job, as a plastic surgeon"
    s "You don't have a uniform, so you find something from your past residency"
    s "A simple, but clean white trenchcoat"
    s "This job is the best job in the world."
    s "new dawn is the plastic surgery place all of the celebrities go."
    s "so you can't be late for your first day!"
    s "You get out of bed and rush to make some folded eggs and avocado"
    s "you make yourself a cup of coffee and drink it as you rush out the door to get on the bus."
    scene bg bus with fade
    s "The bus is packed full, and smells bad, but you find an untaken seat sitting next to somebody."
    s "An older person walks next to you and scowls"
    g "Your a bit to young to be taking the seats up on a crowded bus"
    menu:
        "get up for her":
            s "You can have my seat."
            g "It is okay. It is just so rude how people like you don't stand up for old people like me."
            s "I offered you my seat."
            g "I said it is fine."
            s "You get up out of your seat, but she refuses to sit down in it."
            s "You continue the rest of the bus ride standing up."
            $ kindness += 1
            $ generosity += 1
            jump bus_ride

        "keep sitting down":
            s "sorry, I pay for the bus too, and I'm quite comfortable where I am."
            g "Humph!"
            s "She walks away, and interacts with another person the same age as you."
            s "You continue the rest of the bus ride rested in peace, listening to your podcast"
            $ kindness -= 1
            $ generosity -= 1
            jump bus_ride

label bus_ride:
    scene bg reception with fade
    s "You arrive just on time, and walk into the front desk"
    s "Hello. I just got this job, and its my first day."
    c "Hello, my name is Clara, and I'm the receptionist of New Dawn Studios"
    c "Your Sonny right?"
    s "yeah."
    c "Okay, I will give you a quick tour, and then I will hand you on to doctor Bailey."
    s "Sounds good."
    scene bg black with fade
    scene bg reception with fade
    s "Clara walks you around the facilites. She shows you the break room, the surgery room, the consultation room, and finshes off by taking you to doctor Bailey."
    c "The studio is split up into 3 sections."
    c "First their is Surgery. Thats where we run all of our plastic surgery and botox ect sessions."
    c "Thats where you will be working the most."
    c "Then their is the wellness studios. This is where more non-invasive treatments are held"
    c "Like massages, skincare treatments, IV drips ect."
    c "And then their is the Immerse Studio"
    c "We run luxury immersive wellness sessions. I can't take you their until you sign your NDA at the end of this tour."
    s "Why?"
    c "The immerse studio is made using state of the art technology. We can't have it leaked to the outside."
    s "She continues to take you to everywhere."
    s "Eventually the tour finishes."
    c "thats the Facilities!"
    s "Wow, they are so beautiful"
    c "Yeah, they are. I am now going to take to you doctor Bailey."
    s "Sounds good."
    s "Clara walks you over to bailey, but when she scans the door to enter Baileys office, the door refuses her acsess"
    c "Sorry, We have problems with our doors, I'm going to just call over bailey"
    s "Okay"
    s "Clara walks away 10m and hops on the phone. They talk for 5 minutes, but you can't hear what clara is saying."
    s "She walks back towards you"
    c "I'm so sorry for this inconvinience, but she wants you to sign your NDA before you come in to meet her. It is just company policy."
    scene bg black with fade
    scene bg reception with fade
    s "She walks you over to a small room with some comfortable seats and modern warm lighting."
    s "There is an Ipad on the desk in front of you."
    c "Just feel free to read through, and sign."
    $ sigpad.clear()
    call screen sign_nda
    s "You sign the ipad and tell Clara."
    c "Perfect! Lets get you straight to doctor Bailey."
    s "You and clara walk over to the door that was locked before."
    s "This time it gives you acsess"
    c "I'm going to leave you here. Its just stragiht down the hall to the final door."
    s "Thanks so much for your help!"
    c "No worries. See you later."
    scene bg reception with dissolve
    s "You keep walking to the end of the corridor, until you reach Baileys office."
    s "You walk inside."
    b "hey sonny!"
    s "hello!"
    b "I have been waiting so long to see you. "
    b "Welcome to new dawn studios"
    b "You are going to love it here."
    s "She hands you a pass with your name and photo."
    s "Wow! How did you get my photo?"
    b "Our security system took photos of you while you were on you introductory tour."
    s "Wow, so advanced."
    b "Yeah, It is pretty advanced, Isn't it."
    s "You put on your pass."
    b "also you won't need that basic uniform your wearing. Please change into the one inside the change room"
    s "She points you in the direction of the changroom and you walk over to get changed."
    scene bg black with fade
    scene bg reception with fade
    s "The uniform is really nice."
    b "Okay, so your job is really broad. You will get a smart watch that tells you which job to take, and what section of the studios it is in."
    s "She hands you a really nice looking smartwatch."
    b "The smartwatch manages everything, and our breaks are dynamic, so you don't have a set break time every day, the watch will tell you."
    b "You know where the breakroom is, right?"
    s "yes."
    b "great. okay, now I'm going to take you to the immerse studio."
    s "Cool. So what exactly is the immerse studio."
    b "I'm oversimplifing this, but its like therapy but 10x more effective."
    s "how does it work?"
    b "it like immerses you in an enviroment, and trains you to deal with stuff, all personalised to the person."
    b "its incredible."
    s "wow. sounds impressive."
    b "so where did you learn to plastic surgery"
    s "Orlando State."
    b "and your residency?"
    s "South Southern."
    b "The studios will be a massive upgrade from those places"
    s "Yeah, I see. This place is incredible."
    b "Your applicaiton was pretty impressive. We get 1000's of applications for this job, but your was different."
    s "Thankyou!"
    b "We are here!"
    b "Why don't you tap your watch to test it out?"
    s "Okay"
    s "You tap your watch at the scanner point, and the door displays some text and opens."
    s "Welcome Sonny Song and Bailey Lincoln"
    scene bg therapy_entry with fade
    s "You walk through. You get to a closed corridor, with water at the end, like a river."
    b "You have to take of your shoes here"
    s "There is a small hole where you put your shoes."
    s "You step into the water. It is warm."
    s "Comforting sounds play, as you walk through the dark corridor."
    b "The exerience is all done by our operators, so you only really have to give the safety breifing and guide pacients to the entry."
    s "Easy!"
    b "yes."
    b "I will let you walk on from here. There is an open room ahead which is one single file, so one person in at a time."
    s "Why?"
    b "to make the experience personalised"
    s "ohh."
    b "you will wake up in a therapy room. the expirence is intense, just warning you."
    b "any questions?"
    menu:
        "what does it do exactly?":
            s "so, what does this therapy do exactly"
            b "It clears all negative energy. It basically rejuvinates you."
            s "okay."
            jump therapy
        "do I have to do this?":
            s "do I have to do this?"
            b "staff policy. sorry."
            s "okay."
            jump therapy
        "is this safe?":
            b "yes, on the mostpart."
            b "but if anything goes wrong, your technically in a hospital!"
            jump therapy
        "how does it work":
            b "company secret."
            b "You might get acsess to it the more you work here though."
            jump therapy
label therapy:
    scene bg therapy with fade
    s "You walk up to the room. It is filled with leds."
    s "You dought that this 'therapy' is going to do anything. there is no scientific evidence behind it, and it its just something popstars do for show."
    s "The lights turn off, and sprayers spray a gas"
    s "Then the darkness hits you"
    scene bg black with vpunch
    s "You wake up in a medical bed."
    scene bg therapy with fade
    s "Your body feels weak."
    s "you try to get up, but you can't, your body is too weak"
    b "you made it!"
    s "what happened?"
    b "the therapy was sucessful!"
    s "but I don't feel better."
    b "give it at least a day."
    s "uh."
    menu:
        "act angry":
            s "I didn't agree to being knocked out."
            b "it's okay sonny. You are still confused."
            s "she walks away, leaving you even more confused than before."
            $ kindness -= 1
            jump post_immerse_studio
        "act calm":
            s "that was really weird."
            b "yeah, its a very confusing experience. but its eye opening."
            s "wow."
            b "I'm going to let you rest. I'll be back in an hour, and you can get to work!"
            s "sounds good."
            b "also, if your watch gives you a job before I come back, feel free to take it."
            b "The watch reads your heart, as I said earlier and knows when your ready."
            s "okay."
            $ kindness += 1

            jump post_immerse_studio

label post_immerse_studio:
    scene bg therapy with dissolve
    s "You lie in bed, as your body quickly recovers from the intense therapy."
    s "somebody hands you a drink."
    s "what is this?"
    l "welness elixr. Helps your skin"
    s "Thankyou."
    s "You drink it. The drink is bright orange, like watered down orange juice."
    s "but it tastes really bad, but you force yourself to drink it."
    s "your watch buzzes. you look down at it"
    s "GO TO PLASTIC SURGERY STUDIO FOR RHINOPLASTY SURGERY"
    menu:
        "keep resting and wait for bailey":
            $ pacience += 1
            s "you lie down in bed"
            scene bg black with fade
            s "You have a quick nap."
            scene bg therapy with fade
            s "You wake up with bailey next to you"
            b "ready to go to your first surgery with new dawn?"
            s "yes."
            b "I have to leave, but I'm sure you will find your way over."
            s "You hop out of bed, and then you"
            jump one_surgery

        "go to the surgery":
            $ pacience -= 1
            jump one_surgery
    
label one_surgery:
    scene bg reception with fade
    s "You walk over to the surgery rooms."
    s "You have good memory, so you don't get lost"
    s "when you arrive, you scan your watch and the door opens, welcoming you."
    scene bg therapy with fade
    s "you walk inside the surgery room."
    s "this whole process feels very weird."
    s "the lack of supervision."
    s "for all they know, I could be a really bad surgeon, and have no idea what I'm doing."
    s "you wash your hands, and walk into the main room."
    s "three other surgeons stand around the customer, getting their general anaesthetic ready."
    s "hello"
    r "hey!"
    a "your the new surgeon right?"
    s "yeah. My name is sonny."
    a "great!"
    r "are you new to the surgery world?"
    s "yeah, this is my first job outside of my residency."
    r "amazing."
    a "we want you to learn so we will let you take the wheel"
    s "great!"
    s "you get all the equitpent you need out, and begin the surgery"
    scene bg black with fade
    scene bg therapy with fade
    s "everything goes sucessfully"
    s "dr richards and dr armstrong are very impressed with your skills"
    r "great job sonny!"
    a "your really talented"
    s "thankyou guys!"
    a "want to hang out with us at lunch?"
    menu:
        "sure":
            $ freinds = True
            $ kindness += 1
            s "sure"
            a "amazing"
            r "add us in as your buddies on your watch!"
            s "huh?"
            r "when you add us, the algorith will scedule our lunch breaks at the same time"
            s "cool!"
            s "you add them in, and pack up."
            jump post_first_surg
        "no thanks":
            $ kindness -= 1
            s "no thanks guys."
            r "its alright."
            s "your pack up the surgery room"
            jump post_first_surg

label post_first_surg:
    scene bg reception with fade
    s "your watch buzzes for you to go to your next surgery"
    s "but this time, its in the welness center."
    s "nice and easy"
    s "you walk your way over to the entrance and meet your customers there."
    aj "hello"
    so "hey"
    s "my name is sonny, and I will be taking you through the immerse studio today."
    s "what are you guys names?"
    aj "I'm ajay"
    so "and i'm sophie."
    s "great!"
    s "you give them the breifing-that you somehow rembmer word for word."
    s "all of a sudden you know exactly what to do."
    s "like someone is giving you exact instincs on what to say and do."
    s "yet, you find it so weird how much trust they have given you."
    s "you have only been two the immerse studio once!"
    s "or recived adiquete training"
    s "yet you feel like you have done this millions of times."
    s "you take them to the nda room, and have them sign it."
    scene bg therapy_entry with fade
    s "then you take them to the entrance, and then leave them their to rush to the other side."
    s "you havn't even done this part before, but you just know!"
    scene bg therapy with fade
    s "you open the door, and see ajay in a bed, ready for you to wheel over to the recovery room."
    s "you repeat the process for sophie."
    s "its not your job to take care of their recovery."
    scene bg reception with fade
    s "your watch buzzes, and its time for lunch."
    s "you go to the cafetira."
    s "all of the food looks so delicous."
    s "you create a full plate."
    if freinds == True:
        jump lunch_f
    else:
        jump lunch

label lunch_f:
    s "you find a spot next to Dr armstrong and Dr Richards"
    s "hey guys."
    a "hey sonny!"
    r "how was your second appointment?"
    s "it was good..It just,"
    s "how come i know {i}everything{/i}?"
    s "your freinds faces switch expressions from happy to stern."
    s "their voices change to a whisper."
    r "we can't talk about this here."
    r "but lets meet after work."
    s "what?"
    s "why are you guys acting so weird?"
    a "don't talk about it. they are listening."
    s "what?"
    r "this will make sense later"
    s "the rest of the lunch, you eat in silence."
    s "when your break is over, dr richard hands you a note."
    s "meet us at the coffee at 5pm."
    s "5 hours from now, one hour after your shift."
    s "you just have to keep working."
    scene bg black with fade
    scene bg reception with fade
    s "you take a few more appointments, all of them consults-no actual action, and just get to the end of the day."
    jump post_lunch

label lunch:
    s "you sit down at a bench to eat it."
    s "you spot the surgeons you worked with before."
    menu:
        "sit with them":
            $ freinds = True
            jump lunch_f
        "stay where you are":
            s "you eat your lunch, alone."
            s "it tastes worse with no freinds.."
            s "you leave lunch full with food, but your really tired"
            scene bg black with fade
            scene bg reception with fade
            s "you take a few more appointments, all of them consults-no actual action, and just get to the end of the day."
            jump post_lunch
    
label post_lunch:
    scene bg reception with fade
    s "the day finally ends"
    if freinds == True:
        s "you walk over to the cafe, but your early. Do you work on some work on your laptop, work on a hobby, or scroll"
        menu:
            "work":
                s "you open your laptop, and refresh your knowledge on something you forgot."
                s "the time passes quickly"
                jump cafe
            "hobby":
                s "you open the game your coding, and design an extra level."
                s "it is fun, and you learned something."
                jump cafe
            "scroll":
                s "you get out your phone and just doomscroll on your phone."
                s "you loose a few brain cells, but who cares!"
                jump cafe
    else:
        s "as you walk out, dr richards brushes past you and slips a note into your pocket."
        s "meet us at the coffee at 5pm."
        s "you wait around until it is time, and walk over to the cafe."
        jump cafe

label cafe:
    scene bg reception with fade
    s "it is 5, and dr richards and dr armstrong walk through the door."
    s "they sit next to you."
    s "are you going to explain yourself?"
    r "no time. but we will try."
    r "the immerse studio is brainwashing -BANG!"
    scene bg black with vpunch
    s "a group of suited men shoot at your new freinds."
    scene bg reception with dissolve
    s "you duck and run away, behind the coffee counter"
    s "the shooting dies down, and you slowly walk out of the shop with everyone else"
    s "Dr armstrong lies flat, dead. She has been shot in the head."
    s "Dr richards sits next to her, visibly huting and in pain. She just got shot in the arm."
    s "She looks up at you"
    r "its them."
    s "who?"
    r "them. They knew."
    s "Who is them?"
    r "The Bosses! The Owners!"
    s "of who?"
    r "you can't be more cluless, can't you."
    r "its all linked, new dawn studios and everything."
    r "but I can't tell you any more, otherwise you'll be dead, like Dr Armstrong"
    r "I have to get out of here."
    s "at this point tears are streaming down her face, as she runs away."
    r "all you have to do is link the dots."
    s "she runs away, but some people are still hurt from the shooting."
    s "you pull out your phone, and call the police"
    s "The police and ambulance arrive promptly."
    w "What happened?"
    s "There was a shooting. My freind got shot, I think she is gone, but their are lots of people who also got hit."
    s "A stream of paramedics came out, helping everyone who was injured."
    w "I think your good to go, I will just grab your phone number for interrogation later."
    s "You sort out the process, and head back to your house."
    scene bg bedroom with fade
    s "it is 9:00, and you are exausted from the day, so you just fall asleep on your bed."
    scene bg black with fade
    scene bg bedroom with fade
    s "You wake up, exausted."
    s "You look at your new watch. Its 8:30!"
    s "You quickly get changed and run out of the house, no time to change."
    scene bg bus with fade
    s "You run to work, because missed the bus, and one comes every hour."
    scene bg reception with fade
    s "You make it to work late."
    s "You watch buzzes."
    s "GO TO BAILEYS OFFICE IMMIDEATLEY"
    scene bg reception with fade
    s "You walk over to her office. She is sitting in their alone."
    b "hey sonny, how are you?"
    s "okay."
    b "i just wanted to have a little mental health check on you."
    s "cool"
    b "do you know about what happened to one of our surgeons?"
    b "Dr Armstrong."
    s "actually. Yes. I was with them."
    b "what!"
    b "what happened? the police are keeping it confidential."
    menu:
        "Lie":
            $ honesty -= 1
            s "I don't really know. We just caught up for coffee, and then a shooter came I guess."
            b "the state of america at the moment"
            s "yes. It is devastating."
            b "You should be free to go to work now!"
            s "thanks for cheking in"
            b "no problem, its my job."
            jump day2

        "Tell the truth":
            $ honesty += 1
            s "they wanted to meet me to tell me something."
            b "and, what did they tell you."
            s "nothing. she got murdered before she could tell me."
            b "Are you feeling okay?"
            menu:
                "Feeling Happy":
                    s "I am feeling good. I didn't really know them."
                    b "Them?"
                    s "Yeah, Dr Armstrong also ran away after the shooting."
                    b "oh, wow. I didn't know this?"
                    s "yeah."
                    b "you should be able to go to work now!"
                    scene bg black with fade
                    jump day2

                "Feeling Sad":
                    s "I am feeling so sad."
                    s "I didn't really know doctor armstrong, but It is still someone who died. An innocent soul."
                    b "Would you like a session in the immerse studio?"
                    s "Your body instantly uplifts. You don't know what it is, but you feel drawn to the idea of going back into the immerse studio."
                    s "Something about it feel so appealing."
                    s "yes!"
                    s "baileys eyes light up."
                    s "I will take you over right now."
                    scene bg therapy_entry with fade
                    s "She takes you over to the studio, and you do the same as yesterday."
                    scene bg black with vpunch
                    scene bg therapy with fade
                    s "You wake up in the bed again, feeling weak."
                    b "How did that go?"
                    s "same as yesterday."
                    b "great."
                    b "are you ready for work?"
                    s "I think so."
                    b "oh, and um, if you have any problems, please just come to my office."
                    s "great!"
                    scene bg reception with fade
                    jump day2

                "Feeling Tired":
                    s "I am just exausted."
                    b "Makes sense. Most customers after having the immerse studio are exaused, but you probably already knew that."
                    s "bailey"
                    b "yes."
                    s "how come I just know everything?"
                    b "you must just be a quick learner!"
                    s "no. but I had like no training."
                    b "everythings really easy to do, I knew you could do it."
                    s "She promptly ends the conversation and walks away"
                    scene bg black with fade
                    jump day2


label day2:
    s "Your watch buzzes for you to go to your next appointment. This time though, it is working in paperwork."
    s "you walk over to the office pod that you have been instructed to go to."
    s "Inside, there is a a drawer. It is locked. You try tapping your watch against it to open it."
    s "ACESS DENIED."
    s "this must be a mistake."
    s "You to open the drawer with force."
    # maybeeee add a minigame here?
    s "the drawer pops open. But you would have never expected what is inside to be inside."
    s "there are loads and loads of hyperrealistic silicone faces."
    s "each one has a tag, and then a photo of the customer."
    s "most of them you don't recognise but one is of somebody famous."
    s "Kim Kardashian?"
    s "You know she likes to come to this cliniqe."
    s "there is also a case file for each mould."
    s "You dig through, until you find the one linked to kim kardashian."
    s "Sudennly it gets a lot weirder."
    s "The folder has all of her behaviours mapped out, all of her memories, all of her beleifes and hobbys"
    s "a full analisis."
    s "The same goes for everysingle mould inside the drawer. A good 15 people. "
    s "what?"
    s "this is so odd."
    s "on the final page though, it reads status: fully replaced."
    s "you spot someone coming, and quickly close the draw with all the stuff"
    t "Hello, I think I'm supposed to be here."
    s "sorry, I think my watch made a mistake."
    t "the watches never make a mistake"
    s "want to see?"
    t "your new right? this is my office."
    s "you show him your watch and he looks suprised."
    t "you {i}are{/i} here?"
    t "I mean then I guess we both have to work here."
    s "could it be a mistake?"
    t "the watch never makes mistakes."
    t "I would trust my life on that watch."
    s "okay."
    s "the doctor walks into the tiny pod, and sits next to you."
    s "there isn't much space, so it is pretty cramped."
    s "whats your name?"
    t "charlseton. What about you?"
    s "sonny. What do you work?"
    t "i am the guest relations executive. I just manage all of the high level clients, and make sure they are having a good time."
    s "cool. I'm a new surgeon. I started yesterday."
    t "good. I gotta get this work done, so it might be a bit auqard, but the watch always does stuff for a reason."
    s "what do you mean?"
    t "Ever since the watch lead me to my happy partner, Luca, I decided to put all my trust into it."
    s "congratulations. How did it happen."
    t "one day, it told me to go to a cafe after work."
    s "we are supposed to listen to this thing outside of work?"
    t "yes, did bailey not tell you? The watch always stays on."
    s "wow. So many rules."
    t "yes, but its new dawn studios. This is the best job in the world! I wake up every single day, happy."
    s "uhh."
    s "you look down at your computer, and continue working on the paperwork for the past appointments you did, and got some paperwork ready for the upcoming."
    s "your watch buzzes, alerting you to go to the welness studio."
    s "I gotta go."
    t "see you!"
    s "you walk out and head over to the welness studio."
    s "you see you have been assined a partner"
    s "it is doctor armstrong?!"
    s "doctor Richards stands at the meeting spot, waiting for you"
    s "hey!"
    r "hello, what was your name again, sonny right?"
    s "I though you ran away?"
    r "i do not know what you are talking about, sorry."
    s "what?"
    r "lets just get this done."
    r "this customer is a high level client, meaning we have to treat them with special care."
    s "is it someone famous?"
    r "I cannot disclose that."
    s "I'm gonna find out anyway."
    s "also, why are you acting so weird?"
    r "I'm not weird."
    s "you walk over to the client meeting spot. The client is chris hemsworth!"
    s "hello sir, my name is sonny and I will be taking through your peptide tint therapy."
    ch "amazing mate! Lets get this."
    ch "I'm doing this with my daughter, is that okay."
    s "that is fine."
    s "you lead them into the welness studio, get them comfortable and sitting down, and begin the treatment."
    s "you take chris, and dr richards takes his daughter to compelete the treatment"
    s "this treatment is more simple, but it does involve needles."
    s "unlike your last treatment, this one goes less smoother."
    s "it turns out chris is scared of needles."
    s "you keep apologising, even though it is not your fault."
    ch "no, don't worry mate, this is my fault. I shouldn't have said yes when India brought it up."
    i "sorry dad."
    ch "no its also not your fault, its your birthday,  love."
    s "you keep working through the treatment, until eveutnally both of you are finished."
    r "would you guys like a free treatment in the immerse studio?"
    ch "whats that?"
    r "it is our immersive studio that brings your body into balance. It really a magical experience."
    ch "what do you think, india?"
    r "unfortunatley the immerse studio is 18+. But don't worry we will take inda to do something special while doing it."
    ch "how long does it take?"
    r "around an hour."
    i "you should do it dad."
    ch "Okay, I'm listening to india today, so I guess that is what we are doing!"
    r "good to hear."
    r "sonny will take india."
    s "you take india, and ask her what she wants to do."
    i "what do you think?"
    s "i could give you a facial?"
    i "sounds good."
    s "you take her to the facial room, and begin the process."
    s "so whats it like having chris hemsworth as a dad?"
    i "it is good. The only bad thing is that he isn't home often, but I can live with that."
    s "thats good."
    i "how did you get into this industry?"
    s "I don't really know. My parents used to be plastic surgeons, and I just followed in their footsteps."
    i "I did the same thing, I want to become an actor too!"
    s "thats so cool!"
    s "i bet your freinds must be so jealous."
    i "I don't really have many freinds."
    s "what!"
    s "your so cool though!"
    i "To you, but not to teen girls. they can be so mean."
    s "I understand. I used to be friends with some girls, but one day, they just ghosted me."
    i "for no reason?"
    s "for no reason. I ssaw them around, and it was really aquard. "
    s "but now i am sucessful, and happy and thriving."
    i "thats cool."
    scene bg black with fade 
    s "it is lunch time, so you go the the canteen."
    s "what food do you pick?"
    s "main"
    menu:
        "chicken parm":
            s "yum"
            jump side
        "healthy tofu bao buns":
            $ healthy += 1
            s "yum"
            jump side
        "pad thai":
            s "yum"
            jump side
label side:
    "pick your side"
    menu:
        "salad":
            $ healthy += 1
            "yum"
            jump dessert
        "garlic bread":
            "yum"
            $ healthy -= 1
            jump dessert
        "rice":
            "yum"
            jump dessert
        "grilled corn":
            "yuum"
            jump dessert

label dessert:
    "pick your dessert"
    menu:
        "low cal rice pudding":
            $ healthy += 1 
            "yum"
            jump lunchies
        "creme caramel":
            $ healthy -= 1
            "yum"
            jump lunchies
        "carrot cake":
            "yum"
            jump lunchies

label lunchies:
        s "you sit by yourself and eat your lunch. It tastes good, just how you enjoy it."
        s "Your watch beeps, and your off to your next appointment."
        s "for some reason, it is the same people as you did for the immerse studio."
        s "Sophia and Ajay"
        so "Hi Sonny! Me and my boyfreind loved the immerse studio yesterday so much, that we decided we wanted to do it again!"
        s "Great! Lets do the same again."
        s "while you walk over, you ask them a few questions."
        s "so, what did you like about it last time?"
        so "i just felt so like, knowledgable after"
        aj "yeah, it felt like all my stress just dissapeared away"
        so "like burning a page of paper"
        aj "thats so poetic darling."
        s "But do you know What, exactly it did?"
        so "i am in a really tough state right now, so I'm not qualified to talk about my expeirence"
        aj "same."
        s "But can you just describe it? I am really interested"
        so "i would just rather keep my expereicne private"  
        aj "yes, can we just get this overwith, I can't wait."
        s "you take them to the entry, but can't help but notice how weird they are acting"
        s "its like the expeirence changed them"
        s "and now they are addicted to it?"
        s "your watch tells you to leave the current pacient and move onto the next one"
        s "you get the little apointment over with, and then it is time to go home"
        s "when you get home, you research the studios history."
        s "they did a good job of clearing anything negative off the interernet."
        s "but you found a reddit post, from a deleted user with no upvotes or comments"
        s "it reads:"
        s "{i}i saved up years for the new dawn studios, for the immerse expereince because I heard that it would heal all greif and trauma.{/i}"
        s "{i}when i payed and showed up, what I expereicned was a lot worse. I suspect they are drugging users, with their 'technology' and somehow altering their brains.{/i}"
        s "{i}this process also results in the user being hooked, and addicted.{/i}"
        s "{i}i don't know how to fight against this. They are a really big corporation, with stakeholders as ceos of apple{/i}"
        s "{i}please share this, screenshot it, before it gets taken down.{/i}"
        s "what!?"
        s "my suspisions were not crazy?"
        s "I'm not the only one who sees this."
        s "i feel like their are two different things going on."
        s "the silicone faces and the immerse studio."
        s "how could they be linked?"
        s "you keep thinking at your desk, until it is time for bed, and you come to no conclusion."
        scene bg black with fade
        s "a new morning."
        s "a new opportunity."
        s "a new day"
        s "a new me."
        s "today, I am ready to conquer the world."
        s "i work for the best corporation in the world!"
        s "your old atudide has died. You feel happy as ever."
        s "you feel smart, funny, and that everything is going your way!"
        s "and you can't wait to get to work."
        s "KNOCK KNOCK NOCK"
        s "you run over to the door to open it."
        s "you slowly open the door and a familiar face answers"
        r "Sonny! The procedure has taken over your brain by now. Your probably really confused, but the Dr Richards you see at work isn't me."
        r "new dawn studios created it."
        s "new dawn studios wouldn't do anything like that!"
        s "she talks to someone on her phone at the same time"
        r "the drugs have taken over him."
        s "she nods when the person suggests something to her."
        r "come with me."
        s "no. why?"
        r "just come."
        s "she grabs you by the arm and drags you down the stairs into her car."
        s "where are you taking me?"
        r "secret."
        s "tell me! what did i do?"
        r "you didn't do anything."
        s "you are getting more confused by the second."
        s "the car stops as it arrives at the destination."
        s "you get out. Your at new dawn studios"
        s "this morning, it feels like its impossible to feel negative"
        s "thanks for taking me to work!"
        r "i am not taking you to work. Follow me."
        s "you walk inside, as dr richards takes you to the immerse therapy room, and instructs you to go in"
        scene bg white with vpunch
        scene bg black with vpunch
        scene bg white with vpunch
        scene bg black with vpunch
        r "Sonny, wake up"
        s "you hear her voice, but you can't"
        scene bg white with vpunch
        scene bg black with vpunch
        scene bg white with vpunch
        scene bg black with vpunch
        s "you slowly gain conciousness"
        r "Sonny! We have to get out of here."
        s "what happend?"
        r "we stopped the virus from spreading through your head. Your not 'brainwashed' anymore."
        s "what?"
        s "i was happy. I was free. I was one with myself."
        r "you were brainwashed. Thats what the immerse studio does. It brainwashes you."
        s "Why should I trust you?"
        s "you feel like normal, but miss the old feeling, and your old beleifs."
        r "I saved you, sonny."
        s "What?"
        r "When you go to the immerse studio, they put a gas into the air. It is a mix of a drug that knocks you out, niccotine, for addiction, and a phycadelic to make the 'expeirice' "
        r "then they put you into a surgery, that only the trusted surgeons do, where they alter your brain to make you how they want to make you."
        r "and sometimes, they construct a doppleganger, to take over your life. And they kill you."
        r "there are 50+ celebrites that they have made dopplegangers for."
        r "tom cruise, kim kardashian, and all of the people that have been here."
        s "why?"
        r "the dopplgangers transfer money to the new dawn studios account, in return for getting to live a celebrity life."
        s "so can we expose them?"
        r "no"
        r "they kill anyone who knows. they are always watching. they killed dr armstrong."
        r "they tried to kill me, and are trying to kill you."
        s "what do you respond with"
        menu:
            "say you will die as long as you save lives":
                $ courage += 1
                s "i want to sacrifice myself"
                r "call the police"
                jump big_choice
            "say you want to keep working and don't care":
                s "i want to keep working for them. It is a good job, and I don't really care"
                r "you can't be serious sonny. I know your a good guy, are you sure you want to do this."
                menu:
                    "no":
                        jump big_choice
                    "no - its the only choice":
                        jump big_choice
            "say you don't know what to do":
                s "I don't know what to do?" 
                s "I'm just a person"
                s "what can I do?"
                r "call the police."
                s "that is so useless."
                s "one person can't do anything against a massive corporation."
                s "its useless. I want to help, but I don't see the point if I am going to die for so reason."
                r "just try"
                jump big_choice

label big_choice:
    s "you get out your phone, hands trembling."
    s "you open the phone app"
    s "you type in"
    s "0"
    s "0"
    s "0"
    s "ring ring"
    p "this is triple 0, what is your emergency?"
    s "there is extreemly fruadulent activity under new dawn spa."
    p "do you think we care about new dawn?"
    p "New dawn is making people pretteyer"
    p "new dawn is not bad in anyway."
    p "and even if we were on your side, unfortunatley, you don't have any proof!"
    r "the police are corrupt sonny. Great."
    s "you hang up the phone."
    r "what can we do now?"
    r "I don't know. I'm giving up."
    s "How long have you known."
    r "I just found out a week ago. Why does it matter"
    s "Did you have any other ideas on how to stop them?"
    r "all of them were really bad ideas. I don't know what I could do."
    s "Just tell me them. They can't be that bad."
    r "I don't know, just like maybe."
    s "what?"
    r "take of our watches?"
    s "why would that help?"
    r "the watches control us. We blindly follow their instuctions every single day. For what?"
    s "Because it is our job?"
    r "Because we are being controlled!"
    s "you and dr richards take off your watches, and you smash them"
    s "thats done, now what?"
    r "we need proof. Solid proof that they are doing this."
    s "the drawer!"
    r "what?"
    s "there is a drawer with all of the faces in a cabinet! We have to get it and use it as evidence!"
    r "great idea!"
    s "you and dr richards run over to the office spaces. Somebody lunges out from behind to attck you."
    s "you shove them away and sprint as fast as you can."
    s "you lock the door behind you, and take a mask and all the files."
    s "then you run outside of the window. You sprint away, and run to the police."
    return
# end of the story nooooo