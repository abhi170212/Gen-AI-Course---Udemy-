# they are immutables 
# () <--- we use in tuples 

masala_spices = ("cardimom","cloves","cinnamon")
(s1,s2,s3) = masala_spices
print(f"main masala Spices:{s1} , {s2} , {s3}")

gignger_ratio,cardimom_ration=2,1 
print(f"Ratio is G:{gignger_ratio},and C:{cardimom_ration}");

# memebership 
print(f"IS cinnamon in masala spices? {'cinnamon' in masala_spices}")

## other functions 
print(len(masala_spices)) # 3

tup=("ginger","cloves","ginger","cinnamon");
print(tup.count("ginger")) # 2 

print(masala_spices.index("cloves")) # 1 


extra_spices = ("pepper", "nutmeg")
all_spices = masala_spices + extra_spices
print(all_spices)
# Output: ('cardamom', 'cloves', 'cinnamon', 'pepper', 'nutmeg')


print(masala_spices * 2)
# Output: ('cardamom', 'cloves', 'cinnamon', 'cardamom', 'cloves', 'cinnamon')


print("cinnamon" in masala_spices)   # True
print("sugar" not in masala_spices)  # True


for spice in masala_spices:
    print(spice)


numbers = (3, 1, 7, 2)
print(min(numbers))  # 1
print(max(numbers))  # 7


ratios = (2, 3, 5)
print(sum(ratios))  # 10


temp_list = list(masala_spices)
temp_list.append("turmeric")
masala_spices = tuple(temp_list)
print(masala_spices)


masala_spices = ("cardamom", "cloves", "cinnamon", "turmeric")
(s1, s2, *rest) = masala_spices
print(s1, s2, rest)
# Output: cardamom cloves ['cinnamon', 'turmeric']
