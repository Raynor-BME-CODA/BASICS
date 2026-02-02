#SECTION ONE

device_name = "ESP32"
print (device_name)
samples = 10
print (samples)
voltage = 3.3
print (voltage)

readings = [ 12, 15, 9, 20 ]
for i in readings:
    print(i)

#SECTION TWO

#1)
def battery_status (percent):
    if (percent < 20):
        print ("Low Battery")
    elif (percent <= 80):
        print(" OK")
    elif (percent > 80 and percent < 101):
            print ("Full")          
    elif (percent >= 101 or percent < 0):
        print ("Invalid Percent")    
    #else:
        # print ("Try again")    

battery_status (10)
battery_status (50) 
battery_status (90) 
battery_status (120)       

#2)
def flag_temps (temps):
    for temp in temps:
        if (temp > 37.5):
            print (f"{temp},HIGH")
        else:
            print (f"{temp}, OK")
     
temps = [36.5, 37.2, 38.1, 35.8, 39.0]     
flag_temps(temps)   

#3)
def print_max(readings):
    max_value = readings[0]

    for value in readings:
        if value > max_value:
            max_value = value
            print ( f"Max reading = {max_value}")

readings = [2.9,3.1,3.0,2.8]
print_max(readings)

#4)
def print_average(reading):
    total = 0
    for read in reading:
        total = total + read
    average = total / len(reading)
    print(f"Average = {average}")

reading = [12,15,9,20,14] 
print_average(reading)



