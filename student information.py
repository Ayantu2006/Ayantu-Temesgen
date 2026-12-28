stu_info=[]
def print_menu():
    print('='*30)
    print('student management system V10.0')
    print('1.Add student information')
    print('2. Delete student information')
    print('3. Edit student information')
    print('4. Query all student information')
    print('0. Exit the system')
    print('=' *30)
def add_student_info():
    new_name = input('please enter the new student name:')
    new_sex = input('please enter the new student gender:')
    new_phone = input('please enter the new student phone number:')
    new_info=dict()
    new_info['name']=new_name
    new_info['sex']=new_sex
    new_info['phone']=new_phone
    stu_info.append(new_info)
    print("added successfully!")
def del_stu_info(student):
    del_num=int(input('please enter the ID number to delete:')) -1
    del student[del_num]
    print('deleted successfully!')
def modify_stu_info():
    if len(stu_info)!=0:
        stu_id=int(input('please enter the student ID to modify:'))
        new_name=int(input('please enter the student name to modify:'))
        new_sex=int(input('please enter the student gender:M/f'))
        new_phone=int(input('please enter the student phone number:'))
        stu_info[stu_id -1]['name']=new_name
        stu_info[stu_id -1]['sex']=new_sex
        stu_info[stu_id -1]['phone']=new_phone
    else:
        print('The student information table is empty')
def show_stu_info():
    print('student information is as follows:')
    print('=' * 30)   
    print('No. Name  Gender  phone number')    
    i = 1
    for tempInfo in stu_info:
        print('%d  %s  %s   %s' %(i, tempInfo['name'], tempInfo['sex'],tempInfo['phone']))
        i+=1
def main():
    while True:
        print_menu()
        key=input('please enter the number corresponding to the function:')
        if key =='1':
            add_student_info() 
        elif key =='2':
            del_stu_info(stu_info)  
        elif key =='3':
            modify_stu_info(stu_info)
            
        elif key =='4':
            show_stu_info()
        elif key =='0':
            quit_confirm=input('Are you sure you want to quit?(Yes or No):').lower()
            if quit_confirm == 'Yes':
                print('Thank you for using this program!')
                break 
            elif quit_confirm =='No':
                continue
            else:
                print('Invalid input!')
main()