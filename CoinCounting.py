def represent_money(amount: int) -> str:
    coins = ((25, 'Q'), (10, 'D'), (5, 'N'), (1, 'P'))
    remaining = amount
    letters = ""
    #Yes, I know this is not preferred functional style. 
    #This is O(n), the the higher order functionsI belive would also be O(n), but less clear especially for low n, 
    #the speed difference is none. Therefore there is no advantage beyond style, I prefer clarity in this case.
    for value, abbr in coins:
        count, remaining = divmod(remaining, value)
        letters += abbr * count
    return f"{amount} | {letters}"

def build_report(start: int, end: int) -> str:
    return "\n".join(map(represent_money, range(start, end + 1)))

if __name__ == "__main__":
    print(build_report(1, 100))
