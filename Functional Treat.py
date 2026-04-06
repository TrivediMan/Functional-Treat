print("Jay shree Krishna")
print("HI..I am Man Trivedi")
def display_menu():
    print("\nWelcome to the Data Analyzer and Transformer Program")
    print("Main Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Exit Program")

def input_data():
    raw = input("Enter data for a 1D array (separated by spaces): ")
    return list(map(int, raw.strip().split()))

def data_summary(data):
    print("Data Summary:")
    print(f"- Total elements: {len(data)}")
    print(f"- Minimum value: {min(data)}")
    print(f"- Maximum value: {max(data)}")
    print(f"- Sum of all values: {sum(data)}")
    print(f"- Average value: {round(sum(data)/len(data), 2)}")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def filter_data(data):
    threshold = int(input("Enter a threshold value to filter out data above this value: "))
    filtered = list(filter(lambda x: x >= threshold, data))
    print("Filtered Data (values >= threshold):", ", ".join(map(str, filtered)))

def sort_data(data):
    choice = input("Choose sorting option:\n1. Ascending\n2. Descending\nEnter your choice: ")
    if choice == '1':
        sorted_data = sorted(data)
        print("Sorted Data in Ascending Order:", ", ".join(map(str, sorted_data)))
    elif choice == '2':
        sorted_data = sorted(data, reverse=True)
        print("Sorted Data in Descending Order:", ", ".join(map(str, sorted_data)))
    else:
        print("Invalid choice.")

def dataset_statistics(data):
    min_val = min(data)
    max_val = max(data)
    total = sum(data)
    avg = round(total / len(data), 2)
    print("Dataset Statistics:")
    print(f"- Minimum value: {min_val}")
    print(f"- Maximum value: {max_val}")
    print(f"- Sum of all values: {total}")
    print(f"- Average value: {avg}")
    return min_val, max_val, total, avg

def main():
    data = []
    while True:
        display_menu()
        choice = input("Please enter your choice: ")
        if choice == '1':
            data = input_data()
            print("Data has been stored successfully!")
        elif choice == '2':
            if data:
                data_summary(data)
            else:
                print("No data available. Please input data first.")
        elif choice == '3':
            num = int(input("Enter a number to calculate its factorial: "))
            print(f"Factorial of {num} is: {factorial(num)}")
        elif choice == '4':
            if data:
                filter_data(data)
            else:
                print("No data available. Please input data first.")
        elif choice == '5':
            if data:
                sort_data(data)
            else:
                print("No data available. Please input data first.")
        elif choice == '6':
            if data:
                dataset_statistics(data)
            else:
                print("No data available. Please input data first.")
        elif choice == '7':
            print("Thank you for using the Data Analyzer and Transformer Program. Goodbye! come again👍7")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()