def get_shopping_info():
    ' ' ' This function gets input from the user for a shopping trip. The user should provide their overall budget and different prices of items beyond neessities that they want to buy. This function returns the inputs that have been stored as a list ' ' '
    shopping_info = input("Please type the prices of the things you want: ")
    seperate = shopping_info.split()
    prices = (int(i) for i in seperate)
    budget = input("Please type your total budget for shopping: ")
    return budget, prices
def sum_of_expenditure():
    ' ' ' This function determines the sum, meaning the overall amount of money that was spent' ' '
    #This subfunction will help students practice nested loops
    sum_items = sum(prices)
    print(sum_items)
def budget_check():
    ' ' ' This function checks whether the trip is within the users budget. ' ' '
    if sum_items == budget or sum_items<budget:
        print("Your trip is within your budget")
    else:
        print("Your trip is not within your budget")
def main():
    #calls get_shopping_info
    budget, prices = get_shopping_info()
    #calls sum_of_expenditure
    sum_of_expenditure()
    #calls budget_check
    budget_check()
    

if __name__ == "__main__":
    main()
    print("The End")
