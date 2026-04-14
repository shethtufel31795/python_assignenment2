
text ="Tufel"

count ={}
for ch in text:
    if ch in count: #check word in dictonary or not
        count[ch] += 1
    else:
        count[ch] =1

print(count)
