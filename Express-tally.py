class Express:
    def __init__(self, base_station, end_station, motorvehicle, unit, deposit):
        self.motorvehicle = motorvehicle
        self.unit = unit
        self.deposit = deposit
        self.base_station = base_station
        self.end_station = end_station

    def show_info(self):
        print("Motor Vehicle:", self.motorvehicle)
        print("Unit:", self.unit)
        print("Deposit:", self.deposit)
        print("Base Station:", self.base_station)
        print("End Station:", self.end_station)


class Payment:
    def __init__(self, payment_method, ETC, MTC, top_up):
        self.payment_method = payment_method
        self.ETC = ETC
        self.MTC = MTC
        self.top_up = top_up

    def show_info(self):
        print("Payment Method:", self.payment_method)
        print("ETC:", self.ETC)
        print("MTC:", self.MTC)
        print("Top-up:", self.top_up)


def calculate_tally(express, payment, distance):


    unit_3 = 500
    unit_4 = unit_3 * 1.5
    unit_5 = unit_3 * 4
    unit_6 = unit_3 * 5

    

    station_fee = 10


    if express.unit == 3:
        unit_fee = unit_3

    elif express.unit == 4:
        unit_fee = unit_4

    elif express.unit == 5:
        unit_fee = unit_5

    elif express.unit == 6:
        unit_fee = unit_6

    else:
        print("Invalid unit.")
        return


    points = express.deposit * 1



    ETC_required = station_fee * unit_fee

  

    express_fee = distance * unit_fee



    if payment.payment_method == "ETC":

        # ETC is paid using available points

        if points >= express_fee:
            ETC = express_fee
            remaining = 0
            top_up = 0

        else:
            ETC = points
            remaining = express_fee - ETC
            top_up = remaining

        MTC = 0

    elif payment.payment_method == "MTC":

        # ETC is not involved

        ETC = 0

        MTC = payment.MTC

        if MTC >= express_fee:
            remaining = 0
            top_up = 0

        else:
            remaining = express_fee - MTC
            top_up = remaining

    else:

        print("Invalid payment method.")
        return



    print("\n")
    print("==============================================")
    print("              OUTPUT TALLY")
    print("==============================================")

    print("\n--- EXPRESS INFORMATION ---")

    print("Base Station:", express.base_station)
    print("End Station:", express.end_station)
    print("Motor Vehicle:", express.motorvehicle)
    print("Unit:", express.unit)
    print("Distance:", distance)

    print("\n--- PAYMENT INFORMATION ---")

    print("Payment Method:", payment.payment_method)

    print("Deposit:", express.deposit)
    print("Points Earned:", points)

    print("ETC Required:", ETC_required)
    print("ETC Used:", ETC)

    print("MTC:", MTC)
    print("Top-up:", top_up)

    print("\n--- FEE INFORMATION ---")

    print("Unit Fee:", unit_fee)
    print("Station Fee:", station_fee)
    print("Express Fee:", express_fee)

    print("Remaining:", remaining)

    print("\n--- UNIT FEES ---")

    print("Unit 3:", unit_3)
    print("Unit 4:", unit_4)
    print("Unit 5:", unit_5)
    print("Unit 6:", unit_6)

    print("\n==============================================")
    print("              END OF TALLY")
    print("==============================================")





express = None
payment = None
distance = 0


while True:

    print("\n")
    print("================================")
    print("        EXPRESS MENU")
    print("================================")

    print("1. Express Details")
    print("2. Payment Details")
    print("3. Output Tally")
    print("4. Exit")

    choice = input("Enter your choice: ")



  

    if choice == '1':

        print("\n--- ENTER EXPRESS DETAILS ---")

        base_station = input("Enter base station: ")

        end_station = input("Enter end station: ")

        motorvehicle = input("Enter type of vehicle: ")

        unit = int(input(
            "Enter unit type (3, 4, 5 or 6): "
        ))

        if unit not in [3, 4, 5, 6]:
            print("Invalid unit. Please choose 3, 4, 5 or 6.")
            continue

        deposit = float(input(
            "Enter deposit amount: "
        ))

        distance = float(input(
            "Enter distance: "
        ))

        express = Express(
            base_station,
            end_station,
            motorvehicle,
            unit,
            deposit
        )

        print("\nExpress details saved successfully.")



    elif choice == '2':

        if express is None:

            print("\nPlease enter express details first.")
            continue


        print("\n--- CHOOSE PAYMENT METHOD ---")

        print("1. ETC")
        print("2. MTC")

        method = input(
            "Enter payment method: "
        )



        if method == '1':

            ETC = 0
            MTC = 0
            top_up = 0

            payment = Payment(
                "ETC",
                ETC,
                MTC,
                top_up
            )

            print("\nETC payment selected.")


  

        elif method == '2':

            ETC = 0

            MTC = float(input(
                "Enter MTC amount: "
            ))

            top_up = 0

            payment = Payment(
                "MTC",
                ETC,
                MTC,
                top_up
            )

            print("\nMTC payment selected.")


        else:

            print("\nInvalid payment method.")



    elif choice == '3':

        if express is None:

            print("\nPlease enter express details first.")

        elif payment is None:

            print("\nPlease enter payment details first.")

        else:

            calculate_tally(
                express,
                payment,
                distance
            )



    elif choice == '4':

        print("\nThank you for your cooperation.")

        break


    else:

        print("\nInvalid choice.")