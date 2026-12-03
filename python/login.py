username=input("enter username:")
password=input("enter password:")
if username=="admin":
  if password=="12345":
      print("login success")
    else:
          print("invalid password")
       else:
         print("invalid username")
