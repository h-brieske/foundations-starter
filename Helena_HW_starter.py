basic_neccessities = ["rice, pasta, oats, bread, cooking oil, salt, sugar, potatoes, vegetables"]

def get_shopping_info():
    ' ' ' This function gets input from the user. For a shopping trip. the user should provide their overall budget and different items beyond neessities that they want to buy. The user should also mention the prices of the items. This function returns the inputs that have been stored as a list ' ' '
    #Add your docstring here
    shopping_items = input("Please type the things you want to buy and their prices with a dash and the different items seperated by commas: ").split()
    budget = input("Please type your total budget for shopping: ")
    return
def sum_of_expenditure():
    ' ' ' This function determines the sum, meaning the overall amount of money that was spent. A total of each individual trip ' ' '
    #Add your docstring here
    sum_items = basic_neccessities + shopping_items
    print(sum_items)
def budget_check():
    ' ' ' This function checks whether the trips are within the users budget. ' ' '
    #Add your Docstring here
    pass
def main():
    #calls get_shopping_info
    get_shopping_info()
    #calls sum_of_expenditure
    sum_of_expenditure()
    #calls budget_check
    budget_check()
    

if __name__ == "__main__":
    main()
    print("The End")
