balance = 2000
airtime_balance = 0
data_balance = 0
borrowed_airtime = 0
max_borrow = 1000
borrowed_data = 0
max_data_borrow = 1020
ussd_code = "*556#"

ussd = input("Enter USSD code: ")

if ussd == ussd_code:
    print("Welcome to Blockfuse Mobile Services")
    while True:
        print("\n=== MOBILE SERVICE MENU ===")
        print("1. Buy Airtime")
        print("2. Buy Data")
        print("3. Borrow Airtime")
        print("4. Borrow Data")
        print("5. Check Balance")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            amount = int(input("Enter amount to buy: "))
            if amount <= balance:
                airtime_balance += amount
                balance -= amount
                print(f"Airtime purchased successfully. Your new airtime balance is: {airtime_balance}")
            else:
                print("Insufficient balance.")

        elif choice == "2":
            print("\nData Plans:")
            print("1. 1GB - 400")
            print("2. 2GB - 700")
            print("3. 5GB - 1500")
            data_choice = input("Choose a data plan (1-3): ")

            if data_choice == "1":
                if balance >= 400:
                    data_balance += 1024
                    balance -= 400
                    print(f"1GB purchased successfully. New data balance: {data_balance} MB")
                else:
                    print("Insufficient balance.")
            elif data_choice == "2":
                if balance >= 700:
                    data_balance += 2048
                    balance -= 700
                    print(f"2GB purchased successfully. New data balance: {data_balance} MB")
                else:
                    print("Insufficient balance.")
            elif data_choice == "3":
                if balance >= 1500:
                    data_balance += 5120
                    balance -= 1500
                    print(f"5GB purchased successfully. New data balance: {data_balance} MB")
                else:
                    print("Insufficient balance.")
            else:
                print("Invalid data plan selection.")

        elif choice == "3":
            amount = int(input("Enter amount to borrow: "))
            if amount + borrowed_airtime <= max_borrow:
                borrowed_airtime += amount
                print(f"Airtime borrowed successfully. You need to repay {amount}. Your borrowed airtime balance is: {borrowed_airtime}")
            else:
                print(f"You are not eligible to borrow more than {max_borrow} in total for now.")

        elif choice == "4":
            amount = int(input("Enter data amount to borrow (in MB): "))
            if amount + borrowed_data <= max_data_borrow:
                borrowed_data += amount
                print(f"Data borrowed successfully. You need to repay {amount} MB. Your borrowed data balance is: {borrowed_data} MB")
            else:
                print(f"You can only borrow up to {max_data_borrow} MB of data.")

        elif choice == "5":
            print("\n=== BALANCE DETAILS ===")
            print(f"Main balance: {balance}")
            print(f"Airtime balance: {airtime_balance}")
            print(f"Data balance: {data_balance} MB")
            print(f"Borrowed airtime: {borrowed_airtime}")
            print(f"Borrowed data: {borrowed_data} MB")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid option. Please choose a valid option.")

else:
    print("Invalid USSD code")
