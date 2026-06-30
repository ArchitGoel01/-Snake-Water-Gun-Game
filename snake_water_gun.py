import random
you_enter=input("Enter  any thing from (s,w,g):")
dict1={'s':1,'w':0,'g':-1}
dict2={1:'snake',0:'water',-1:'gun'}
computer = random.choice([-1, 0, 1])
you=dict1[you_enter]
print("Computer choose:",dict2[computer])
print("You choose:",dict2[you])
if(you == computer):
    print("no result it's a draw")
else:
    if(you==0 and computer==1):   
        print("You lose!")
    elif(you==0 and computer==-1):
        print("You win!")     
    elif(you==1 and computer==0):
        print("You win!")
    elif(you==1 and computer==-1):
        print("You lose!")     
    elif(you==-1 and computer==1):
        print("You win!")     
    elif(you==-1 and computer==0):
        print("You lose!")     