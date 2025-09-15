def main():
    cost = 50
    accepted_coins = [25, 10, 5]
    total_inserted = 0

    while total_inserted < cost:
        print(f"Amount Due: {cost - total_inserted}")
        coin = int(input("Insert Coin: "))

        if coin in accepted_coins:
            total_inserted += coin

    print(f"Change Owed: {total_inserted - cost}")


if __name__ == "__main__":
    main()
