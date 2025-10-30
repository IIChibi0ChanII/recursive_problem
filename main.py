def letter_combination(digits):
    if not digits:
        return []
    keypad = {"2": "abc",
              "3": "def",
              "4": "ghi",
              "5": "jkl",
              "6": "mno",
              "7": "pqrs",
              "8": "tuv",
              "9": "wxyz",}
    def backtrack(index, current_combo):
        if index == len(digits):
            combination.append(current_combo)
            return
        current_digit = digits[index]
        letters = keypad.get(current_digit, "")

        for letter in letters:
            backtrack(index+1, current_combo + letter)
    combination = []
    backtrack(0, "")
    return combination
digits = "374"
result = letter_combination(digits)
print(f"combination for {digits} : {result}")
print(f"length: {len(result)}")