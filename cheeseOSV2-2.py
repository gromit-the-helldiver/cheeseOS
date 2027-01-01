#libraries
import machine
from machine import Pin, I2C
from machine import ADC
from ssd1306 import SSD1306_I2C
from time import sleep
import random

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

#misc
oled.fill(0)
onboardLED = machine.Pin("LED",machine.Pin.OUT)

#intro sequence
for y in range(64):
    oled.line(0, y, 127, y, 1)
    intro_freq += 5
    beep(500 + intro_freq,0.01)
    oled.show()
    sleep(0.02)
     
sleep(0.1)
 
oled.fill(0)
oled.show()
buzzer.freq(1500)
buzzer.duty_u16(32767)

sleep(0.1)

buzzer.duty_u16(0)

oled.text("cheeseOS",34,28)
oled.text("Ver 2.2",36,37)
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
sleep(1)
for i in range(5):
    oled.text("cheeseOS",34,28)
    oled.line(30,36,100,36,1)
    oled.text("initialising",15,56)
    oled.show()
    sleep(0.2)
    buzzer.freq(1000)
    buzzer.duty_u16(32767)
    sleep(0.1)
    buzzer.duty_u16(0)
    
    oled.fill(0)
    oled.text("cheeseOS",34,28)
    oled.text("Ver 2.2",36,37)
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
oled.text("Choose Program",8,56)
oled.show()
buzzer.freq(1200)
buzzer.duty_u16(10000)
sleep(0.3)
buzzer.duty_u16(0)
 
#choose program
function_desired = str(input("which program would you like?"))
 
#text function
if function_desired == "text":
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
        for i in range(100000):
            cheesex = (random.randint(0,127))
            cheesey = (random.randint(0,64))
            oled.text("cheese",cheesex,cheesey)
            oled.show()
            sleep(0.01)
     
    #text
    else:
        oled.fill(0)
        oled.text(line1,line1x,line1y)
        oled.text(line2,line2x,line2y)
        oled.text(line3,line3x,line3y)  
        oled.show()

#command list       
elif function_desired == "command list":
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
     date = input("Please Enter The Date (day number)")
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
     oled.text("Ver 2.2",54,54)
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
         oled.text("Ver 2.2",54,54)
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
    oled.text("Chip: RP2040.",0,0)
    oled.text("CPU clock:133MHz",0,8)
    oled.text("OS: cheeseOSV2.1",0,16)
    oled.text("RAM: 264KB",0,24)
    oled.text("Screen: ssd1306 OLED",0,32)
    oled.text("Cheese: Gromit",0,40)
    oled.show()    
      
#game      
elif function_desired == "game":
    import sys
    import uselect
    
    px = 0
    py = 0
    poll = uselect.poll()
    poll.register(sys.stdin)

    while True:

        if poll.poll(1):

            key = sys.stdin.read(1)

            if key == "w":
                py -= 1
                pass

            elif key == "s":
                py += 1
                pass

            elif key == "a":
                px -= 1
                pass

            elif key == "d":
                px += 1
                pass
        
        oled.fill(0)
        print(px + py)
        oled.fill_rect(px,py,3,8,1)
        oled.show()
      

     

      
               
  
  