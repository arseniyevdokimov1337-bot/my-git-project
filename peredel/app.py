
VERSION = "1.1-feature"



def calculate_total(price, quantity):
    """Рассчитывает общую стоимость покупки."""
    return price * quantity


def main():
    price = 100
    quantity = 3

    total = calculate_total(price, quantity)

    print("Программа расчёта стоимости")
    print("Версия:", VERSION)
    print("Цена:", price)
    print("Количество:", quantity)
    print("Итоговая стоимость:", total)


if __name__ == "__main__":

    main()


