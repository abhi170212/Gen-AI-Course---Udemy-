# it is mutable 
# it is also array and list 

ing = ['water','milk','black tea'] 
ing.append('sugar') 
print(f"Ingredentias are  {ing}")

ing.remove('water')
print(f"after removing water {ing}")

chai_ing = ['water','blue tea','Turkic Tea']
chai_ing.extend(ing)
print(f"full ingredentis are :{chai_ing}")

chai_ing.insert(2,'new commit');
print(f"after adding using insert {chai_ing}" )

last_element = chai_ing.pop();
print(f"last element is {last_element}")

chai_ing.reverse();
print(f"after reversing it is {chai_ing}")

chai_ing.sort();
print(f"after sorting the list {chai_ing}")

sugar_levels=[1,5,7,30]
print(f"The maximum sugar level is {max(sugar_levels)}")
print(f"The minimum sugar level is {min(sugar_levels)}")


marks = [50, 90, 30, 70]
marks.sort()
print(marks)  # [30, 50, 70, 90]

marks.sort(reverse=True)
print(marks)  # [90, 70, 50, 30]


squares = [x**2 for x in range(5)]
print(squares)  # [0, 1, 4, 9, 16]
