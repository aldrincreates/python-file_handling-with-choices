

    
import json

try:
    
        file = open("student.txt", "r")
    
        student = json.load(file)
    
    
    
        file.close()
        
    
    
except:
    
        student = []   

def program_system(student):

 def choose1():
     
    user_input = input("Enter your name: ")
    user_input2 = int(input("Enter your age: "))
    user_input3 = input("Enter your strand: ")

    
    new_student = {
    
        "name": user_input,
        "age": user_input2,
        "strand": user_input3
    
    
    
    }

    student.append(new_student)

    file = open("student.txt", "w")
    json.dump(student, file, indent=4)
    file.close()

    print("successfully added!")

 def choose2():
    
          for i in student:
           print(i)
 
 def choose3():
   
   while True:
         
     user_input = input("Are you sure you want to exit? Yes or No: ").capitalize()
     
     if user_input == "Yes":
         
         print("As you wish")
         return True
         
     elif user_input == "No":
         
         print("Let's continue")
         return False
         
     else:
         
         print("Please choose the answer carefully")
        


 def choices():

  
  print("1. Add student")
  print("2. List of student")
  print("3. Exit")
  
  return input("Enter your answer: ").title()
        
  
  
    
 def user_choices():    
    
   while True:
       
     choose = choices() 
       
   
    
     if choose == "Add student" or choose == "1":
        
        choose1()
      



      

     elif choose == "List of student" or choose == "2":
      
      choose2()
      
      
     elif choose == "Exit" or choose == "3":
         
        if choose3():
            break

   return "Program ended" 
   
     
   
 user_choices()  
   
program_system(student)    




    