import csv

while True:

    print("STUDENT MANAGEMENT SYSTEM")

    print("1. add students")
    print("2.View students")
    print("3. Search student")
    print("4. Count students")
    print("5. Exit")
    print("6. delete student")
    print("7. update student")
    print("8. sorts students by name")

    choice=input("enter your choice: ")

    print("your choice is:",choice)

    if choice=="1":


        name=input("enter studemt name:")
        age=input("enter student age:")
        course=input("enter student course:")

        with open("/users/tulsipundir/desktop/students.csv","a",newline="") as file:

            writer= csv.writer(file)

            writer.writerow([ name, age, course])
        print ("student Saved Successfully!")

        print("name:",name)
        print("age:",age)
        print("course:",course)

    elif choice=="2":
        
        with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file:
        
                reader= csv.reader(file)

                for row in reader:
                    print (row)

    elif choice=="3":

        search_name=input("enter student name:")

        found=False
        with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file:
            
                    reader= csv.reader(file)
        
                    for row in reader:
                        if row and row[0].lower()==search_name.lower():
                                
                                print("student found!")
                                print("name:",row[0])
                                print("age:",row[1])
                                print("course:",row[2])

                                found=True
        if found == False:
            print("student not found!")

    elif choice=="4":

        count=0
        with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file:
                
                        reader= csv.reader(file)
            
                        for row in reader:
                                count+=1
                        print("total students:",count)
    elif choice=="5":
     print("Thankyou for using student management system!")
     
     break

    
    elif choice =="6":
        delete_name=input("enter student name to delete: ")

        new_students=[]
        found=False
        with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file: 
                
                reader= csv.reader(file)
                        
                for row in reader:
                                
                    if row and row[0].strip().lower()==delete_name.strip().lower():
                         found=True
                    else:
                      new_students.append(row)

        if found:  
             with open("/users/tulsipundir/desktop/students.csv","w",newline="") as file:
                                                    
                 writer= csv.writer(file)
                                                    
                 writer.writerows(new_students)
                #  if found:
             print("student deleted successfully!")                                                 
        else:                                          
                  print("student not found!")
                                                                
    elif choice=="7":
        update_name=input("enter student name to update: ")
        
        students=[]
        found=False
        with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file:
                        
                reader= csv.reader(file)
                                
                for row in reader:
                     if not row:
                         continue
                                        
                     if row[0].strip().lower()==update_name.strip().lower():
                         found=True
                         new_age=input("enter new age")
                         new_course=input("enter new course")
                         row[1]=new_age
                         row[2]=new_course
                     students.append(row)
                
        with open("/users/tulsipundir/desktop/students.csv","w",newline="") as file:
                                                            
                writer= csv.writer(file)
                                                            
                writer.writerows(students)
        if found:
            print("student details updated successfully!")                                                 
        else:
                                                                        
           print("student not found!")

    elif choice=="8":                             

    
     students=[]

     with open("/users/tulsipundir/desktop/students.csv","r",newline="") as file:
                                
                                        reader= csv.reader(file)
                                        
                                        for row in reader:
                                                students.append(row)

                                        students.sort(key=lambda x:x[0].lower())
                                        with open("/users/tulsipundir/desktop/students.csv","w",newline="") as file:
                                                                                                    
                                                        writer= csv.writer(file)
                                                                                                    
                                                        writer.writerows(students)
                                        print("students sorted alphabetically:")

                                        for student in students:
                                                print(student)

    else:
     print("invalid choice! try again.")