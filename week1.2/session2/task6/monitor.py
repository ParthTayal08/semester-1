# Week 1.2, Session 2: Task 6

temperature = int(input("Temperature): "))
pressure = int(input("Pressure: "))
status = int(input("Status (1 = operatin and 0 = stopped): "))

temp_high = False
pressure_high = False

if temperature > 80:
    print("Temp too high shut down")
    temp_high = True
elif temperature >= 50:
    print("temp is safe")
else:
    print("temp is too low")

if pressure > 100:
    print("high pressure so maintenance required")
    pressure_high = True
elif pressure >= 70:
    print("Pressure is stable")
else:
    print("pressure is low")

if status == 1:
    if temp_high or pressure_high:
        print("shut down the machine it is unsafe.")
    else:
        print("machine is running normally")
else:
    print("machine is stopped")
    