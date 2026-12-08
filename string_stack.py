stack = []

def push(c): stack.append(c)
def pop(): return stack.pop() if stack else ""

def reverse(text):
    for ch in text:
        push(ch)
    return "".join(pop() for _ in text)

def is_palindrome(text):
    clean = "".join(ch.lower() for ch in text if ch.isalnum())
    return clean == reverse(clean)

text = ""
while True:
    print("\n1.Enter string  2.Reverse  3.Palindrome check  4.Display stack  5.Exit")
    ch = input("Choice: ")
    if ch not in ("1", "2", "3", "4", "5"):
        print("Invalid choice!")
    elif ch == "5":
        break
    elif ch == "1":
        text = input("Enter string: ")
        if not text:
            print("Empty string not allowed!")
    elif not text:
        print("Enter a string first!")
    elif ch == "2":
        print("Reversed:", reverse(text))
    elif ch == "3":
        print("Palindrome" if is_palindrome(text) else "Not a palindrome")
    elif ch == "4":
        for c in text:
            push(c)
        print("Stack (top to bottom):", " ".join(stack[::-1]))
        stack.clear()
