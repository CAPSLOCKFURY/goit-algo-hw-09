import time


def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount = amount % coin

    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    used_coins = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    used_coins[i] = coin

    result = {}
    current_sum = amount
    while current_sum > 0:
        coin = used_coins[current_sum]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_sum -= coin

    return result


if __name__ == "__main__":
    test_amount = 113

    print(f"Сума для видачі: {test_amount}")
    print(f"Жадібний алгоритм: {find_coins_greedy(test_amount)}")
    print(f"Динамічне програмування: {find_min_coins(test_amount)}")

    large_amount = 100000
    print(f"\nТестування на великій сумі: {large_amount}")

    start_time = time.time()
    find_coins_greedy(large_amount)
    print(f"Час виконання (Жадібний): {time.time() - start_time:.6f} сек")

    start_time = time.time()
    find_min_coins(large_amount)
    print(f"Час виконання (ДП): {time.time() - start_time:.6f} сек")