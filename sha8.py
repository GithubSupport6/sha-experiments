def rotl8(v, n):
    return ((v << n) | (v >> (8 - n))) & 0xFF

def mini_hash(m1, m2):
    # Начальные константы
    iv_a, iv_b = 0x12, 0x34

    a, b = iv_a, iv_b

    # 1. Шаг перемешивания (аналог раундов SHA)
    a = (a + m1) & 0xFF
    a = a ^ rotl8(b, 3)

    b = (b + m2) & 0xFF
    b = b ^ a

    # 2. Feed-forward (аналог того самого сложения в конце SHA)
    final_a = (a + iv_a) & 0xFF
    final_b = (b + iv_b) & 0xFF

    return (final_a, final_b)

def xor_reverse(number): # можно генерировать не все сразу а на ходу
    options_a = []
    options_b = []
    depth = 0
    while number > 0:
        digit = number % 2
        if (digit == 0): # same numbers
            for i in options_a:

            options_a += 1 << depth
            options_b += 0 << depth

            options_a += 0 << depth
            options_b += 1 << depth

        if (digit == 1):
            options_a += 1 << depth
            options_b += 0 << depth

            options_a += 0 << depth
            options_b += 1 << depth

        depth += 1
        number = number / 2



def unhash(hash):
    # setting prediction for two branches
    a_prediction_1 = hash[0] / 2 if hash[0] % 2 == 0 else hash[0] / 2 + 1 # take average
    a_prediction_2 = hash[0] / 2

    b_prediction_1 = hash[1] / 2 if hash[0] % 2 == 0 else hash[0] / 2 + 1 # take average
    b_prediction_2 = hash[1] / 2

    # dfs?
    options = []



# Пример использования:
msg = (100, 200) # m1, m2
print(f"Hash: {mini_hash(*msg)}")


