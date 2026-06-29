s = input('enter your string')
c =0
for i in s:
    if i in ('a','e','i','o','u'):
        c+=1

print('''total vowel's are ''',c)