# salary= input(" enter your salary: ")
# tax=0.2
# real_salary= int(salary)-float(salary)*(tax)
# print(real_salary)
import math

# salary2 = input("enter your salary: ")
# tax = 0.02
# real_salary2= int(salary2)- float(salary2) * tax
# print(real_salary2)


x= complex (7,9)
print(x)

print("doesn't")
print("doesn\'t")

a=2+3.5j
print(a.real)
print(a.imag)




# Calculate Y using the equation









import math
side_a = 9
side_b = 10
side_c = 9
height= math.sqrt(10**2 - 4.5**2)
area= (height*side_b)/2
if side_a + side_b>9 and side_b-side_a<side_c:
    print(area)
else:
    print("triangle can not be made")


# def my_name_is (age, name):
    #  print(f"Hi, my name is, {name}? ")
    #print(f"My name is, {age}?")
    #print("My name is, chka - chka, Slim Shady")
    #print()

#my_name_is("excuse me",30)
#my_name_is("fuck you",40)
#my_name_is("eat a dick",60)


#def add(x,y):
 #   z=x+y
  #  return z

#def substract(x,y):
 #   z=x-y
  #  return z

#def multiply(x,y):
 #   z=x*y
  #  return z

#def divide(x,y):
 #   z=x/y
  #  return z

#print(add(98,87))
#print(substract(98,87))
#print(multiply(98,87))
#print(divide(98,87))

# def create_name(name,surname):
  #  name= name.capitalize()
   # surnname= surname.capitalize()
    #return name +"  " + surname
# full_name = create_name("misho", "samkharadze")
# print(full_name)


# def add(x, b, z):
  #  y = x + b + z
   # return y


#def subtract(x, b, z):
 #   y = x - b - z
  #  return y


#def multiply(x, b, z):
 #   y = x * b * z
  #  return y


#def divide(x, b, z):
 #   y = x / b / z
  #  return y


#print(add(1,2,3))
#print(subtract(1,2,3))
#print(multiply(1,2,3))
#print(divide(1,2,3))




list = [1,2,3,4,]
print(list[:2] +["humberger", "hot_dog"])
#ანუ[:x] მაძლევს იქამდე რიცხვს სადამდეც დავწერ,
# მაგალითად ამ სიაში მეორე ინდქსი არის 3 მაგრამ [:2] გამოაქ პირველი ორი.
list[0:2] = ["misho", "temo"]
print(list)
list[0:2] = []
print(list)


q=[9,0]
p=[9,q,0]
print(len(p),3)
q.append(89080980)
print(q)



#fruits[0:2] =[] #ეს ბრძანება სიიდან პირველ ორ ელემნტს ამოშლის
#fruits[2] = [] #ეს მერე ელემენტის მაგივრად ჩასვამს [].

#fruits[1:2] ნიშნავს მეორე ელემტს ოღონრ არა ინდექსური აღნისვნით















#print(fruits[1:-1] იძლევა დიაპაზონს პირველი ელემენტსა და ბოლო ელემენტს შორის(არ ვიცი რატო როცა პირველი ელემენტი 0-ით აღინიშნება)
#print(fuit[-2] გვიპრინტავს ბოლოდან მეორეს
#print(list(0:x)] გვაძლევს ნებისმიერ ელემენტს პირვლიდან x-ის ჩათვლით.




#როცა ვწერ for i in და მერე ნუ სიის სახელი, გააჩნია print-ბრძანებაში რას ჩავწერ.
#მაგალითად თუ ჩავწერე fruit ჩემ შემთვევაში, დაიბეჭდება თითო-თითოჯერ ერთმანეთის ქვემოთ#
# მაგრამ თუ print-ში ჩავწერე fruits გამოვა მთლიანი სია რამოდენიმეჯერ

#for fruit in fruits :   print(fruit)
#print(len(fruits))
#print(dir(fruits))
#print(help(fruits))