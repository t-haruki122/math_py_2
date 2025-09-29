class Formula():
    def __init__(self) -> None:
        self.internal_formula: Formula = None
        self.evaluation_value: float = 0
    def set_formula(self) -> None:
        if self.internal_formula != None:
            self.internal_formula.set_formula()
        else:
            self.internal_formula = Formula()
    def multiply(self, mult: float) -> None:
        if self.internal_formula != None:
            self.internal_formula.multiply(mult)
        else:
            self.evaluation_value *= mult
    def set_evaluation_value(self, val: float) -> None:
        if self.internal_formula != None:
            self.internal_formula.set_evaluation_value(val)
        else:
            self.evaluation_value = val
    def exit_formula(self) -> float:
        if self.internal_formula != None:
            res: float = self.internal_formula.exit_formula()
            if res != None:
                self.evaluation_value += res
                self.internal_formula = None
            return None
        else:
            return self.evaluation_value


def syntax_check(line: str) -> bool:
    def error(message: str) -> None:
        print(f"\n[SyntaxError] {message} !!")
    # ends with equal?
    if line[-1] != "=":
        error("Line not end with equal(=)")
        return False
    # starts with decimal?
    if not str.isdecimal(line[0]):
        error("Line not start with decimal")
        return False
    # has no consecutive operators(dots) & no illegal character?
    previous_operator: str = None
    for char in line[1:-1]:
        if char in list("+-*/."):
            if not previous_operator is None:
                error(f"Line has Consecutive Operators(dots) {previous_operator}{char}")
                return False
            previous_operator = char
            continue
        previous_operator = None
        if not str.isdecimal(char) and char != " ":
            error(f"Line has Illegal Character: {char}")
            return False
    return True


def main():
    f = Formula()
    f.set_formula()
    print("\n[Formula]")
    print("Contains operando(0-9) & operator(+-*/)")
    print("  & ends with equal (ex. 10+20*30=)")
    print("Type 'quit' ( or 'q') to exit")
    line = input("Input formula > ")
    if line == "quit" or line == "q":
        return True
    if not syntax_check(line):
        return False
    value = ""
    mem_operator = None
    for char in list(line):
        if str.isdecimal(char) or char == ".":
            value += char
            continue
        if char == " ":
            continue
        if char in list("*/+-="):
            value = float(value)
            if mem_operator == None:
                f.set_evaluation_value(value)
            if mem_operator == "*":
                f.multiply(value)
            if mem_operator == "/":
                if value == 0:
                    print("Error: Division by Zero")
                    return False
                f.multiply(1 / value)
            if mem_operator == "+":
                f.set_evaluation_value(value)
            if mem_operator == "-":
                f.set_evaluation_value(-1 * value)
            value = ""
            mem_operator = char
        if char in list("+-"):
            f.exit_formula()
            f.set_formula()
        if char == "=":
            f.exit_formula()
            print(f.evaluation_value)
            break
    return False

if __name__ == "__main__":
    while True:
        if main():
            print("\nbye")
            break