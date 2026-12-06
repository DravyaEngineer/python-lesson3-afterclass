name=input("please enter your real name ")
gadget=input("please enter your favourite gadget ")
number=6
speed_rating=4.2
mission_count=3
height=5.4
active_status=True

print("name:",name,"->type: ",type(name))
print("gadget:",gadget,"->type:",type(gadget))
print("number:",number,"->type:",type(number))
print("speed_rating:",speed_rating,"->type",type(speed_rating))
print("mission_count:",mission_count,"->type:",type(mission_count))
print("height:",height,"->type:",type(height))
print("active_status:",active_status,"->type:",type(active_status))

number=str(number)
print("number:",number,"->type:",type(number))

mission_count=str(mission_count)
print("mission_count:",mission_count,"->type:",type(mission_count))

speed_rating=str(speed_rating)
print("speed_rating:",speed_rating,"->type:",type(speed_rating))

firstname=name[0:3]
print(firstname)
lastname=name[-1]
print(lastname)
codename=firstname + lastname
print(codename)

reverse=gadget[::-1]
print(reverse)

line1="agent:" + codename.upper()
line2="id:" + number + " mission_count: " + mission_count
line3="speed:" + speed_rating 
line4="active:" + str(active_status)
line5="reverse:" + reverse

print(line1)
print(line2)
print(line3)
print(line4)
print(line5)