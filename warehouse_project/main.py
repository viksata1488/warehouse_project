from models import Product, Warehouse

warehouse = Warehouse()

while True:
    print("\n===== СКЛАДОВА НАЛИЧНОСТ =====")
    print("1. Добави продукт")
    print("2. Покажи всички продукти")
    print("3. Добави количество")
    print("4. Премахни количество")
    print("5. Промени цена")
    print("6. Изтрий продукт")
    print("7. Търси продукт")
    print("8. Продукти с ниска наличност")
    print("9. Изход")

    choice = input("Изберете опция: ")

    if choice == "1":
        product_id = input("Въведете ID: ")
        name = input("Въведете име: ")
        quantity = int(input("Въведете количество: "))
        price = float(input("Въведете цена: "))

        product = Product(product_id, name, quantity, price)
        warehouse.add_product(product)

        print("Продуктът е добавен успешно!")

    elif choice == "2":
        warehouse.show_all_products()

    elif choice == "3":
        product_id = input("Въведете ID на продукта: ")
        product = warehouse.find_product(product_id)

        if product:
            amount = int(input("Количество за добавяне: "))
            product.add_quantity(amount)
            print("Количеството е обновено.")
        else:
            print("Продуктът не е намерен.")

    elif choice == "4":
        product_id = input("Въведете ID на продукта: ")
        product = warehouse.find_product(product_id)

        if product:
            amount = int(input("Количество за премахване: "))

            if product.remove_quantity(amount):
                print("Количеството е намалено.")
            else:
                print("Недостатъчна наличност.")
        else:
            print("Продуктът не е намерен.")

    elif choice == "5":
        product_id = input("Въведете ID на продукта: ")
        product = warehouse.find_product(product_id)

        if product:
            new_price = float(input("Нова цена: "))
            product.update_price(new_price)
            print("Цената е обновена.")
        else:
            print("Продуктът не е намерен.")

    elif choice == "6":
        product_id = input("Въведете ID на продукта: ")

        if warehouse.delete_product(product_id):
            print("Продуктът е изтрит.")
        else:
            print("Продуктът не е намерен.")

    elif choice == "7":
        product_id = input("Въведете ID за търсене: ")
        product = warehouse.find_product(product_id)

        if product:
            print(product.show_info())
        else:
            print("Продуктът не е намерен.")

    elif choice == "8":
        low_products = warehouse.low_stock_products()

        if low_products:
            print("\nПродукти с ниска наличност:")
            for product in low_products:
                print(product.show_info())
        else:
            print("Няма продукти с ниска наличност.")

    elif choice == "9":
        print("Програмата приключи.")
        break

    else:
        print("Невалиден избор.")
