mylist=['Apple',1,2,'#',True]
for item in mylist:
    print(item)
thislist=['Apple','Banana',3,4,5,6,7,8]
print(thislist)
print(thislist[2:6])
thislist[1]='orange'
print(thislist)
thislist[2:6]=[1,2,3]
print(thislist)
mylist.insert(2,'Anjum chopra')
thislist.extend(mylist)
print(thislist)
dic1={'Nirgun':'Apple',2:'Kriya'}
thislist.extend(dic1)
thislist.remove('Apple')
thislist.pop(1)
del thislist[1]
print(thislist)
for i in range(len(thislist)):
    print(thislist[i])

