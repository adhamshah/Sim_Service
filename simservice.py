print("1. Weekly bundle.\n"
      "2. Monthly Bundle.\n"
      "3. Daily Bundle.\n"
      "4. Exit.")

input1 = int(input("Choose your option: "))

if input1 == 1:
    print("1. 50Gb Internet, 200 onet Minutes, 100 Offnet Minutes Rs.500\n"
          "2. 100Gb Internet, 300 onet Minutes, 200 Offnet Minutes Rs.1000\n"
          "3. 200Gb Internet, 400 onet Minutes, 300 Offnet Minutes Rs.2000\n")

    input2 = int(input("Choose the Weekly bundle: "))

    if input2 == 1:
        print("You have successfully subscribed to the weekly 50GB bundle.")
    elif input2 == 2:
        print("You have successfully subscribed to the weekly 100GB bundle.")
    elif input2 ==3:
        print("You have successfully subscribed to the weekly 200GB bundle.")
    else:
        print("Invalid Bundle")
    
elif input1 == 2:
    print("1. 500Gb Internet, 2000 onet Minutes, 1000 Offnet Minutes Rs.5000\n"
          "2. 1000Gb Internet, 3000 onet Minutes, 2000 Offnet Minutes Rs.10000\n"
          "3. 2000Gb Internet, 4000 onet Minutes, 3000 Offnet Minutes Rs.20000\n")
    input3 = int(input("Choose The Monthly Bundle: "))
    if input3 ==1:
        print("You have successfully subscribed to the Monthly 500GB bundle.")
    elif input3 == 2:
        print("You have successfully subscribed to the Monthly 1000GB bundle.")
    elif input3 ==3:
        print("You have successfully subscribed to the Monthly 2000GB bundle.")

elif input1 == 3:
    print("1. 5Gb Internet, 20 onet Minutes, 1000 Offnet Minutes Rs.50\n"
          "2. 10Gb Internet, 30 onet Minutes, 2000 Offnet Minutes Rs.100\n"
          "3. 20Gb Internet, 40 onet Minutes, 3000 Offnet Minutes Rs.200\n")
    input4 = int(input("Choose The Monthly Bundle: "))
    if input4 ==1:
        print("You have successfully subscribed to the Daily 5GB bundle.")
    elif input4 == 2:
        print("You have successfully subscribed to the Daily 10GB bundle.")
    elif input4 ==3:
        print("You have successfully subscribed to the Daily 20GB bundle.")
    else:
        print("Invalid Bundle")

elif input1 == 4:
    print("You have Quit The program")

else:
    print("Invalid Option")

#Genuine Code No Chatgpt Allhamdullilah