STOCK_PRICES = {
    "AAPL": 195.50,
    "GOOGL": 168.30,
    "AMZN": 178.90,
    "TSLA": 245.60,
    "MSFT": 420.15,
}


def display_prices():
    print("\nAvailable Stocks:")
    print(f"{'Symbol':<10}{'Price ($)':>10}")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10}{price:>10.2f}")


def get_portfolio():
    portfolio = {}
    print("\nEnter the number of shares you own for each stock (0 if none).")
    for symbol in STOCK_PRICES:
        while True:
            try:
                shares = int(input(f"{symbol}: "))
                if shares < 0:
                    print("Please enter a non-negative number.")
                    continue
                portfolio[symbol] = shares
                break
            except ValueError:
                print("Please enter a whole number.")
    return portfolio


def calculate_totals(portfolio):
    breakdown = {}
    total_value = 0.0
    for symbol, shares in portfolio.items():
        if shares > 0:
            value = shares * STOCK_PRICES[symbol]
            breakdown[symbol] = value
            total_value += value
    return breakdown, total_value


def display_summary(breakdown, total_value):
    print("\n" + "=" * 35)
    print("PORTFOLIO SUMMARY")
    print("=" * 35)

    if not breakdown:
        print("You don't own any shares.")
        return

    print(f"{'Symbol':<10}{'Shares':>8}{'Value ($)':>15}")
    for symbol, value in breakdown.items():
        shares = int(value / STOCK_PRICES[symbol])
        print(f"{symbol:<10}{shares:>8}{value:>15.2f}")

    print("-" * 35)
    print(f"{'Total Investment:':<25}${total_value:>9.2f}")


def main():
    print("Welcome to the Stock Portfolio Tracker!")
    display_prices()
    portfolio = get_portfolio()
    breakdown, total_value = calculate_totals(portfolio)
    display_summary(breakdown, total_value)


if __name__ == "__main__":
    main()