
s1='''

3202407 3202409 3202414 3202416 3202427 3202429
3202442 3202443

'''

s2=s1.split()

numeric_list = []
for i in s2:
    numeric_list.append(int(i))

print("The comma separated data :")
print(numeric_list)
print("No. of Candidates :",len(numeric_list))


