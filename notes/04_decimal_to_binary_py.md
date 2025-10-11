# Learnings from the Decimal-to-Binary Python Script

### ## Algorithmic Logic
* I learned that the core of decimal-to-binary conversion is repeatedly **dividing by 2** and tracking the remainders.
* The process uses the **modulo operator (`%`)** to find the binary digit (0 or 1) and **floor division (`//`)** to prepare the number for the next iteration.
* I understood that the remainders are generated in reverse order (from least significant to most significant bit), which is why they must be prepended to the result string.

### ## Python Programming Concepts
* **Functions:** I learned to encapsulate logic in a reusable function (`def decimal_to_binary(...)`).
* **Loops:** I used a `while` loop to repeat the division process until the number became zero.
* **User Input:** I learned how to prompt a user for input using the `input()` function and convert it to an integer with `int()`.
* **Error Handling:** I used a `try...except` block to gracefully handle invalid input (like a user typing text instead of a number) without crashing the program.
* **String Manipulation:** I practiced converting numbers to strings with `str()` and building a new string by prepending characters (`binary_str = str(remainder) + binary_str`).
