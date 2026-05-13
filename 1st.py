#creating the 2 arrays where i store the average and their names
my_average = []
names = []
#predefined the output if something goes wrong in your input
wrong = "You entered a wrong Input!"
#ask user on how many student we ranking 
count = int(input("How many Students we ranking today: "))

for repet in range(count):
#ask user to input the names based on the count
    while True:
        its_name = input("Enter Names: ")
#check if the input is a number and ask again until its false
        if its_name.isdigit():
            print(wrong)
        else:
            break
#check if the input is a charachter and ask again until its false
    while True:
        try:
            count_of_grades = int(input("Enter how many grades to Enter: "))
            total_holder = 0
            break
        except:
            print(wrong)

    for every_grade in range(count_of_grades):

        while True:
            try:
                grade = int(input("Enter Grade: "))
                total_holder += grade
                break
            except:
                print(wrong)

    average = total_holder / count_of_grades

    names.append(its_name)
    my_average.append(average)
#BUBBLE SORT
length =len(my_average)
for number in range(length):
    for index in range(length - number -1 ):
        if my_average[index] < my_average[index +1]:

            
            #swaping avr
            my_average[index],my_average[index +1] = my_average[index +1],my_average[index]
            #swaping names
            names[index],names[index +1] = names[index +1],names[index]

#Displaying the rankings
print("\n********** RANKING **********")
for index in range(len(names)):
    student_rank = index +1
    if student_rank == 1:
        suff = "st"
    elif student_rank == 2:
        suff = "nd"
    elif student_rank == 3:
        suff = "rd"
    else:
        suff = "th"
    print(f"{student_rank}{suff}. {names[index]}   -   {my_average[index]}")


