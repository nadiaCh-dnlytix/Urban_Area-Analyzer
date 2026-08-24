import os
from cluster_predictor import predict_user_area


# ============================================================
# Clear Screen
# ============================================================

def clear_screen():
    """
    Clear the terminal screen.
    Works on Windows, Linux, and macOS.
    """

    os.system("cls" if os.name == "nt" else "clear")


# ============================================================
# Display Header
# ============================================================

def display_header():
    """
    Display the application header.
    """

    print("=" * 60)
    print("\t\t    URBAN AREA ANALYZER")
    print("=" * 60)


# ============================================================
# Display Menu
# ============================================================

def display_menu():
    """
    Display the main menu options.
    """
    print("\t\t\tMAIN MENU")
    print("-" * 60)

    print("1. Predict Urban Area Category")
    print("2. Exit")

    print("-" * 60)


# ============================================================
# Get Menu Choice
# ============================================================

def get_menu_choice():
    """
    Get and validate the user's menu choice.
    """

    while True:

        try:
            choice = int(input("\nEnter your choice (1-2): "))

            if choice in (1, 2):
                return choice

            print("\nInvalid choice. Please enter 1 or 2.")

        except ValueError:
            print("\nInvalid input. Please enter a number.")


# ============================================================
# Predict Urban Area
# ============================================================

def run_prediction():
    """
    Run the complete urban-area prediction process.
    """
    clear_screen()

    print("-" * 60)
    print("\t\tUrban Area Information Form")
    print("-" * 60)

    # Get user input and prediction
    user_data, cluster, category = predict_user_area()

    # --------------------------------------------------------
    # Display Result
    # --------------------------------------------------------

    print("\n")
    print("=" * 60)
    print("                 PREDICTION RESULT")
    print("=" * 60)

    print(f"\nPredicted Cluster : {cluster}")
    print(f"Urban Category    : {category}")

    print("\n" + "=" * 60)

    input("\nPress Enter to return to the main menu...")


# ============================================================
# Main Function
# ============================================================

def main():

    while True:

        clear_screen()

        display_header()

        display_menu()

        choice = get_menu_choice()

        # ----------------------------------------------------
        # Option 1: Prediction
        # ----------------------------------------------------

        if choice == 1:

            run_prediction()

        # ----------------------------------------------------
        # Option 2: Exit
        # ----------------------------------------------------

        elif choice == 2:

            clear_screen()

            print("=" * 60)
            print("        THANK YOU FOR USING URBAN AREA ANALYZER")
            print("=" * 60)

            print("\nExiting the application...")
            print("Goodbye!")

            break


# ============================================================
# Program Entry Point
# ============================================================

if __name__ == "__main__":
    main()