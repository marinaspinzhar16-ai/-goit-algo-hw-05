import timeit


# =========================
# Boyer-Moore
# =========================

def build_shift_table(pattern):
    table = {}
    length = len(pattern)

    for i in range(length - 1):
        table[pattern[i]] = length - i - 1

    if pattern:
        table.setdefault(pattern[-1], length)

    return table


def boyer_moore_search(text, pattern):
    if not pattern:
        return 0

    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


# =========================
# Knuth-Morris-Pratt (KMP)
# =========================

def compute_lps(pattern):
    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    if not pattern:
        return 0

    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j

        elif i < len(text) and text[i] != pattern[j]:
            if j:
                j = lps[j - 1]
            else:
                i += 1

    return -1


# =========================
# Rabin-Karp
# =========================

def rabin_karp_search(text, pattern):
    if not pattern:
        return 0

    d = 256
    q = 101

    m = len(pattern)
    n = len(text)

    if m > n:
        return -1

    p_hash = 0
    t_hash = 0
    h = 1

    for _ in range(m - 1):
        h = (h * d) % q

    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    for i in range(n - m + 1):

        if p_hash == t_hash:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            t_hash = (
                d * (t_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % q

            if t_hash < 0:
                t_hash += q

    return -1


# =========================
# Benchmark
# =========================

def benchmark(text, pattern, repeats=100):
    results = {
        "Boyer-Moore": timeit.timeit(
            lambda: boyer_moore_search(text, pattern),
            number=repeats
        ),
        "KMP": timeit.timeit(
            lambda: kmp_search(text, pattern),
            number=repeats
        ),
        "Rabin-Karp": timeit.timeit(
            lambda: rabin_karp_search(text, pattern),
            number=repeats
        )
    }

    return results


def print_results(title, results):
    print(f"\n{title}")
    print("-" * 50)

    for algorithm, time_value in results.items():
        print(f"{algorithm:<15}: {time_value:.6f} сек")

    fastest = min(results, key=results.get)

    print("-" * 50)
    print(f"Найшвидший алгоритм: {fastest}")


# =========================
# Main
# =========================

def main():

    with open("article1.txt", "r", encoding="utf-8") as f:
        text1 = f.read()

    with open("article2.txt", "r", encoding="utf-8") as f:
        text2 = f.read()

    # Змініть за потреби на слово,
    # яке гарантовано є у ваших статтях
    existing_pattern = "алгоритм"

    # Підрядок, якого точно немає
    fake_pattern = "суперквантовийгіпердвигун123"

    print("=" * 60)
    print("СТАТТЯ 1")
    print("=" * 60)

    result1_exist = benchmark(text1, existing_pattern)
    print_results(
        f"Існуючий підрядок: '{existing_pattern}'",
        result1_exist
    )

    result1_fake = benchmark(text1, fake_pattern)
    print_results(
        f"Вигаданий підрядок: '{fake_pattern}'",
        result1_fake
    )

    print("\n" + "=" * 60)
    print("СТАТТЯ 2")
    print("=" * 60)

    result2_exist = benchmark(text2, existing_pattern)
    print_results(
        f"Існуючий підрядок: '{existing_pattern}'",
        result2_exist
    )

    result2_fake = benchmark(text2, fake_pattern)
    print_results(
        f"Вигаданий підрядок: '{fake_pattern}'",
        result2_fake
    )

    print("\n" + "=" * 60)
    print("ЗАГАЛЬНИЙ РЕЙТИНГ")
    print("=" * 60)

    total = {
        "Boyer-Moore":
            result1_exist["Boyer-Moore"]
            + result1_fake["Boyer-Moore"]
            + result2_exist["Boyer-Moore"]
            + result2_fake["Boyer-Moore"],

        "KMP":
            result1_exist["KMP"]
            + result1_fake["KMP"]
            + result2_exist["KMP"]
            + result2_fake["KMP"],

        "Rabin-Karp":
            result1_exist["Rabin-Karp"]
            + result1_fake["Rabin-Karp"]
            + result2_exist["Rabin-Karp"]
            + result2_fake["Rabin-Karp"]
    }

    for algorithm, total_time in total.items():
        print(f"{algorithm:<15}: {total_time:.6f} сек")

    overall_fastest = min(total, key=total.get)

    print("\nНайшвидший алгоритм загалом:", overall_fastest)


if __name__ == "__main__":
    main()
