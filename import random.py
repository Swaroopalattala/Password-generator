import random
lower="abcdefghijklmnopqrstuvwxyz"
upper="ABCDEFGHJKLMNOPQRSTUVWXYZ"
digits="0123456789"
symbols="@!#$%^*_+-=?<>|?[]{}()"

all_chars=lower+upper+digits+symbols
length=int(input("enter length of password:"))
password="".join(random.sample(all_chars,length))
print("Generated Password :",password)