name = 'felix'

print(name[1])

names = ['felix','james','annete']
for i in names:
    print(i)
    if i == 'james':
        names.remove(i)
print(names)