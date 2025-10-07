def main():
    num_of_values = 10_000_000
    #Set prev_value to first value in list
    prev_value = int(input())
    i = 0
    while i < num_of_values:
        curr_value = int(input())
        if prev_value <= curr_value:
            value_is_bigger = True
        else:
            value_is_bigger = False
            #Break out of while loop if curr_value not equal or bigger than prev_value
            break
        prev_value = curr_value
        i = i + 1
    if value_is_bigger:
        print("The numbers are in ascending order.")
    else:
        print("The numbers are not in ascending order.")

if __name__ == "__main__":
    main()