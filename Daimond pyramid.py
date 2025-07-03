#Daimond pyramid 
# print("Daimond pyramid")
# for i in range(5):    
#     x ='* ' * i
#     print(f'{x:^10}')
# for i in range(5):
#     x='* ' * (5-i) 
#     print(f'{x:^10}')  
    
    
    
# a = 25
# if a>0:
#     print("it is positive number")
#     if a > 9:
#         print("nag")
# elif a>5:
#     print("it is divided by 5")
# else:
#     print("it is negative number")

# a = 10
# print("this is",a)


# Index of array of the element . find element which greater or equal to all it elements to right
# I: 16,17,4,3,5,2
# O:17,5,2
# I:10,4,2,4,1
# O:10,4,4,1
# I:5,10,20,40
# O: 40
# I:16,17,4,3,5, 2,20,5,10
# O: 20,10


# def find_leaders(arr):
#     a =[]
#     b = arr[-1]
#     a.append(b)
#     for i in range(len(arr) -2,-1,-1):
#         if arr[i] >= b:
#             a.append(arr[i])
#             b = arr[i]
#     return a[::-1]
   

      # Reverse at the end to keep correct order

# print(find_leaders([16, 17, 4, 3, 5, 2]))        # [17, 5, 2]
# print(find_leaders([10, 4, 2, 4, 1]))            # [10, 4, 4, 1]
# print(find_leaders([5, 10, 20, 40]))             # [40]
# print(find_leaders([16, 17, 4, 3, 5, 2, 20, 5, 10]))  # [20, 10]


# i = 1
# while True:
#     if i % 3  == 0:
#         break    #guess output
#     print(i)
#     i += 1


# -------Find the second maximum element----------------
# Input: [10, 5, 20, 8] → Output: 10

# a = [10, 5, 20, 8]
# a.sort()
# b = a[-2]
# print(b)

# for i in range(5):
#       a = "* " * i
#       print(f'{a:^10}')
# for i in range(5):
#       a = "* " * (5-i)
#       print(f'{a:^10}') 
      
# for i in range(5):
#       print(i * "* ")
      
# for i in range(5,0,-1):
#       print("* "* i)