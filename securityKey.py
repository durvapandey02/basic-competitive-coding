#Set logic
def security_key(number):
    visible=set()
    repeatednumber=0
    for ch in str(number):
        if ch in visible:
            repeatednumber+=1
        else:
            visible.add(ch)
    return repeatednumber if repeatednumber>0 else -1

number=int(input("Enter the numbers"))
print(security_key(number))

#OR
def security_key(number):
    s=str(number)
    frequency={}
    for ch in str(number):
        frequency[ch]=frequency.get(ch,0)+1
    repeatednumber=0
    for i in frequency: 
        return repeatednumber if repeatednumber>0 else -1

number=int(input("Enter the numbers"))
print(security_key(number))
