name1=input("Enter your name:")
name2=input("Enter his/her name:")
name1=name1.lower()
name2=name2.lower()
com_name=name1+name2
t=com_name.count("t")
r=com_name.count("r")
u=com_name.count("u")
e=com_name.count("e")
true=t+r+u+e
l=com_name.count("l")
o=com_name.count("o")
v=com_name.count("v")
e=com_name.count("e")
love=l+o+v+e
true_love=int(str(true)+str(love))
if true_love <10 or true_love >90:
    print(f"your love score is {true_love} and you go together like coke and mentos.")
elif true_love >=40 and true_love <=50:
     print(f"your love score is {true_love} and you are alright together.")
else:
    print(f"your love score is {true_love}")
