""" https://www.youtube.com/watch?v=FT-IWVYJYug"""


def calculate_average(input):
    result = 0
    for element in input:
        result = result + element

    result = result / len(input)
    return result


print("Silvia")


def main():
    print("Average calculation")
    numbers_list = [1, 2, 3]
    average = calculate_average(numbers_list)
    print(f"Average is {average}")


if __name__ == "__main__":
    main()
