
def func_1(lst_value): 
    ''' 
    write your docstring to explain the function
    we are calculating and returning the average 
    of the numbers in the list 
    ''' 

    sum = 0 
    num_of_value = len(lst_value) 
    for value in lst_value: 
    sum = sum + value 
    return sum/num_of_value 