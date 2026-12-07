def get_shopping_info():
    ' ' ' This function gets input from the user for a shopping trip. The user should provide their overall budget and different prices of items beyond neessities that they want to buy. This function returns the inputs that have been stored as a list ' ' '
    shopping_info = (input("Please type the prices of the things you want: "))
    seperate = shopping_info.split()
    prices = (float(i) for i in seperate)
    budget = float(input("Please type your total budget for shopping: "))
    if input == ValueError :
              print("Error: {item} Please input a float")
    return budget, prices
    #This function determines the sum, meaning the overall amount of money that was spent
    #This subfunction will help students practice nested loops
    total = sum(prices)
    return total
    #figure out how to calculate the sum
    output = get_total(prices)
    print(f("Total: {result:.2f}"))
    return total
    print(f"The sum of what th trip costs is: {sum_items}")
def budget_check(total):
    ' ' ' This function checks whether the trip is within the users budget. ' ' '
    if sum_items == budget or sum_items<budget:
        print("Your trip is within your budget")
    else:
        print("Your trip is not within your budget")
def main():
    #calls get_shopping_info
    budget, prices = get_shopping_info()
    #calls budget_check
    budget_check(total)
    

if __name__ == "__main__":
    main()
    print("The End")
