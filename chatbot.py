from datetime import datetime
import random
import string
from calculator import calculator
from jokes import get_joke
from datetime_utils import get_date_time
from ai_info import show_ai_info
from greeting import greet_user
from password_generator import generate_password

print("=" * 50)
print("🤖 SMART AI ASSISTANT")
print("=" * 50)

name = input("Enter your name: ")
print(f"\nHello, {name}! 👋")

while True:
   print("\n" + "-" * 55)
   print("📋 MAIN MENU".center(55))
   print("-" * 55)

   print("1️⃣  Greeting")
   print("2️⃣  Date & Time")
   print("3️⃣  About AI")
   print("4️⃣  Calculator")
   print("5️⃣  Joke")
   print("6️⃣  Password Generator")
   print("7️⃣  Motivational Quote")
   print("8️⃣  Help")
   print("9️⃣  Exit")

   choice = input("👉 Enter your choice (1-9):") 

  # 1. Greeting 
   if choice == "1":
       greet_user(name)

  # 2. Date & Time
   elif choice == "2":
        get_date_time()

   # 3. About AI
   elif choice == "3":
            show_ai_info()

   # 4. Calculator
   elif choice == "4":
            calculator()

    # 5. Joke
   elif choice == "5":
        print("\n😂 Joke of the Day")
        print(get_joke())

    # 6. Password Generator
   elif choice == "6":
         print("\n===== 🔐 Password Generator =====")

         try:
             length = int(input("Enter password length: "))

             if length < 4:
                print("❌ Password must be at least 4 characters long.")
             else:
                  password = generate_password(length)
                  print("\n✅ Generated Password:", password)

         except ValueError:
             print("❌ Please enter a valid number.")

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
        print("\n" + "=" *45)
        print("🆘 HELP & ASSISTANCE")
        print("=" *45)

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

        print("\n💡 Tip:")
        print("Enter the number of the option you want to use.")

        print("\n✨ Enjoy using Smart AI Assistant!")

        input("\nPress Enter to return to the main menu...")

    # 9. Exit
   elif choice == "9":
        print(f"\n👋 Goodbye, {name}! Have a great day.")
        break

    # Invalid choice
   else:
        print("\n❌ Invalid choice!")
        print("Please enter a number between 1 and 9.")
        