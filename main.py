#Aansluiting is als volgt [LED Matrix naar Pico]:

 # VCC  pin naar VBUS (5V)
 # GND  pin naar GND
 # DIN  pin naar GPIO3
 # CS   pin naar GPIO5
 # CLK  pin naar GPIO2

from machine import Pin, SPI, ADC # pyright: ignore[reportMissingImports]
import utime # pyright: ignore[reportMissingImports]
import max7219 # pyright: ignore[reportMissingImports]
import random


spi = SPI(0, baudrate=10000000, polarity=1, phase=0, sck=Pin(2), mosi=Pin(3))
ss = Pin(5, Pin.OUT)

# Instantieer matrix8x8 object. Met de laatste parameter geef je aan hoeveel matrices je hebt aangesloten.
display = max7219.Matrix8x8(spi, ss, 1)
display.brightness(10)  # Tussen 0 en 15
display.set_rotation(270)  # Zet de rotatie op 270 graden, dan is pixel (0,0) links bovenin.

# Clear the display.
display.fill(0)
display.show()

# Sleep for one second
utime.sleep_ms(1000)

keypad = ADC(Pin(26))
led1 = Pin(20, Pin.OUT)
led2 = Pin(19, Pin.OUT)
led3 = Pin(18, Pin.OUT)
led4 = Pin(17, Pin.OUT)
led5 = Pin(16, Pin.OUT)

def readkeypad():
    val = keypad.read_u16()
    if val < 1000:
        return "left"
    elif val < 10000:
        return "up"
    elif val < 25000:
        return "down"
    elif val < 35000:
        return "right"
    elif val < 50000:
        return "action"
    else:
        return "nothing"

 

def main():
    x = 3
    y = 3
    points = 0
    fy = random.randrange(8)
    fx = random.randrange(8)
    while True:
        print(points)
        display.fill(0)
        display.pixel(x, y, 1)
        display.pixel(fx, fy, 1)
        display.show()
        button = readkeypad()
        if fx == x and fy == y:
            points += 1
            while fx == x and fy == y:
                fx = random.randrange(8)
                fy = random.randrange(8)
        if button == "right" and x > 0:
            x -= 1
        elif button == "left" and x < 7:
            x += 1
        elif button == "up" and y < 7:
            y += 1
        elif button == "down" and y > 0:
            y -= 1

        if points == 1:
            led1.value(0)
        elif points == 2:
            led2.value(0)
        elif points == 3:
            led3.value(0)
        elif points == 4:
            led4.value(0)
        elif points == 5:
            led5.value(0)
            display.fill(0)
            display.fill(1)
            display.show()
            break

        utime.sleep_ms(100)


if __name__ == "__main__":
    main()

