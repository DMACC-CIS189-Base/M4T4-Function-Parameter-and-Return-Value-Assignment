# TODO 1: Enter a doc string and delete this comment so it is at the top of the file


# TODO 2: define a function called 'get_area' that takes 1 parameter named 'radius'
# remember the format is 'def' then a space, then the function name, then open parenthesis,
# parameter name(s) if any that are comma separated, then close parenthesis, then a colon
# eg: from topic 3 homework:
# def weekly_pay(hours_worked, hourly_pay_rate):
# delete the above comments when done


    # TODO 3: use a rEST style guide for your function: https://www.python.org/dev/peps/pep-0287/#specification
    #said another way, right under your def line, add something like the class example - without the # at the beginning of each line
#    """
#    Use reST style.
#
#    :param parameter_1: this is what the first parameter represents
#    :param parameter_2: this is what the second parameter represents
#    :returns: this is what is returned
#    :raises keyError: raises an exception
#    """

    # TODO 4: calculate the area using area = pi * radius^2 (area equals pi times radius squared)
    # TODO 5: add a try/except statement to return -1 if the radius is non numeric

    # TODO 6: use a return statement to return the calculated value

#TODO 7: Modify and run your input/expected values below with the values at the bottom of the README.md to test
if __name__ == "__main__":
    input = 1
    expected = 3.14159
    #test
    output = get_area(input)
    print(f"Testing with input: {input}")
    print(f"Expected Value: {expected:.5f}")
    print(f"Actual   Value: {output:.5f}")