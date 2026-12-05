"""
1) Add the file and topic details.
   a) Mention the file name as `03-bit-diff.py`.
   b) Mention the topic as "Bit Difference".
   c) Introduce the program as a way to count how many bits are different.

2) Explain bit difference.
   a) Pause the program before showing examples.
   b) Explain that XOR marks the bits that are different.
   c) Explain that counting 1s gives the number of different bits.

3) Show fixed examples.
   a) Use `5 ^ 3` to compare two numbers.
   b) Print the XOR result in decimal and binary.
   c) Count the different bits using `.count('1')`.
   d) Repeat the same process with `9 ^ 5`.

4) Ask for a number.
   a) Ask the user to enter a number.
   b) Suggest example values like 4 or 6.
   c) Convert the input into an integer.

5) Ask for a prediction.
   a) Ask how many bits differ between the user's number and 7.
   b) Store the user's guess.

6) Calculate the bit difference.
   a) Pause before showing the answer.
   b) Use `n ^ 7` to mark the differing bits.
   c) Convert the XOR result into binary.
   d) Use `.count('1')` to count the different bits.

7) Display the final result.
   a) Print the XOR expression.
   b) Print the binary result.
   c) Print the number of different bits.
   d) Show the user's original guess.
"""

# 03-bit-diff.py
# Topic: Bit Difference

input("Bit difference - XOR shows which bits differ. Press Enter ")
print(" 5 ^ 3 =", 5 ^ 3, " binary", bin(5 ^ 3)[2:], " bits different:", bin(5 ^ 3).count('1'))
print(" 9 ^ 5 =", 9 ^ 5, " binary", bin(9 ^ 5)[2:], " bits different:", bin(9 ^ 5).count('1'))

n = int(input("Enter a number (try 4 or 6): "))
guess = input("How many bits differ between " + str(n) + " and 7? ")

input("XOR marks the differing bits - count the 1s. Press Enter ")

diff = bin(n ^ 7).count('1')
print(" ", n, "^ 7 = binary", bin(n ^ 7)[2:], " different bits:", diff, " your guess:", guess)