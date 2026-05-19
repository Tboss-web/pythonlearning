# x=0
# while True: 
#     password= input ("What is my car's password ")
#     if password== "discpad":
#         print ("Congrats, welcome to the Randy experience")
#         break
#     else: 
#        print ("oh no, you crashed")

# for i in range(0,103, 5):
#     if i%2==0:
#         print ('buzz')               
#     else: 
#         print(i)
for i in range(1,101):
    if i%2==0 and i%5==0:
        print('fuzzbuzz')
    elif i%2==0:
        print('fuzz')
    elif i%5==0:
        print('buzz')
    
    else: 
        print (i)