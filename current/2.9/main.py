#libraries
import machine
from machine import Pin, I2C
from machine import ADC
from ssd1306 import SSD1306_I2C
from time import sleep
import random
import framebuf

#oled check & setup
i2c = I2C(0, scl=Pin(1), sda=Pin(0))
oledworks = i2c.scan()
print(i2c.scan())
i2c = I2C(0, scl=Pin(1), sda=Pin(0))
oled = SSD1306_I2C(128, 64, i2c)

#buzzer setup
buzzer = machine.PWM(machine.Pin(15))
intro_freq = 0
def beep(freq, duration):
    buzzer.freq(freq)
    buzzer.duty_u16(32767)
    sleep(duration)
    buzzer.duty_u16(0)
    

#temperature sensor
sensor = ADC(4)
reading = sensor.read_u16()
conversion_factor = 3.3 / 65535
reading = sensor.read_u16() * conversion_factor
temperature = 27 - (reading - 0.706) / 0.001721

#buttons
button1 = machine.Pin(3,machine.Pin.IN,
                     machine.Pin.PULL_UP)

button2 = machine.Pin(2,machine.Pin.IN,
                     machine.Pin.PULL_UP)
#misc
oled.fill(0)
onboardLED = machine.Pin("LED",machine.Pin.OUT)
cheeseOS_ver = "Ver 2.9"

#intro sequence
for y in range(64):
    oled.line(0, y, 127, y, 1)
    intro_freq += 5
    onboardLED.on()
    beep(500 + intro_freq,0.01)
    onboardLED.off()
    oled.show()
    sleep(0.008)
    
     
sleep(0.1)
 
oled.fill(0)
oled.show()
buzzer.freq(1500)
buzzer.duty_u16(32767)

sleep(0.1)

buzzer.duty_u16(0)

oled.text("cheeseOS",34,28)
oled.text(cheeseOS_ver,36,37)
oled.rect(2,0,8,9,1)
oled.text("c",2,0)
oled.text("Copyright 2026",12,0)
oled.line(30,36,100,36,1)
oled.line(10,40,25,18,1)
oled.line(10,42,25,20,1)
oled.line(25,20,25,42,1)
oled.line(25,42,10,42,1)
oled.text("c",15,16)
oled.text("h",11,22)
oled.text("e",7,28)
oled.text("e",5,34)
oled.text("s",3,40)
oled.text("e",1,46)
oled.rect(9,43,17,9,1)
oled.text("O",10,44)
oled.text("S",18,44)
oled.show()
sleep(0.2)
beep(990,0.5)
sleep(0.05)
beep(1500,0.2)
beep(1500,0.2)
sleep(0.1)
beep(1200,0.3)
sleep(0.1)
beep(1990,0.1)
sleep(0.2)
beep(2080,0.4)
sleep(1)
for i in range(3):
    oled.text("cheeseOS",34,28)
    oled.line(30,36,100,36,1)
    oled.text("initialising",15,56)
    oled.show()
    onboardLED.on()
    sleep(0.2)
    onboardLED.off()
    beep(1000,0.1)
    
    oled.fill(0)
    oled.text("cheeseOS",34,28)
    oled.text(cheeseOS_ver,36,37)
    oled.rect(2,0,8,9,1)
    oled.text("c",2,0)
    oled.text("Copyright 2026",12,0)
    oled.line(30,36,100,36,1)
    oled.line(10,42,25,20,1)
    oled.line(25,20,25,42,1)
    oled.line(25,42,10,42,1)
    oled.text("c",15,16)
    oled.text("h",11,22)
    oled.text("e",7,28)
    oled.text("e",5,34)
    oled.text("s",3,40)
    oled.text("e",1,46)
    oled.rect(9,43,17,9,1)
    oled.text("O",10,44)
    oled.text("S",18,44)
    oled.show()
    sleep(0.5)
     
oled.text("cheeseOS",34,28)
oled.line(30,36,100,36,1)
oled.text("Press Button",8,56)
oled.show()
buzzer.freq(1200)
buzzer.duty_u16(10000)
sleep(0.3)
buzzer.duty_u16(0)
while True:
    if button1.value() == 0 or button2.value() == 0:
        beep(1500,0.1)
        sleep(0.2)
        beep(800,0.1)
        sleep(0.05)
        beep(2000,0.2)
        break
 
#program select
program_page = 1
program_hover = 0

page1 = [
    ("Gallery", "gallery"),
    ("System Specs", "system specs"),
    ("Home", "home"),
    ("Lucky Cheese", "lucky cheese"),
    ("Dice", "dice"),
    ("Next Page", "next")
]

page2 = [
    ("Text", "text"),
    ("Calculator", "calculator"),
    ("Command List", "command list"),
    ("Test", "test"),
    ("Previous Page", "previous")
]


def draw_program_menu():
    oled.fill(0)
    oled.text("Choose Program",5,0)
    if program_page == 1:
        programs = page1
    else:
        programs = page2

    for i in range(len(programs)):
        name = programs[i][0]
        y = 8 + (i * 8)
        if i == program_hover:
            oled.line(0,y - 2,128,y - 2,1)
            oled.line(0,y - 1,128, y - 1,1)
            oled.line(0,y,128,y,1)
            oled.line(0,y + 1,128, y + 1,1)
            oled.line(0,y + 2,128, y + 2,1)
            oled.line(0,y + 3,128, y + 3,1)
            oled.line(0,y + 4,128, y + 4,1)
            oled.line(0,y + 5,128, y + 5,1)
            oled.line(0,y + 6,128, y + 6,1)
            oled.line(0,y + 7,128, y + 7,1)
            oled.text(name,0,y,0)
        
        else:
            oled.text(name,0,y,1)
    
            
    oled.text("Page " + str(program_page),65,56)
    oled.show()


while True:

    draw_program_menu()
    if button1.value() == 0:
        beep(2500, 0.1)
        if program_page == 1:
            program_hover = (program_hover + 1) % len(page1)
        else:
            program_hover = (program_hover + 1) % len(page2)
        while button1.value() == 0:
            sleep(0.01)
            
    if button2.value() == 0:
        beep(1800, 0.1)

        if program_page == 1:
            selected = page1[program_hover][1]
        else:
            selected = page2[program_hover][1]

        if selected == "next":
            program_page = 2
            program_hover = 0

        elif selected == "previous":
            program_page = 1
            program_hover = 0
        else:
            function_desired = selected
            break
        
        while button2.value() == 0:
            sleep(0.01)
            
#text function
if function_desired == "text":
    beep(2000,0.1)
    onboardLED.on()
    sleep(0.2)
    onboardLED.off()
    print("see OLED screen for instructions")
    print("carry out instructions on the computer")
    print("see results on OLED")
    #oled text instructions
    oled.fill(0)
    oled.text("enter text on",0,0)
    oled.text("the laptop.",0,8)
    oled.text("then put XY pos",0,16)
    oled.text("for where it go.",0,24)
    oled.text("see commands in",0,32)
    oled.text("command list in",0,40)
    oled.text("function select.",0,48)
    oled.text("press reset btn",0,56)
    oled.show()


    #line 1 inputs
    line1 = (input("Enter Your Text"))
    line1x = int(input("Enter The X Position"))
    line1y = int(input("Enter The Y Postition"))
    #line 2 inputs
    line2 = (input("Enter Your Text"))
    line2x = int(input("Enter The X Position"))
    line2y = int(input("Enter The Y Postition"))
    #line 3 inputs
    line3 = (input("Enter Your Text"))
    line3x = int(input("Enter The X Position"))
    line3y = int(input("Enter The Y Postition"))
    #print the lines
    #fill
    if line1 == "fill" and line2 == "fill" and line3 == "fill":
        oled.fill(0)
        oled.fill(1)
        oled.show()

    #pixel
    elif line1 == "pixel" and line2 == "pixel" and line3 == "pixel":
        oled.fill(0)
        oled.pixel(line1x,line1y,1)
        oled.pixel(line2x,line2y,1)
        oled.pixel(line3x,line3y,1)
        oled.show()
         
    #temp
    elif line1 == "temp" and line2 == "temp" and line3 == "temp":
        oled.fill(0)
        oled.text("chip temp is:",0,0)
        oled.text(str(round(temperature,1)) + "C",0,17)
        oled.show()
    
    #cheese
    elif line1 == "cheese" and line2 == "cheese" and line3 == "cheese":
        oled.fill(0)
        while True:
            #draw cheese
            for i in range(150):
                cheesex = (random.randint(-30,127))
                cheesey = (random.randint(-10,64))
                oled.text("cheese",cheesex,cheesey)
                beep(2000,0.05)
                oled.show()
                sleep(0.05)
            
            #erase cheese
            for i in range(150):
                cheesex = (random.randint(-30,127))
                cheesey = (random.randint(-10,64))
                oled.text("cheese",cheesex,cheesey,0)
                beep(800,0.05)
                oled.show()
                sleep(0.05)
                
            pass
            
            
     
    #text
    else:
        oled.fill(0)
        oled.text(line1,line1x,line1y)
        oled.text(line2,line2x,line2y)
        oled.text(line3,line3x,line3y)  
        oled.show()

#command list       
elif function_desired == "command list":
    beep(2000,0.1)
    onboardLED.on()
    sleep(0.2)
    onboardLED.off()
    oled.fill(0)
    oled.text("set all to pixel,",0,0)
    oled.text("for just pixels.",0,8)
    oled.text("set all to fill,",0,16)
    oled.text("for filled OLED.",0,24)
    oled.text("set all to temp,",0,32)
    oled.text("for chip temp",0,40)
    oled.text("set all to cheese",0,48)
    oled.text("for much cheese",0,56)
    oled.show()
   
#calculator function
elif function_desired == "calculator":
 onboardLED.on()
 sleep(0.2)
 onboardLED.off()
 oled.fill(0)
 oled.text("Which of these:",0,0)
 oled.text("Add,",0,8)
 oled.text("Multiply,",0,16)
 oled.text("Divide,",0,24)
 oled.text("or Subtract",0,32)
 oled.show()
  
  
 mathfunction = input("Multiply, Add, Divide or Subtract?")
 mathfunction = mathfunction.lower()
  
 oled.fill(0)
 oled.text("Enter first number",0,0)
 oled.show()
  
 input1 = int(input("What is your first number?"))
  
 oled.fill(0)
 oled.text("Enter second number",0,8)
 oled.show()
 input2 = int(input("What is your second number?"))
  
 if mathfunction.lower() == "add":
     result = input1 + input2
     oled.fill(0)
     oled.text("Result: " + str(result), 0, 0)
     oled.show()
     oled.show()

     
 elif mathfunction.lower() == "multiply":
     result = input1 * input2
     oled.fill(0)
     oled.text("Result: " + str(result), 0, 0)
     oled.show()
     oled.text("Press reset button",0,8)
     oled.text("For new calculation",0,16)
     oled.show()
     
 elif mathfunction.lower() == "divide":
     result = input1 / input2
     oled.fill(0)
     oled.text("Result: " + str(result), 0, 0)
     oled.show()
     oled.text("Press reset button",0,8)
     oled.text("For new calculation",0,16)
     oled.show()

     
 elif mathfunction.lower() == "subtract":
     result = input1 - input2
     oled.fill(0)
     oled.text("Result: " + str(result), 0, 0)
     oled.show()

     
     
#home system
elif function_desired == "home":
     beep(2000,0.1)
     onboardLED.on()
     sleep(0.2)
     onboardLED.off()
     #oled home instructions
     oled.fill(0)
     oled.text("welcome to the",0,0)
     oled.text("cheeseOS home",0,8)
     oled.text("system, enter",0,16)
     oled.text("time, date, etc",0,24)
     oled.text("on the laptop",0,32)
     oled.show()
      
     #time and date inputs
     minute = int(input("Please Enter The Current Minute"))
     hour = int(input("Please Enter The Current Hour"))
     date = int(input("Please Enter The Date (day number)"))
     day = input("Please Enter The Day (MON, TUE, etc)")
     month = input("Please Enter The Month (JAN, FEB, etc)")
     print("Thank you!")
     #initial home display
     oled.fill(0)
     for y in range(12):
         oled.line(0, y, 127, y, 1)
         oled.show()
         sleep(0.02)
     
     #time and date
     timestring = "{:02}:{:02}".format(hour, minute)
     oled.text(timestring, 0, 3, 0)
     oled.text(str(day),45,3,0)
     oled.text(str(date) + (" ") + str(month),75,3,0)
     #oled diagnostics
     if oledworks == [60]:
         oled.text("OLED:",70,20)
         oled.line(75,30,118,30,1)
         oled.line(110,22,115,28,1)
         oled.line(114,28,125,18,1)
         sleep(0.3)
     
     #chip temperature
     oled.text("temp:",40,35)
     oled.line(45,45,125,45,1)
     oled.text(str(round(temperature,1)) + "C",85,35)
     #logo
     oled.line(10,40,25,18,1)
     oled.line(10,42,25,20,1)
     oled.line(25,20,25,42,1)
     oled.line(25,42,10,42,1)
     oled.text("c",15,16)
     oled.text("h",11,22)
     oled.text("e",7,28)
     oled.text("e",5,34)
     oled.text("s",3,40)
     oled.text("e",1,46)
     oled.rect(9,43,17,9,1)
     oled.text("O",10,44)
     oled.text("S",18,44)
     #cheeseOS text
     oled.text(cheeseOS_ver,54,54)
     oled.line(50,66,110,66,1)
     oled.text("c",0,54) 
     oled.text("h",6,54)
     oled.text("e",12,54)
     oled.text("e",18,54)
     oled.text("s",24,54)
     oled.text("e",30,54)
     oled.text("OS",36,54)
     oled.show()
     buzzer.freq(1000)
     buzzer.duty_u16(32767)
     sleep(0.1)
     buzzer.duty_u16(0)
     
     #updating home display
     while True:
         sleep(60)

         minute += 1

         if minute >= 60:
             minute = 0
             hour += 1

         if hour >= 24:
             hour = 0
             date += 1
             print(day)
             if day == "MON":
                 day = "TUE"
                 
             elif day == "TUE":
                 day = "WEN"
                 
             elif day == "WEN":
                 day = "THU"
                 
             elif day == "THU":
                 day = "FRI"
                 
             elif day == "FRI":
                 day = "SAT"
                 
             elif day == "SAT":
                 day = "SUN"
                 
             elif day == "SUN":
                 day = "MON"

         oled.fill(0)
         beep(500,0.3)
         onboardLED.on()
         sleep(0.1)
         onboardLED.off()
         for y in range(12):
             oled.line(0, y, 127, y, 1)
             oled.show()
             sleep(0.02)
          
          

         #time and date
         timestring = "{:02}:{:02}".format(hour,minute)
         oled.text(timestring,0,3,0)
         oled.text(str(day),45,3,0)
         oled.text(str(date) + (" ") + str(month),75,3,0) 
         #oled diagnostics
         if oledworks == [60]:
             oled.text("OLED:",70,20)
             oled.line(75,30,118,30,1)
             oled.line(110,22,115,28,1)
             oled.line(114,28,125,18,1)
             oled.show()
         
         #chip temperature
         sleep(0.05)
         oled.text("temp:",40,35)
         oled.line(45,45,125,45,1)
         oled.text(str(round(temperature,1)) + "C",85,35)
         oled.show()
         sleep(0.05)
         #logo
         oled.line(10,40,25,18,1)
         oled.line(10,42,25,20,1)
         oled.line(25,20,25,42,1)
         oled.line(25,42,10,42,1)
         oled.text("c",15,16)
         oled.text("h",11,22)
         oled.text("e",7,28)
         oled.text("e",5,34)
         oled.text("s",3,40)
         oled.text("e",1,46)
         oled.rect(9,43,17,9,1)
         oled.text("O",10,44)
         oled.text("S",18,44)
         #cheeseOS text
         oled.text(cheeseOS_ver,54,54)
         oled.show()
         sleep(0.05)
         oled.line(50,66,110,66,1)
         oled.show()
         sleep(0.05)
         oled.text("c",0,54)
         oled.show()
         sleep(0.05)
         oled.text("h",6,54)
         oled.show()
         sleep(0.05)
         oled.text("e",12,54)
         sleep(0.05)
         oled.text("e",18,54)
         oled.show()
         sleep(0.05)
         oled.text("s",24,54)
         oled.show()
         sleep(0.05)
         oled.text("e",30,54)
         oled.show()
         sleep(0.05)
         oled.text("OS",36,54)
         oled.show()
          
      
#system specs        
elif function_desired == "system specs":
    oled.fill(0)
    beep(2000,0.1)
    onboardLED.on()
    sleep(0.2)
    onboardLED.off()
    page = 1
    oled.text("Chip: RP2040.",0,0)
    oled.text("CPU clock:133MHz",0,8)
    oled.text("OS: cheeseOSV2.9",0,16)
    oled.text("RAM: 264KB",0,24)
    oled.text("Screen: ssd1306 OLED",0,32)
    oled.text("Cheese: Gromit",0,40)
    oled.text("Page 1",60,55)
    oled.show()
    
    while True:
        if button1.value() == 0 or button2.value() == 0:
            onboardLED.on()
            sleep(0.05)
            beep(1400,0.1)
            onboardLED.off()
            if page == 1:
                page = 2
                oled.fill(0)
                oled.text("Board: RasPiPico",0,0)
                oled.text("Temp:" + str(round(temperature,1)) + "C",0,8)
                oled.text("Screen: Fine",0,16)
                oled.text("Buzzer: Fine",0,24)
                oled.text("Buttons: Fine",0,32)
                oled.text("Horus: Rising",0,40)
                oled.text("Page 2",65,55)
                oled.show()
            
            elif page == 2:
                page = 3
                oled.fill(0)
                oled.text("VCC - VBUS",0,0)
                oled.text("GND - GND23",0,8)
                oled.text("SCL - GPI",0,16)
                oled.text("SDA - GPD",0,24)
                oled.text("BUZZTOP - GP15",0,32)
                oled.text("BUZZBTM - GND28",0,40)
                oled.text("Page 3",65,55)
                oled.show()
            
            elif page == 3:
                page = 4
                oled.fill(0)
                oled.text("BTN1TOP - GND13",0,0)
                oled.text("BTN1BTM - GP3",0,8)
                oled.text("BTN2TOP - GND3",0,16)
                oled.text("BTN2BTM - GP2",0,24)
                oled.text("Page 4",65,55)
                oled.show()
            
            elif page == 4:
                page = 1
                oled.fill(0)
                oled.text("Chip: RP2040.",0,0)
                oled.text("CPU clock:133MHz",0,8)
                oled.text("OS: cheeseOSV2.9",0,16)
                oled.text("RAM: 264KB",0,24)
                oled.text("Screen: ssd1306 OLED",0,32)
                oled.text("Cheese: Gromit",0,40)
                oled.text("Page 1",65,55)
                oled.show()
                
                
                
     
    
      
#game      
elif function_desired == "lucky cheese":
    def show_drawn_card1():
        oled.fill_rect(40,25,10,15,1)
        oled.text("1",41,29,0)
      
    def show_drawn_card2():
        oled.fill_rect(75,25,10,15,1)
        oled.text("2",76,29,0)
      
    def reveal_card1():
        onboardLED.on()
        beep(1200,0.2)
        onboardLED.off()
        oled.fill(0)
        oled.text("Dealer",40,0)
        oled.text("You",50,55)
        oled.text("Bet",0,0)
        oled.text(str(bet),0,8)
        oled.text(str(coins),8,55)
        oled.show()
        draw_coin()
        oled.show()
        #your card
        oled.rect(75,49,10,15,1)
        oled.text(str(card1value),76,53)
        #dealer's card
        oled.rect(29,0,10,15,1)
        oled.text(str(card2value),30,4)
        oled.show()
      
      
    def reveal_card2():
        onboardLED.on()
        beep(700,0.2)
        onboardLED.off()
        oled.fill(0)
        oled.text("Dealer",40,0)
        oled.text("You",50,55)
        oled.text("Bet",0,0)
        oled.text(str(bet),0,8)
        oled.text(str(coins),8,55)
        oled.show()
        draw_coin()
        oled.show()
        #your card
        oled.rect(75,49,10,15,1)
        oled.text(str(card2value),76,53)
        #dealer's card
        oled.rect(29,0,10,15,1)
        oled.text(str(card1value),30,4)
        oled.show()
        
      
    def draw_coin():
        oled.fill_rect(1,53,7,10,5)
        oled.pixel(1,62,0)
        oled.pixel(7,62,0)
        oled.pixel(1,53,0)
        oled.pixel(7,53,0)
        oled.line(4,55,4,61,0)

      
      
    
    
    coins = 5
    card1status = 0
    card2status = 0
    oled.fill(0)
    oled.show()
    beep(1200,1)
    sleep(0.1)
    beep(1200,0.1)
    while True:
        oled.fill(0)
        if coins <= 0:
            oled.fill(0)
            print("Game Over")
            oled.text("Game Over",25,30)
            sleep(5)
            coins = 5
            continue
        
        card1value = random.randint(1,5)
        card2value = random.randint(1,5)
        def gameUI():
            oled.fill(0)
            #text
            oled.text("Bet",0,0)
            oled.text("Dealer",40,0)
            oled.text("You",50,55)
            oled.text(str(coins),8,55)
            oled.show()
            #coin icon
            draw_coin()
            oled.show()
            #cards
            show_drawn_card1()
            show_drawn_card2()
            
            oled.show()
            
        #game
        gameUI()
        bet = 1
        oled.text("Bet?",45,16)
        oled.show()
            
        while True:
            if button1.value() == 0:
                oled.text("Bet?",45,16)
                oled.text(str(bet),0,8)
                oled.show()
                bet += 1
                oled.text("+1",10,20)
                oled.show()
                beep(1000,0.2)
                onboardLED.on()
                sleep(0.3)
                onboardLED.off()
                oled.fill(0)
                gameUI()
                oled.text("Bet?",45,16)
                oled.text(str(bet),0,8)
                oled.show()
                
            if button2.value() == 0:
                onboardLED.on()
                beep(2000,0.1)
                onboardLED.off()
                oled.fill(0)
                gameUI()
                oled.text("Pick Card",25,16)
                break
        
        sleep(0.5)
        oled.text(str(bet),0,8)
        oled.show()
        if bet > coins:
            print(bet)
            print(coins)
            print("Buddy, you can't bet more than you have.")
            continue
         
        oled.text("Pick Card",25,16)
        oled.show()
        while True:
            if button1.value() == 0:
                card_picked = 1
                onboardLED.on()
                sleep(0.05)
                onboardLED.off()
                break
            
            elif button2.value() == 0:
                card_picked = 2
                onboardLED.on()
                sleep(0.05)
                onboardLED.off()
                break
            
        if card_picked == 1:
            reveal_card1()
            oled.show()
            sleep(5)
            
        elif card_picked == 2:
            reveal_card2()
            oled.show()
            sleep(5)
            
            
        if card_picked == 1:
            if card1value == card2value:
                oled.fill(0)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("Draw!",38,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
                
            if card1value > card2value:
                oled.fill(0)
                coins = coins + (bet * 2)
                oled.text("+" + str((bet * 2)),2,46)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("You Won!",32,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
                
            if card1value < card2value:
                oled.fill(0)
                coins = coins - bet
                oled.text("-" + str(bet),2,46)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("You Lost...",30,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
            
        if card_picked == 2:
            if card2value == card1value:
                oled.fill(0)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("Draw!",38,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
                
            if card2value < card1value:
                oled.fill(0)
                coins = coins - bet
                oled.text("-" + str(bet),2,46)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("You Lost...",30,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
                
            if card2value > card1value:
                oled.fill(0)
                coins = coins + (bet * 2)
                oled.text("+" + str((bet * 2)),2,46)
                oled.text("Bet",0,0)
                oled.text("Dealer",40,0)
                oled.text("You",50,55)
                oled.text(str(bet),0,8)
                oled.text(str(coins),8,55)
                oled.show()
                draw_coin()
                oled.text("You Won!",32,30)
                oled.show()
                sleep(3)
                oled.fill(0)
                oled.show()
                
            
            



elif function_desired == "dice":
    dice_typeHover = 1
    def dice_selectUI():
        oled.fill(0)
        oled.text("Choose Dice",10,0)
        oled.text("D3",0,9)
        oled.text("D6",0,18)
        oled.text("D12",0,26)
        oled.text("D20",0,34)
        oled.show()
        
    
    while True:
        oled.fill(0)
        oled.show()
        beep(2000,0.1)
        while True:
            if button1.value() == 0:
                if dice_typeHover <= 3:
                    onboardLED.on()
                    dice_typeHover += 1
                    beep(2400,0.1)
                    onboardLED.off()
                else:
                    onboardLED.on()
                    dice_typeHover = 1
                    beep(2400,0.1)
                    onboardLED.off()
            
            if dice_typeHover == 1:
                oled.fill(0)
                dice_selectUI()
                oled.rect(110,11,2,2,1)
                oled.show()    
                if button2.value() == 0:
                    dice_type = 3
                    break
                oled.show()
            
            elif dice_typeHover == 2:
                oled.fill(0)
                dice_selectUI()
                oled.rect(110,20,2,2,1)
                oled.show()
                if button2.value() == 0:
                    dice_type = 6
                    break
                oled.show()
            
            elif dice_typeHover == 3:
                oled.fill(0)
                dice_selectUI()
                oled.rect(110,28,2,2,1)
                oled.show()
                if button2.value() == 0:
                    dice_type = 12
                    break
                oled.show()
            
            elif dice_typeHover == 4:
                oled.fill(0)
                dice_selectUI()
                oled.rect(110,36,2,2,1)
                oled.show()
                if button2.value() == 0:
                    dice_type = 20
                    break
                oled.show()
            
            
                
            
        oled.fill(0)   
        oled.text("you have picked a",0,0)
        oled.text("D",0,8)
        oled.text(str(dice_type),6,8)
        oled.show()
        sleep(2)
        for i in range(20):
            rollingx = random.randint(-20,127)
            rollingy = random.randint(-10,64)
            oled.text("Rolling...",rollingx,rollingy)
            beep(1300,0.05)
            onboardLED.on()
            sleep(0.15)
            onboardLED.off()
            oled.show()
    
        dice_result = random.randint(1,int(dice_type))
        oled.fill(0)
        oled.text("You rolled a:",10,0)
        oled.text(str(dice_result),50,20)
        oled.text("Roll again?",20,50)
        oled.show()
        while True:
            if button1.value() == 0 or button2.value() == 0:
                roll_again = "yes"
                break
            
        if roll_again == "yes":
            pass
            
    

elif function_desired == "test":
    oled.fill(0)
    oled.show()
    onboardLED.on()
    while True:
        if button1.value() == 0:
            oled.text("button 1",0,0)
            oled.show()
        
        elif button2.value() == 0:
            oled.text("button 2",0,20)
            oled.show()
        else:
            oled.fill(0)
            oled.show()

elif function_desired == "gallery":
    def load_image(filename):
        with open(filename, "rb") as file:
            data = bytearray(file.read())

        image = framebuf.FrameBuffer(
            data,
            128,
            64,
            framebuf.MONO_VLSB
        )

        return image

    images = [
        ("Gromit", "gromit.bin"),
        ("Arthur", "arthur.bin"),
        ("Wallace", "wallace.bin"),
        ("Wales", "welsh.bin"),
        ("Aquilla", "aquilla.bin"),
        ("CheeseOS", "cheese.bin")
    ]

    sprite = 0

    while True:
        name, filename = images[sprite]
        image = load_image(filename)
        oled.fill(0)
        oled.blit(image,0,9)
        oled.show()
        while button1.value() != 0 and button2.value() != 0:
            sleep(0.1)
            
        beep(2000, 0.1)
        sprite = (sprite + 1) % len(images)
        while button1.value() == 0 or button2.value() == 0:
            sleep(0.1)
