# library for week 2 question assessment


class Q2_8_1:
    @staticmethod
    def pizza_order():

        # question_in is immutable as it doesnt need to be changed
        # and should be kept secure
        question_out = []
        question_in = tuple(
            [
                "restaurant location: ",
                "pizza type: ",
                "crust type: ",
                "pizza size: ",
                "pizza quantity: ",
                "extras: ",
                "delivery date: ",
                "delivery time: ",
                "delivery address: ",
                "name for delivery: ",
                "contact number: ",
                "confirm total price: ",
                "credit card number: ",
                "confirm pizza delivery: ",
            ]
        )
        # for loop to collect responses, "a" as a variable is used in local functions
        # as it is dropped following the loop
        for question in question_in:
            print(question)
            a = input()
            question_out.append(a)

        # this function is called at the end of parent function
        def order_confirmation():
            confirmation_prompt = print("please confirm your order: ")
            a = 0
            for question in question_in:
                print(question + question_out[a])
                a = +1
            print(question_out)
            a = input()
            if a != str("yes"):
                print(confirmation_prompt)
                a = input()
                if a != str("yes"):
                    # function returns a loop if response isnt yes or no
                    return order_confirmation()
            else:
                print("Order is confirmed")

        order_confirmation()

        return
