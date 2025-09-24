import re


def number_to_words(num_str):
    '''This function conversation the number to words. Uses the extract_number function.
    Invalid numbers will give 'number invalid' messages.
    
    Input: string with number in it
    Output: string (word version of the number with the right ands and commas)
    '''

    number = extract_number(num_str)

    # use the other function to pick up invalid numbers
    if number == "number invalid":
        return "number invalid"
    
    # simple case
    if number == 0:
        return "zero"

    # only going up to billions for now, we can extend this in the future
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
             "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = [(10**9, " billion"), (10**6, " million"), (10**3, " thousand"), (1, "")]

    # this is the base function, it will be re-used
    def three_digits_to_words(num):
        word = ""
        hundred = num // 100
        remainder = num % 100

        # build up the word string based on the number - hundreds, teens, and then tens and ones
        if hundred > 0:
            word += ones[hundred] + " hundred"
            if remainder > 0:
                word += " and "
        if remainder >= 20:
            word += tens[remainder // 10]
            if remainder % 10 > 0:
                word += "-" + ones[remainder % 10]
        elif remainder >= 10:
            word += teens[remainder - 10]
        elif remainder > 0:
            word += ones[remainder]
    
        return word

    # we start with an empty string and build up
    parts = ""
    for value, name in thousands:
        count = number // value        
        number %= value
        if count > 0:
            part_word = three_digits_to_words(count)
            
            # assign and or comma based on the remainder
            # if remainder is less than 100, then we want 'and'
            if name:
                if (number <= 100):
                    part_word +=  name + " and " 
                else:
                    part_word +=  name + ", " 
            parts = parts + part_word

    return parts


def extract_number(text):
    '''Function used to extract numbers from text.
        Spaces between digits will be removed.
        Numbers/digits with commas between them will be 'invalid'.
    
    Input: text string
    Output: an integer or a 'number invalid' string.
    '''
    
    # removes spaces between digits
    # this will change the '23 456,9' to '23456,9'
    text = re.sub(r'(?<=\d) (?=\d)', '', text )

    # removes string parts (defined by spaces) with special characters
    # this will change the '23456,9' to ''
    # this will change the '#65678' to '#65678'
    words = text.split()
    text = [word for word in words if not re.search(r'[^A-Za-z0-9.]', word)]
    text = ' '.join(text)

    # regex to find numbers (decimal numbers allowed)
    pattern = r'\d+(?:\s\d+)*(?:\.\d+)?'
    match = re.findall(pattern, text)

    # if list is empty, return "number invalid", otherwise handle fload and int
    if match == []:
        match = "number invalid"
    else: 
        match = int(match[0])
    return match

def test_add():
    '''This function can be repurposed into an existing testing framework'''

    assert extract_number("The database has 66723107008 records.") == 66723107008
    assert extract_number("We processed 9121 records.") == 9121
    assert extract_number("The pump is 536 deep underground.") == 536
    assert extract_number("Interactive and printable 10022 ZIP code") == 10022
    assert extract_number("Variables reported as having a missing type #65678.") == 'number invalid'
    assert extract_number("I received 23 456,9 KGs.") == 'number invalid'

    assert number_to_words("The database has 66723107008 records.") == 'sixty-six billion, seven hundred and twenty-three million, one hundred and seven thousand and eight'
    assert number_to_words("We processed 9121 records.") == 'nine thousand, one hundred and twenty-one'
    assert number_to_words("The pump is 536 deep underground.") == 'five hundred and thirty-six'
    assert number_to_words("Interactive and printable 10022 ZIP code") == 'ten thousand and twenty-two'
    assert number_to_words("Variables reported as having a missing type #65678.") == 'number invalid'
    assert number_to_words("I received 23 456,9 KGs.") == 'number invalid'
    

# to run on the terminal
# print(number_to_words("The database has 66723107008 records."))
# print(number_to_words("The database has 66723107008 records."))

# to run the tests 
# test_add()

with open("input.txt", "r") as file:
    for line in file:
        print(line, number_to_words(line))
        print("\n")