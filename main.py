import os
from portpeek import network, usb, system, storage


def clear():
    os.system("clear")


def banner():
    print("""

1111111100000011111100001111111100001111111111001111111100001111111111001111111111001100000011
1100000011001100000011001100000011000000110000001100000011001100000000001100000000001100001100
1100000011001100000011001100000011000000110000001100000011001100000000001100000000001100110000
1111111100001100000011001111111100000000110000001111111100001111111100001111111100001111000000
1100000000001100000011001100110000000000110000001100000000001100000000001100000000001100110000
1100000000001100000011001100001100000000110000001100000000001100000000001100000000001100001100
1100000000000011111100001100000011000000110000001100000000001111111111001111111111001100000011

                                NETWORK & USB INSPECTOR
    """)


def menu():
    while True:
        clear()
        banner()

        print("  [1] Network Inspector")
        print("  [2] USB Inspector")
        print("  [3] System Information")
        print("  [4] Storage Inspector")
        print("  [5] Exit")

        choice = input("\n  PortPeek > ")

        if choice == "1":
            network.inspect()
        elif choice == "2":
            usb.inspect()
        elif choice == "3":
            system.inspect()
        elif choice == "4":
            storage.inspect()
        elif choice == "5":
            print("\n  Goodbye!")
            break
        else:
            input("\n  Invalid option. Press Enter...")


if __name__ == "__main__":
    menu()
