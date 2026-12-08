# String Reverser & Palindrome Using Stack

A menu-driven Python program that reverses a string and checks whether it is a palindrome using a stack: push every character, then pop them back to get the string in reverse.

**Micro Project #38** · Data Structures (Stacks) · VIII B.Tech CSE AIML

## Features

| Option | What it does |
|--------|--------------|
| 1. Enter string | Stores the string to work on |
| 2. Reverse | Pushes each character onto the stack, pops them to build the reversed string |
| 3. Palindrome check | Ignores case, spaces and punctuation, then compares the string with its stack-reversed copy |
| 4. Display stack | Shows the stack from top to bottom after pushing the string |
| 5. Exit | Ends the program |

Input checks: invalid menu choice, empty string, and choosing options 2–4 before a string is entered (empty structure).

## How to run

Requirement: Python 3 (no extra libraries).

```bash
python string_stack.py
```

Choose **1** first and type your word (without quotes), then choose **2**, **3** or **4**.

## Sample output

```
1.Enter string  2.Reverse  3.Palindrome check  4.Display stack  5.Exit
Choice: 1
Enter string: madam

Choice: 2
Reversed: madam

Choice: 3
Palindrome

Choice: 4
Stack (top to bottom): m a d a m
```

The full session is in [`sample_output.txt`](sample_output.txt). Test cases are in [`test_cases.md`](test_cases.md).

## Files

```
string_stack.py     Program (stack + menu)
test_cases.md       10 test cases with expected and actual output
sample_output.txt   Sample run
README.md           This file
Report.pdf          Project report
```

## How the stack works

```
push(c)  -> adds c on top of the stack
pop()    -> removes and returns the top character ("" if the stack is empty)

"stack"  push s,t,a,c,k  ->  top [k c a t s] bottom  ->  pop all  ->  "kcats"
```

Each operation is O(1); reversing or checking a string of length n is O(n).
