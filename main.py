# Declaring variables
from pyscript import display, document

firstname = 'Aiva' #string
age = '15' #integer
height1 = '152.4' #float
list_country = ['Singapore', 'China', 'Japan'] #list
student_type = False #boolean
dict_smpl = {'color': 'Maroon', 'car_brand': 'Porche', 'shoe_size': '8', 'best_friend': 'Miela, Miishka, Alexa'} #dictionary
set_fruits = {'Strawberry','Watermelon','Honeydew','Apple','Banana'} #set
tuple_days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday') #tuple


display(f'Welcome! I am {firstname}.', target='result')

document.getElementById('result2').innerHTML = f'I am {age} years old. <br> My heights is {height1} cm. <br> I study at OBMC and my student type is {student_type}. <br> 3 countries I would like to visit is {list_country}. <br> For more info about me, {dict_smpl}. <br> A set of fruits that I like is {set_fruits}. <br> The 7 days of the week is {tuple_days}!'

