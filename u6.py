
#1 
names = ["Mio", "Vilgot", "Zace", "Mohamed", "Erik" , "Mögel"]
print("Namn i listan:")
for namn in names: 
    print(namn)


#2 

names[0] = "Anne Onym"
print("\nEfter ändring av första namnet:")
for namn in names:
    print(namn)

#3


names.append ("Oliver Stadler")
print("\nEfter att ha lagt till ett nytt namn:")
for name in names:
    print(name)


#4

print(f"\nAntal namn i listan: {len(names)}")

#5

borttaget_namn = names.pop()