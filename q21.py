st = input("enter your string of min 10 words max 19 words ")
print(st,f" and lenght of string : {len(st)}")
ts = st[::-1]

if ts == st:
    print("string is palindrome")
else:
    print("string is not palindrome")

if len(st)%2 ==0:
    print("given string is even so there are two middle element")
    print(st[(len(st)//2)-1],st[len(st)//2])
else:
    print("given string is odd")
    print(st[(len(st))//2])

print(f"second last element of string is{st[len(st)-2]}")
