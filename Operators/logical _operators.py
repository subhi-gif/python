b=12
x=5
print(b>3 and b<100)#true
print(b>3 or b<4)#true
print(not(x>3 and x<100))#false


username="ram"
password=1234566

if(not(username=="ram" and
password=='1234566')):
    print("login")
else:
    print("username or password not match")