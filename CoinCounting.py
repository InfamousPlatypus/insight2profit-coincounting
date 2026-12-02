def represent_money(amount: int) -> str:
    coins = ((25, 'Q'), (10, 'D'), (5, 'N'), (1, 'P'))
    remaining = amount
    letters = ""
    #Yes, I know this is not pure. Purity complicates things by making it less clear what the function does.
    #
    for value, abbr in coins:
        count, remaining = divmod(remaining, value)
        letters += abbr * count
    return f"{amount} | {letters}"

def build_report(start: int, end: int) -> str:
    return "\n".join(map(represent_money, range(start, end + 1)))

if __name__ == "__main__":
    print(build_report(1, 100))
