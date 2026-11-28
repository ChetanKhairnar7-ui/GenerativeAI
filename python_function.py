
#def shopping(price,quantity):
#	print(f"price : {price}")
#	print(f"quantity : {quantity}")
#	return price * quantity
#	
#res = shopping(1000,5)
#print(res)

#def create_order(price,quantity):
#    total = shopping(price,quantity)
#    order = {
#    "price": price,
#    "quantity": quantity,
#    "total": total
#    }
#    return order

#result = create_order(200,5)
#print(result)

#import logging

#logger = logging.getLogger(__name__)
#def cal_total(price,quantity):
#    total = price * quantity
#    logger.info("Order totalcalculated")
#    return total
#out = cal_total(50,10)
#print(out)



#def calculate_sal(basic_pay,bonus):
 #   return basic_pay + bonus
    
#def display_info(name,total_sal):
#    print(f"the  name of the employye is  :{name} ")
#    print(f"the salary  f emp {total_sal}")
 #   set3 = set2.difference(set1)set3 = set2.difference(set1)
#basic_pay = float(input("Enter basic pay :"))
#bonus = float(input("Enter the bonus : "))
#name = input("Enter employee name : ")

#total_sal = calculate_sal(basic_pay,bonus)
#print(f"the total salary is  : {total_sal}")
#display_info(name, total_sal)


## 1

#list1 = [10,20,30,40,50]
#lst = sum(list1)
#print(lst)

## 2
#dict1 = {"name":"chetan", "age": 27}
#dict1["age"] = 28
#print(dict1)

## 3
#n#ame = "Chetankhairnar"
#name1= sorted(name,reverse=True)
#print(name1)

## 4
#set1 = {10,20,30,"chetan","chetan",20,40}
#print(set1)

## 5 

#tup = ( 10,20,"Chetan","Uttam")
#a,b,c,d = tup
#print(a,b,c,d)

#string = "Greate Days Going These Days"
#words = string.split(" ")
#rev = " ".join(word[::-1] for word in words  ) 
#print(rev)

## 1
for i in range (10,0,-1):
    print(i)
print()
## 2
#num = 7
#for i in range(1,11):
#    print(num," X ",i," = ", num*i)
    
## 3
#num = -1
#total = 0
#while num != 0:
 #   num = int(input("Enter Your Number: "))
 #   total = total + num
 #   print(total)
    
## 4

#for i in range(1,6):
 #   for j in range(i):
 #       print("*",end="")
 #   print


#1

#def facto(num):
 #   fact = 1
#    for i in range(1,num+1):
#        fact = fact*i
#    return fact
    
#number = int(input("Enter Your Nunber : "))
#res = facto(number)
#print(res)

## 2
#def revString(name):
#    rev = name[::-1]
#    return rev
#string = input("Enter Your Name : ")
#reverse = revString(string)
#print(reverse)

## 3
#def prime_num(num):
    
    #if num <= 1:
    #    return False
        
   # for i in range(2,num):
  #      if num % i == 0:
 #           return False
#    return True
    
#number = int(input("Enter Your Number : "))
#result = prime_num(number)
#
#if prime_num(number):
#    print(number,"The Number is a Prime")
#else:
#    print(number, "the Number is  not prime_num")
    
    
## 5 function that takes a list and returns sum of even numbers only.
def sum_even(li):
    total = 0
    for i in li:
        if i % 2 == 0:
            total = total + i
    return total
        
user_input = input("Enter Your Numbers :")
li = list(map(int,user_input.split()))
temp = sum_even(li)
print(temp)       

        
        