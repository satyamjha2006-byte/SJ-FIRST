def subs(text):
    if 'z' in text:
        for i in range (0,len(text)):
            if text[i]=="z":
                s1=text[:i].swapcase() +text[i:]
        return s1
    else:
        s1=text[:]
        return s1
substring=input()
print(subs(substring))