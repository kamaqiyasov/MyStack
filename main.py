from stack import Stack

def check_balance(string: str) -> bool:
    brackets_pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    stack = Stack()
    opened_bracket = set(brackets_pairs.values())
    for bracket in string:   
        if bracket in opened_bracket:
            stack.push(bracket)
        elif bracket in brackets_pairs:
            if stack.is_empty() or stack.pop() != brackets_pairs[bracket]:
                return False

    return stack.is_empty()

def main():
    string_input = input("Введите строку со скобками: ")
    print("Сбалансированно" if check_balance(string_input) else "Несбалансированно")
    
if __name__ == "__main__":
    main()