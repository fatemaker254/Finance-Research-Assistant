# with open("requirements.txt","r") as f:
#     object=f.read()
#     s=""
#     l=[]
#     for i in object:
#         s+=i
#     a=s.split("@")
#     print(a)
#     for i in a:
#         if "\n" not in i:
#             l.append(i)
#         else:
#             b=i.split("\n")
#             l.append(b[0])
#             l.append(b[1])
#     print(l)

l=["Hello","world","Hi","there","thiss","is","python","thiss"]
output=["thiss","is","python","Hello","world","Hi"]
res=[]
max=-1
for i in range(len(l)):
    if l[i].count("s")>max:
        max=l[i].count("s")
while max>=0:
    for i in range(len(l)):
        if l[i].count("s")==max:
            res.append(l[i])
    max=max-1
print(res)