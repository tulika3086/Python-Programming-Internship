#!/usr/bin/env python3
"""Simple stock portfolio tracker using a hardcoded price dictionary."""
import csv

PRICES = {
    'AAPL': 180.0,
    'TSLA': 250.0,
    'GOOG': 120.0,
    'MSFT': 300.0,
}


def main():
    print('Stock Portfolio Tracker')
    holdings = []
    while True:
        sym = input('Enter stock symbol (blank to finish): ').strip().upper()
        if not sym:
            break
        qty = input('Enter quantity for %s: ' % sym).strip()
        try:
            qty = float(qty)
        except Exception:
            print('Invalid quantity — try again')
            continue
        holdings.append((sym, qty))

    total = 0.0
    rows = []
    for sym, qty in holdings:
        price = PRICES.get(sym, 0.0)
        value = price * qty
        rows.append((sym, qty, price, value))
        total += value

    print('\nPortfolio Value:')
    for r in rows:
        print(f'{r[0]:6}  qty={r[1]:6}  price={r[2]:7.2f}  value={r[3]:8.2f}')
    print('TOTAL = %.2f' % total)

    save = input('Save results to CSV? (y/N): ').strip().lower()
    if save == 'y':
        fn = 'portfolio_result.csv'
        with open(fn, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['symbol', 'quantity', 'price', 'value'])
            for r in rows:
                w.writerow(r)
            w.writerow(['TOTAL', '', '', total])
        print('Saved to', fn)


if __name__ == '__main__':
    main()
