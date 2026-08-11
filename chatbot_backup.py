from datetime import datetime
import random
import string

print("=" * 50)
print("🤖 SMART AI ASSISTANT")
print("=" * 50)

name = input("Enter your name: ")
print(f"\nHello, {name}! 👋")

while True:

    print("\n========== MENU ==========")
    print("1. Greeting")
    print("2. Date & Time")
    print("3. About AI")
    print("4. Calculator")
    print("5. Joke")
    print("6. Password Generator")
    print("7. Motivational Quote")
    print("8. Help")
    print("9. Exit")

    choice = input("\nChoose an option (1-9): ")

    # 1. Greeting
    if choice == "1":
        print(f"\nBot: Nice to meet you, {name}! 😊")
        print("Have a wonderful day! 🌸")

    # 2. Date & Time
    elif choice == "2":
        now = datetime.now()
        print("\nCurrent Date:", now.strftime("%d-%m-%Y"))
        print("Current Time:", now.strftime("%I:%M %p"))

    # 3. About AI
    elif choice == "3":
        print("\n===== About Artificial Intelligence =====")
        print("Artificial Intelligence (AI) enables computers")
        print("to perform tasks that normally require human intelligence.")
        print("Examples include learning, problem-solving and decision-making.")

    # 4. Calculator
    elif choice == "4":
        print("\n===== Calculator =====")

        num1 = float(input("Enter first number: "))
        op = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if op == "+":
            print("Result:", num1 + num2)

        elif op == "-":
            print("Result:", num1 - num2)

        elif op == "*":
            print("Result:", num1 * num2)

        elif op == "/":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("❌ Cannot divide by zero.")

        else:
            print("❌ Invalid operator.")

    # 5. Joke
    elif choice == "5":
        print("\n😂 Joke of the Day")
        print("Why do programmers prefer dark mode?")
        print("Because light attracts bugs! 🐛😂")

    # 6. Password Generator
    elif choice == "6":
        print("\n===== Password Generator =====")

        length = int(input("Enter password length: "))

        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = ""

        for i in range(length):
            password += random.choice(characters)

        print("\n✅ Generated Password:", password)

    # 7. Motivational Quote
    elif choice == "7":
        print("\n===== 💪 Motivational Quote =====")

        quotes = [
            "Believe in yourself. You are capable of great things! 🌟",
            "Success comes from consistency, not perfection. 🚀",
            "Don't stop until you are proud of yourself. 💪",
            "Every day is a new opportunity to learn and grow. 📚",
            "Your only limit is your mindset. 🔥"
        ]

        print("\n💡", random.choice(quotes))
        input("\nPress Enter to return to the main menu...")

    # 8. Help
    elif choice == "8":
        print("\n===== Help Menu =====")
        print("1 → Greeting")
        print("2 → Date & Time")
        print("3 → About AI")
        print("4 → Calculator")
        print("5 → Joke")
        print("6 → Password Generator")
        print("7 → Motivational Quote")
        print("8 → Help")
        print("9 → Exit")

    # 9. Exit
    elif choice == "9":
        print(f"\n👋 Goodbye, {name}! Have a great day.")
        break

    # Invalid choice
    else:
        print("\n❌ Invalid choice!")
        print("Please enter a number between 1 and 9.")