import random as rd
#this function will return a lottery ticket number with quantity of unique numbers from min to max
def get_numbers_ticket(min:int, max:int, quantity:int):
    lottery=set()                                #initialize an empty set
    if (min>0 and max<1001 and quantity>=min and quantity<=max):    #checking parameters matching
        while len(lottery) < quantity:                              #add random numbers in a range until we have len=quantity
            lottery.add(rd.randint(min,max))
        lottery_lst=list(lottery)                                   #convert to list
        lottery_lst.sort()                                          # sort in ascending order
        return lottery_lst
    else:
        return []                                                   #if parameters do not match conditions, return empty list
    
numbers=get_numbers_ticket(2,50,5)
print(numbers)