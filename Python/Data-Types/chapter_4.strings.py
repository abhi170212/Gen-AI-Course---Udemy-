chai_type ="Ginger Type"
customer_name ="Abhishek"

print(f"Order for {customer_name} : {chai_type} please!")

chai_description="Aromatic and Bold"
# string_name[0:8:2] => string me se har ek dusre character ko print kro untill 8 
# also [0:8] => [:8] same same 
print(f"first word is {chai_description[:8:2]}") # first word is Aoai
## [12:] => means go till the end from here
print(f"first word is {chai_description[12:]}") # first word is  Bold
print(f"Reverse of whole string is {chai_description[::-1]}")  # Reverse of whole string is dloB dna citamorA

label_text = 'Chai ü'
print(f"{label_text}")
 
## some important function in strings in python 
print(len(customer_name)) ## 8 
print(customer_name.lower()) ## abhishek
print(customer_name.upper()) #ABHISHEK 
print(customer_name.split()) # ['Abhishek] 
print(customer_name.swapcase()) #aBHISHEK
print(customer_name.lower().count('h')) #2