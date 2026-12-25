#Q20.Given a list of numbers, use filter()to select numbers greater than 10, then use map() to double them


def fun10():

    num1=[7,8,9,10,11,12,13,14]

    greater=lambda n : n>10
    greater_list=list(filter(greater,num1))
    print(f"Greater than 10 ={greater_list}")

    double= lambda n : n*2
    double_list=list(map(double,greater_list))
    print(f"Double List = {double_list}")
fun10()
print("-"*50)