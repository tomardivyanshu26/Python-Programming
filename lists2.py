list1=['App','Bpp','Cpap','Dpp','Epp','Fpp','Gpp','Hpp','Ipp','Jpp']
list2=[x for x in list1 if 'pap' in x]
list3=list1
list3.insert(2,'Xpap')
print(list1)
print(list2)