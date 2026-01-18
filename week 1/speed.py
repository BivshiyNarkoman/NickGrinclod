speed=[""]*5    # 5 empty strings
realspeed=[3,11,60,20,80]    # pretent that those are the actual speeds


def robotspeed(real,sp,a):
    if real[a] < 10:
        sp[a] = "Too slow"
    elif real[a] > 50:
        sp[a] = "Too fast"
    else:
        sp[a] ="Speed OK"


y= int(input("how many robots would you like to check today ?  min 1 max 5 "))
for i in range(y):
    x= int(input("enter number of  a robot you would like to check from 0 to 4  "))
    if (x >=0 and x <=4):
        robotspeed(realspeed,speed,x)
    else:
        print(x,"this robot does not exist, please enter a number from 0 to 4")

for j in range(5):
    if speed[j] !=  "":
        print( "Robot " ,j, speed[j])
