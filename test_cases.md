# Test Cases

All cases were run on `string_stack.py` with Python 3. Actual output matched expected output in every case.

| # | Input | Expected output | Actual output | Type | Result |
|---|-------|-----------------|---------------|------|--------|
| 1 | Choice 1 → `hello`, Choice 2 | `Reversed: olleh` | `Reversed: olleh` | Normal | Pass |
| 2 | Choice 1 → `madam`, Choice 3 | `Palindrome` | `Palindrome` | Normal | Pass |
| 3 | Choice 1 → `santosh`, Choice 3 | `Not a palindrome` | `Not a palindrome` | Normal | Pass |
| 4 | Choice 1 → `A man, a plan, a canal: Panama`, Choice 3 | `Palindrome` | `Palindrome` | Edge – spaces, punctuation, mixed case | Pass |
| 5 | Choice 1 → `Racecar`, Choice 2 then 3 | `Reversed: racecaR`, `Palindrome` | `Reversed: racecaR`, `Palindrome` | Edge – capital letter | Pass |
| 6 | Choice 1 → `stack`, Choice 4 | `Stack (top to bottom): k c a t s` | `Stack (top to bottom): k c a t s` | Normal – stack display | Pass |
| 7 | Choice 1 → `a`, Choice 3 | `Palindrome` | `Palindrome` | Edge – single character | Pass |
| 8 | Choice 2 before entering any string | `Enter a string first!` | `Enter a string first!` | Edge – empty structure | Pass |
| 9 | Choice 1 → *(press Enter only)* | `Empty string not allowed!` | `Empty string not allowed!` | Edge – empty input | Pass |
| 10 | Choice `7`, then `abc` | `Invalid choice!` (both) | `Invalid choice!` (both) | Edge – invalid choice | Pass |
