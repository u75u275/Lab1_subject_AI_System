import math


# ======================================================================================
# КЛАС АНАЛІЗАТОРА (Логіка розрахунків)
# ======================================================================================

class BinarySimilarityAnalyzer:
    def __init__(self, n_features):
        self.n = n_features

    def get_components(self, vec_x, vec_y):
        """
        Розрахунок змінних a, b, g, h.
        """
        a = 0  # (1, 1)
        b = 0  # (0, 0)
        g = 0  # (1, 0)
        h = 0  # (0, 1)

        for i in range(self.n):
            if vec_x[i] == 1 and vec_y[i] == 1:
                a += 1
            elif vec_x[i] == 0 and vec_y[i] == 0:
                b += 1
            elif vec_x[i] == 1 and vec_y[i] == 0:
                g += 1
            elif vec_x[i] == 0 and vec_y[i] == 1:
                h += 1
        return a, b, g, h

    # --- Функції подібності ---

    def s1_russell_rao(self, a, b, g, h):
        return a / self.n

    def s2_jaccard(self, a, b, g, h):
        denom = a + g + h
        return a / denom if denom != 0 else 1.0

    def s3_dice(self, a, b, g, h):
        denom = 2 * a + g + h
        return (2 * a) / denom if denom != 0 else 1.0

    def s4_sokal_sneath(self, a, b, g, h):
        denom = a + 2 * (g + h)
        return a / denom if denom != 0 else 1.0

    def s5_sokal_michener(self, a, b, g, h):
        return (a + b) / self.n

    def s6_kulczynski(self, a, b, g, h):
        denom = g + h
        return a / denom if denom != 0 else 999.0

    def s7_yule(self, a, b, g, h):
        numerator = (a * b) - (g * h)
        denom = (a * b) + (g * h)
        return numerator / denom if denom != 0 else 0.0

    def custom_risk_similarity(self, a, b, g, h):
        # Авторська функція ризику
        return (2 * a + g) / (2 * self.n)

    def hamming_distance(self, g, h):
        return g + h


# ======================================================================================
# ДАНІ ТА ФУНКЦІЇ ВВЕДЕННЯ
# ======================================================================================

FEATURES_LIST = [
    "1. Сміттєвий рейтинг (Junk Rating)",
    "2. Вбудоване плече (Leverage)",
    "3. Волатильність > 50%",
    "4. Низька ліквідність",
    "5. Відсутність регуляції",
    "6. Дата експірації (обмежений термін)",
    "7. Просадка (Drawdown) > 70%"
]

# Еталони (Ризикові профілі)
etalons = {
    "Сміттєва облігація (Junk Bond)": [1, 0, 0, 1, 0, 1, 0],
    "Акція малої кап. (Small-Cap)": [1, 0, 1, 1, 0, 0, 1],
    "Крипто-токен (Crypto Token)": [1, 0, 1, 0, 1, 0, 1],
    "Маржинальний ETF (Lev. ETF)": [0, 1, 1, 0, 0, 0, 1],
    "Ф'ючерс (Futures Contract)": [0, 1, 1, 0, 0, 1, 0]
}


def get_manual_input(features):
    """
    Функція для ручного введення назви та вектора ознак з перевіркою.
    """
    print("\n" + "=" * 60)
    print("   РЕЖИМ РУЧНОГО ВВЕДЕННЯ ДАНИХ ОБ'ЄКТА")
    print("=" * 60)

    # 1. Введення назви
    obj_name = input("Введіть назву об'єкта для аналізу: ").strip()
    if not obj_name:
        obj_name = "Без назви"

    print(f"\nЗаповніть вектор ознак для '{obj_name}' (введіть 0 або 1):")

    vector = []
    # 2. Почергове введення характеристик
    for feature in features:
        while True:
            val = input(f"  > {feature}? [0/1]: ")
            if val.strip() == '0':
                vector.append(0)
                break
            elif val.strip() == '1':
                vector.append(1)
                break
            else:
                print("    [ПОМИЛКА] Будь ласка, введіть тільки цифру 0 або 1.")

    return obj_name, vector


# ======================================================================================
# ГОЛОВНИЙ БЛОК
# ======================================================================================

def main():
    n = 7
    analyzer = BinarySimilarityAnalyzer(n)

    # --- ЧАСТИНА B: РУЧНЕ ВВЕДЕННЯ ТА АНАЛІЗ ---

    # Викликаємо функцію ручного введення
    target_name, target_vec = get_manual_input(FEATURES_LIST)

    print("\n" + "=" * 110)
    print(f"РЕЗУЛЬТАТИ АНАЛІЗУ ДЛЯ: {target_name}")
    print(f"Вектор: {target_vec}")
    print("=" * 110)

    print(
        f"{'Еталон':<35} | {'S1(RR)':<6} | {'S2(Jac)':<6} | {'S3(Dic)':<6} | {'S5(SM)':<6} | {'S7(Yul)':<6} | {'CUSTOM RISK'}")
    print("-" * 110)

    # Порівняння з еталонами
    for et_name, et_vec in etalons.items():
        a, b, g, h = analyzer.get_components(target_vec, et_vec)

        s1 = analyzer.s1_russell_rao(a, b, g, h)
        s2 = analyzer.s2_jaccard(a, b, g, h)
        s3 = analyzer.s3_dice(a, b, g, h)
        s5 = analyzer.s5_sokal_michener(a, b, g, h)
        s7 = analyzer.s7_yule(a, b, g, h)
        s_risk = analyzer.custom_risk_similarity(a, b, g, h)

        # Маркер небезпеки (!)
        alert = "(!)" if s_risk > 0.5 else ""

        print(f"{et_name:<35} | {s1:.3f}  | {s2:.3f}  | {s3:.3f}  | {s5:.3f}  | {s7:.3f}  | {s_risk:.3f} {alert}")

    # ==============================================================================================
    def analyze_pair(v1, v2):
        n = len(v1)
        a = sum(1 for i in range(n) if v1[i] == 1 and v2[i] == 1)  # 1-1
        b = sum(1 for i in range(n) if v1[i] == 1 and v2[i] == 0)  # 1-0
        c = sum(1 for i in range(n) if v1[i] == 0 and v2[i] == 1)  # 0-1
        d = sum(1 for i in range(n) if v1[i] == 0 and v2[i] == 0)  # 0-0

        # S1 (Jaccard) = a / (a + b + c)
        s1_val = a / (a + b + c) if (a + b + c) > 0 else 0.0
        # Hamming Distance = b + c (кількість розбіжностей)
        hamming_dist = b + c

        return s1_val, hamming_dist

    print("\n" + "=" * 80)

    # ==============================================================================================
    # РОЗШИРЕНИЙ ВИВІД РЕЗУЛЬТАТІВ (ЗАВДАННЯ 4, 5, 6)
    # ==============================================================================================

    # 1. Визначаємо допоміжну функцію для розрахунків у цьому блоці
    def analyze_pair(v1, v2):
        n = len(v1)
        a = sum(1 for i in range(n) if v1[i] == 1 and v2[i] == 1)
        b = sum(1 for i in range(n) if v1[i] == 1 and v2[i] == 0)
        c = sum(1 for i in range(n) if v1[i] == 0 and v2[i] == 1)
        # S1 (Jaccard)
        s1 = a / (a + b + c) if (a + b + c) > 0 else 0.0
        # Hamming Distance
        hamming = b + c
        return s1, hamming

    # ВИБІР ЕТАЛОНУ ДЛЯ ЕКСПЕРИМЕНТІВ
    selected_name = "Крипто-токен (Crypto Token)"
    base_vector = etalons[selected_name]

    print("\n" + "=" * 90)
    print(f"БАЗОВИЙ ЕТАЛОН ДЛЯ ЗАВДАНЬ: '{selected_name}'")
    print(f"Вектор: {base_vector}")
    print("=" * 90)

    # --- ЗАВДАННЯ 4 ---
    print("\n" + "=" * 90)
    print(f"\033[1m\033[36mЗавдання 4: Приклади Min/Max значень для функції S2 (Jaccard).\033[0m")
    print("-" * 90)

    # 1. Підготовка даних (використовуємо той самий еталон для чистоти експерименту)
    name_t4 = "Акція малої кап. (Small-Cap)"
    vec_base_t4 = etalons[name_t4]

    # --- ЧАСТИНА 1: МІНІМУМ (S1 = 0.0) ---
    # Щоб S1 (Jaccard) = 0, не повинно бути спільних одиниць (a=0).
    # Створимо вектор, де замість 1 стоять 0. (Нулі можна замінити на 1 або 0, головне прибрати збіги 1-1).
    vec_min_t4 = [0 if x == 1 else 1 for x in vec_base_t4]

    # Розрахунок S1
    # a = перетин одиниць
    a_min = sum(1 for i in range(len(vec_base_t4)) if vec_base_t4[i] == 1 and vec_min_t4[i] == 1)
    # b, c = розбіжності
    b_min = sum(1 for i in range(len(vec_base_t4)) if vec_base_t4[i] == 1 and vec_min_t4[i] == 0)
    c_min = sum(1 for i in range(len(vec_base_t4)) if vec_base_t4[i] == 0 and vec_min_t4[i] == 1)
    denom_min = a_min + b_min + c_min
    s1_min = a_min / denom_min if denom_min > 0 else 0.0

    print(f"\033[1mПРИКЛАД 1: МІНІМУМ (S2 -> 0)\033[0m")
    print(f"{'Вектор':<30} | {'Значення'}")
    print("-" * 90)
    print(f"{'Еталон':<30} | {vec_base_t4}")
    print(f"{'Об\'єкт (Без перетинів)':<30} | {vec_min_t4}")
    print("-" * 90)
    print(f"{'Результат S1 (Jaccard)':<30} | {s1_min:.3f} --> {'✅ МІНІМУМ' if s1_min == 0 else '❌ ПОМИЛКА'}")
    print("\n")

    # --- ЧАСТИНА 2: МАКСИМУМ (S1 = 1.0) ---
    # Щоб S1 = 1, вектори повинні повністю збігатися (b=0, c=0).
    vec_max_t4 = vec_base_t4[:]

    # Розрахунок S1
    a_max = sum(1 for i in range(len(vec_base_t4)) if vec_base_t4[i] == 1 and vec_max_t4[i] == 1)
    # b і c будуть 0
    denom_max = a_max  # + 0 + 0
    s1_max = a_max / denom_max if denom_max > 0 else 1.0  # Якщо обидва пусті, вважаємо 1.0 або 0.0 залежно від визначення

    print(f"\033[1mПРИКЛАД 2: МАКСИМУМ (S2 -> 1)\033[0m")
    print(f"{'Вектор':<30} | {'Значення'}")
    print("-" * 90)
    print(f"{'Еталон':<30} | {vec_base_t4}")
    print(f"{'Об\'єкт (Ідентичний)':<30} | {vec_max_t4}")
    print("-" * 90)
    print(f"{'Результат S1 (Jaccard)':<30} | {s1_max:.3f} --> {'✅ МАКСИМУМ' if s1_max == 1 else '❌ ПОМИЛКА'}")
    print("=" * 90 + "\n")

    # --- ЗАВДАННЯ 5 (ОНОВЛЕНЕ: ДЕТАЛІЗОВАНИЙ ВИВІД) ---
    print("\n" + "=" * 90)
    print(f"\033[1m\033[33mЗавдання 5: Приклади розпізнавання за відстанню Хеммінга.\n"
          f"Один з прикладів має дорівнювати номеру у списку (7).\033[0m")
    print("-" * 90)

    # 1. Підготовка даних
    # Використовуємо той самий еталон зі словника, щоб уникнути помилок змінних
    name_t5 = "Акція малої кап. (Small-Cap)"
    vec_base_t5 = etalons[name_t5]

    # --- ПРИКЛАД 1: ВІДСТАНЬ = 7 (Ваш номер) ---
    # Щоб отримати відстань 7 на векторі довжиною 7, треба інвертувати всі біти.
    vec_hamming_7 = [1 - x for x in vec_base_t5]
    h7 = sum(1 for i in range(len(vec_base_t5)) if vec_base_t5[i] != vec_hamming_7[i])

    print(f"\033[1mПРИКЛАД 1: Цільова відстань = 7 (Інверсія)\033[0m")
    print(f"{'Вектор':<25} | {'Значення'}")
    print("-" * 90)
    print(f"{'Еталон':<25} | {vec_base_t5}")
    print(f"{'Об\'єкт (Інвертований)':<25} | {vec_hamming_7}")
    print("-" * 90)
    print(f"{'Відстань Хеммінга':<25} | {h7} --> {'✅ ВИКОНАНО' if h7 == 7 else '❌ ПОМИЛКА'}")
    print("\n")

    # --- ПРИКЛАД 2: ДОВІЛЬНА ВІДСТАНЬ (Наприклад, 2) ---
    # Змінюємо лише перші 2 біти еталону
    vec_hamming_2 = vec_base_t5[:]
    vec_hamming_2[0] = 1 - vec_hamming_2[0]  # Інверсія 1-го біта
    vec_hamming_2[1] = 1 - vec_hamming_2[1]  # Інверсія 2-го біта
    h2 = sum(1 for i in range(len(vec_base_t5)) if vec_base_t5[i] != vec_hamming_2[i])

    print(f"\033[1mПРИКЛАД 2: Довільна відстань = 2 (Змінено 2 біти)\033[0m")
    print(f"{'Вектор':<25} | {'Значення'}")
    print("-" * 90)
    print(f"{'Еталон':<25} | {vec_base_t5}")
    print(f"{'Об\'єкт (Змінений)':<25} | {vec_hamming_2}")
    print("-" * 90)
    print(f"{'Відстань Хеммінга':<25} | {h2} --> Приклад іншої відстані")
    # --- ЗАВДАННЯ 6 ---


    print("\n" + "=" * 90)
    print(f"\033[1m\033[32mЗавдання 6: Приклад, де відстань Хеммінга дорівнює функції S6 (Кульжинського).\033[0m")
    print("-" * 90)

    # ЕТАП 1: Вибір еталону
    # Нам потрібен еталон, у якого є рівно 4 одиниці (щоб a=4).
    # "Акція малої кап." має одиниці на позиціях: 0, 2, 3, 6. (Всього 4).
    base_name = "Акція малої кап. (Small-Cap)"
    base_vec = etalons[base_name]

    # ЕТАП 2: Створення експериментального об'єкта
    # Нам потрібно:
    # 1. Зберегти всі 4 спільні одиниці (щоб a=4).
    # 2. Зробити так, щоб відстань Хеммінга (g+h) дорівнювала 2.
    #    Оскільки g=0 (ми не прибираємо одиниці еталону), треба h=2 (додати дві зайві одиниці там, де були нулі).
    #    У еталону нулі на позиціях: 1, 4, 5. Змінимо позиції 1 і 4 на одиниці.

    task6_vec = base_vec[:]  # Копіюємо
    task6_vec[1] = 1  # Змінюємо 0 -> 1 (Це збільшить Hamming на 1)
    task6_vec[4] = 1  # Змінюємо 0 -> 1 (Це збільшить Hamming ще на 1)

    # ЕТАП 3: Розрахунок
    analyzer = BinarySimilarityAnalyzer(n_features=7)
    a, b, g, h = analyzer.get_components(base_vec, task6_vec)

    hamming_dist = g + h
    s6_val = analyzer.s6_kulczynski(a, b, g, h)

    # Виведення
    print(f"{'Вектор':<20} | {'Значення'}")
    print("-" * 90)
    print(f"{'Еталон (' + base_name + ')':<30} | {base_vec}")
    print(f"{'Експериментальний об\'єкт':<37} | {task6_vec}")
    print("-" * 90)
    print(f"{'Компоненти':<30} | a={a} (1-1), b={b} (0-0), g={g} (1-0), h={h} (0-1)")
    print("-" * 90)
    print(f"{'Метрика':<30} | {'Результат'}")
    print("-" * 90)
    print(f"{'Відстань Хеммінга (g+h)':<30} | {hamming_dist}")
    print(f"{'Функція S6 (Кульжинського)':<30} | {s6_val:.3f}  <-- (Формула: a / (g+h))")
    print("-" * 90)

    if hamming_dist == s6_val:
        print(f"\033[1mРЕЗУЛЬТАТ: УСПІХ! {hamming_dist} == {s6_val:.0f}\033[0m")
        print("Пояснення: При a=4 та Hamming=2, формула S6 = 4/2 = 2.")
    else:
        print("РЕЗУЛЬТАТ: Рівність не досягнута.")

    print("=" * 90 + "\n")
if __name__ == "__main__":
    main()