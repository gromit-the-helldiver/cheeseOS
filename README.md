# cheeseOS
cheeseOS is an operating environment for the Raspberry Pi Pico 1/2, using an SSD1306 OLED display.

cheeseOS uses MicroPython for coding, specifically Thonny as my IDE. Some programs require keyboard input from a laptop/PC, therefore needing Thonny for the shell. I have not tested other IDEs but I can assume they work, please comment as to your experience with it. 

cheeseOS requires the SSD1306 library by Guitarman9119 to function, for more info, and link to GitHub page for download, see the Credits Section.

A Brief History: cheeseOS started as a little project so I could test out my new OLED display. it was named "oledthings.py". the text program of cheeseOS was it (Version 1.1), that's what started it. after i had added all of the commands i wanted to, I decided to make a new program, I believe it was "Command List", although it could have been "Calculator" (Version 1.3 and 1.4)
either way, I decided to put it in the same file and make a little program select prompt, this then grew until I made the Home System (Version 1.6 and 1.7), my most advanced project at the time. This made it look an awful lot like an old, msDOS style operating system, so I made an intro sequence that still remains today, and called it "cheeseOS" (Version 1.8, finally, named what it is now). notable changes after that included: Buzzer and On-Board LED support, Lucky Cheese, 2 Push Switches (that I had wanted for ages beforehand but could never get it working until then) Graphical Program Select, Gallery with Bitmap Images, a second page to the Program select to replace "other" which worked in a similar way to the original program select prompt. although I never archived the majority of cheeseOS versions, I, for whatever reason, had Version 2.2 saved to my computer, so that is the earliest version available.

Hardware Required (so far): Piezo Element Buzzer, Raspberry Pi Pico, SSD1306 OLED Display (personally i use the one from Switch Electronics but any should work) and 2x Push Switches.

Wiring:
the OLED connects like this:
VCC - VBUS
GND - GND (Pin 23)
SCL - GP1
SDA - GP0
the Buzzer connects like this:
Top - GP15
Bottom - GND (Pin 28)
note: if it doesn't work, try flipping the buzzer around, sometimes you have the Positive connected to the Negative or vice versa
the Push switches connect like this:
Button 1 Top - GND (Pin 13)
Button 1 Bottom - GP3
Button 2 Top - GND (Pin 3)
Button 2 Bottom - GP2

Credits:
SSD1306 Library by Guitarman9119 aka. NerdCave on YouTube. Although there aren't any licenses on his Raspberry-Pi-Pico- Repository, I won't assume I can redistribute his library, so here is a link to the GitHub page for download.
https://github.com/Guitarman9119/Raspberry-Pi-Pico-/blob/main/SSD1306%20OLED%20Display/ssd1306.py
