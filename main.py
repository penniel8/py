#commenting is important for code readability and maintenance
# There are two types of comments in python : single-line comment and
# multi-line comment.
#single-line comment start with the harsh character(#) and
#extend to the end of the line.
#multi-line comment can be created using trip (''' or""").

#Variables in python
''' variables are used to store data in python.
They are created when you assign a value to a name.
Variables can be of different types,
such as integers,floats,strings,and booleans.
Variable are case-sensitive,
so myVar and myvar are considered variables.

There are rules for naming variables in Python. These includes :
1.1. Variable names must start with a letter 
or the underscore character.
2. Variable names cannot start with a number.
3. Variable names can only contain alpha-numeric characters 
and underscores (A-z, 0-9, and _ ).
4. Variable names are case-sensitive 
(age, Age and AGE are three different variables).
5. Variable names cannot be any of the Python keywords.'''

#Variable Assignment
#x =5
#print(x) #to see the outut of variable x, we use the print() funtion.
#check the type of variable. we use the type()function
#print(type(x))

#print(type(x))

#_firstname_ ="Awurabena" # string variable
#print(_firstname_)
#print(type(_firstname_))

#abc_123=12.5 #float variable
#print(abc_123)
#print(type(abc_123))

#2+3J ="Complex" #complex variable
#print(2+3j)

#ABC_123 =3+2j # boleen variable
#print(ABC_123)
#print(type(ABC_123))



#Lists in Python: Lists are used to store multiple items in a single variable.
# Lists are one of 4 built-in data types in Python used to store collections of data,
# the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.

# Lists are created using square brackets: [].
# List items are ordered, changeable, and allow duplicate values.
# List items are indexed, the first item has index [0],
# the second item has index [1] etc.

# When we say that lists are ordered, it means that the items have a defined order,
# and that order will not change.
# If you add new items to a list, the new items will be placed at the end of the list.
# The list is changeable, meaning that we can change, add,
# and remove items in a list after it has been created."""

# Since lists are indexed, lists can have items with the same value.
# To determine how many items a list has, use the len() function.
# To add an item to the end of the list, use the append() method.
# To add an item at the specified index, use the insert() method.
# To remove an item from the list, use the remove() method.
# To remove an item at the specified index, use the pop() method.
# To remove all items from the list, use the clear() method.

#health_fruits =["Guava","Mango","Pineapple","Grapes","Tomatoes","Avocado Pear"]
#print the list
#print(health_fruits)
#print(type(health_fruits))
#print(len(health_fruits)) 

#list in another list
#health_veggies =["Cabbage","Spinach","Kale","Carrot","Broccoli"]
#healthy_food =[health_fruits,health_veggies]
#rint(healthy_food)
##print(type(healthy_food))
#print(len(healthy_food))
#print(healthy_food[0][1]) #accessing first list

#accessing list items using indexing
#list items are indexed and you can access them by referring to the index number.
#remember that the first item has index 0.
#print(health_fruits[0]) #first item
#print(health_fruits[2]) #third item
#print(health_fruits[-1]) #last item
#print(health_fruits[-3]) #third last item
#print(health_veggies  [-1]) #second item in the veggies list


#slicing of list
#you can return a range of items by specifying where to start and end the slice.
#cars =["Toyota","Honda","Mazda","Nissan","BMW","Mercedes","Audi"]
#print(cars)
#print(cars[0:4]) #from index 1 to index 3
#print(cars[-4:-1]) #from index 2 to index 4
#print(cars[2:]) #from index 2 to the end of the list
#print(cars[:3]) #from the start to index 2

#Modify list items
#You can change the value of a specific item by referring to its index number.
#cars[5] = "Hyundai"
#print(cars)

#how to add items to a list
#cars.append("Gwargon") #using append() method

#how to insert items to a list
#cars.insert(1,"Kia") #using insert() method
#print(cars)

#how to remove items from a list
#cars.remove("Nissan") #using remove() method
#print(cars)

#how to pop items from a list
#cars.pop(2) #using pop() method
#print(cars)

#how to remove an entire list
#del cars



#how to clear a list
#cars.clear() 
#print(cars)

#Tuples in Python: Tuples are used to store multiple items in a single variable.
#Tupes are one of 4 built-in data types in Python used to store collections of data,
#the other 3 are List, Set, and Dictionary, all with different qualities and usage
#Tuples are created using parentheses: ().
#Tuple items are ordered, unchangeable, and allow duplicate values.
#Tuple items are indexed, the first item has index [0],
#the second item has index [1] etc.
#When we say that tuples are ordered, it means that the items have a defined order,
#and that order will not change.
#If you add new items to a tuple, the new items will be placed at the end of the tuple.
#The tuple is unchangeable, meaning that we cannot change, add,
#or remove items in a tuple after it has been created.

#sneakers =("Nike","Adidas","Puma","Reebok","Vans","Converse")
#print the tuple
#print(sneakers)
#print(type(sneakers))
#print(len(sneakers))

#accessing tuple items using indexing
#print(sneakers[0]) #first item
#print(sneakers[-5]) #third item

#still on tuples, but will add the input function to take user input
#shoes=input(str("Enter your  shoe brand:") )
#print("My  shoe brand is " + shoes)

#slicing of tuple
#print(sneakers[0:3])
#print(sneakers[-4:-1]) 

#modify tuple items
#tuples are unchangeable, so you cannot change items in a tuple
#add, or remove items after the tuple has been created.
#However, you can convert the tuple into a list,

#after converting the tuple into a list,
#sneakers = list(sneakers)
#print(sneakers)
#sneakers[5]="New Balance" 
#print(sneakers)

#sneakers= tuple(sneakers) 
#print(sneakers)
#print(type(sneakers))



Playlists=["fefe ne fe","dem confuse","all night","Amen","sugarcane"]
top_artists = ("King Promise","Sarkodie","Wizkid","Burna Boy")
my_music = [Playlists,top_artists]
print(len(my_music))
print(Playlists[2])
Playlists[0]="Perfect"
Playlists.append("Blinding Lights")
print(Playlists)