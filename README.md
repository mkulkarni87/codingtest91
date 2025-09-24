Author: Mayuresh Kulkarni

Date: September 2025

# Problem Breakdown
I have broken down the problem into two parts. 

The first part (<code>extract_number</code> function) takes the text string or the sentence and returns just the number. It handles spaces between digits by removing the spaces. It handles special characters (like commas and #) by removing the numbers which have them. This is based on the test cases shown in the problem definition. This number can handle decimals, but for now, it only outputs integers. The problem did not specify integers or decimals, so I am assuming integers.

The second part (<code>number_to_words</code> function) takes a text string as an input and returns the word version of the number as the output. This function uses the <code>extract_number</code> function to process the input. This function can only process numbers going into the billions, but it can be extended if needed.

# Assumptions and Considerations
1. We are only considering positive integers.
2. We are not going beyond billions.
3. I have added an input file where each line will be processed as a separate sentence. The user may add their inputs to this file. As it is set up, on running the test.py file, all the lines of the input file will be processed. The output is directed to the terminal using print statements.
4. I have written a test function to test the inputs given in the problem description. Tests pass. 
5. I don't like that the <code>extract_number</code> function can output either a string or an integer. This can be handled better.
6. I am throwing away numbers with all special characters but may be some special characters like '$' or '%' should be processed differently.
7. I used regex101.com to get my regular expressions right. I am using 're' which is a standard library.
8. I have commented my code where I think explanations are needed.