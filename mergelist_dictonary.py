# Write a Python program to merge two lists into one dictionary using a loop.

lst1=["name","age","course"]
lst2=["tufel",29,"python"]

dict1={}

for i in range(len(lst1)):
    dict1[lst1[i]]=lst2[i]

    print(dict1)