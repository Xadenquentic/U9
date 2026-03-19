"""mod9.py

Demonstrations for module tasks:
1) Clearing the screen with os.system('cls')
2) Using time.sleep()
3) Waiting for a key press (without Enter) using msvcrt.getwch()
4) Using a custom color module (mycolors) to change console colors
5) A colorful demo combining the above

Run the script and choose options from the menu.
"""

#UPPGIFTER
1. #Gör ett valfritt program som suddar skärmen med os.system(‘cls’) vid flera tillfällen. Du kan även uppdatera ett gammalt program
2. #Använd sleep()-kommandot i valfritt projekt och spara som nytt filnamn sleep() används när du vill att programmet väntar innan det fortsätter
3. #Gör ett välkomstprogram som väntar på en knapptryckning (utan ENTER) innan det avslutas getwch()
4. #Gör en modul som ändrar färg (kolla projekt här på CR)
5. #Skapa ett färgstarkt program som använder färg samt något mer du lärt dig (se colors.txt nedan)
6. #Uppdatera gärna något annat gammalt program med getwch() och färger!
7. #ÖVERKURS: Skapa en egen modul och importera till ett program

import os
import time
import sys

try:
	import msvcrt  
except Exception:
	msvcrt = None

from mycolors import set_color, reset, available_codes


def clear_screen(times: int = 3, delay: float = 0.5):
	"""Demonstrate clearing the screen multiple times or its broken D:"""
	for i in range(1, times + 1):
		print(f'Frame {i} - showing text for {delay} seconds...')
		time.sleep(delay)
		
		os.system('cls')


def sleep_demo(seconds: int = 5):
	"""Show a countdown using time.sleep."""
	print(f"Starting a {seconds}-second countdown")
	for i in range(seconds, 0, -1):
		print(i)
		time.sleep(1)
	print("Done!")


def getwch_demo():
	"""Wait for a single keypress without ENTER using msvcrt.getwch()."""
	if msvcrt is None:
		print("msvcrt module is not available on this platform.")
		return

	print("Press any key (no Enter needed) to continue...")
	ch = msvcrt.getwch()
	# getwch returns a string (possibly a single-character unicode)
	print(f"You pressed: {repr(ch)} (ord: {ord(ch) if ch else 'N/A'})")


def color_module_demo():
	"""Use the custom mycolors module to cycle a few console colors."""
	codes = ['1F', '2F', '4F', '6F', '0E']
	print("Cycling a few color schemes. If your console supports it, colors will change.")
	for code in codes:
		print(f"Setting color {code} -> {available_codes().get(code[1].upper(), '')}")
		try:
			set_color(code)
		except Exception as ex:
			print("Failed to set color:", ex)
		print("This text shows the new color for 0.8s")
		time.sleep(0.8)
	reset()
	print("Reset to default.")


def colorful_program():
	"""A small colorful animation that uses clear, sleep, colors and waits for a key.

	Combines tasks 1-6 into one short demo.
	"""
	if msvcrt is None:
		print("msvcrt not available; the program will run without the final key-wait.")

	frames = [
		("1F", " Welcome to the colorful demo "),
		("2F", " Enjoy the colors "),
		("4F", " Press a key to exit anytime "),
	]

	for code, text in frames:
		set_color(code)
		os.system('cls')
		print(text.center(60, '='))
		time.sleep(1)

	reset()
	os.system('cls')
	print("Demo finished.")
	if msvcrt:
		print("Press any key to return to the menu...")
		msvcrt.getwch()


def mattias_1(a,b):
	print("collateral")
	collateral = b*a
	#color 
 
def main_menu():
	while True:
		reset()
		print("\n--- mod9.py - Module demos ---")
		print("1) Clear screen demo (os.system('cls'))")
		print("2) Sleep (time.sleep) demo")
		print("3) Wait for key (msvcrt.getwch)")
		print("4) Color module demo (mycolors)")
		print("5) Colorful program (combined)")
		print("q) Quit")
		choice = input("Choose an option: ").strip().lower()
		if choice == '1':
			clear_screen()
		elif choice == '2':
			sleep_demo()
		elif choice == '3':
			getwch_demo()
		elif choice == '4':
			color_module_demo()
		elif choice == '5':
			colorful_program()
		elif choice == 'q':
			print("Goodbye!")
			break
		else:
			print("Unknown option")
   
   


if __name__ == '__main__':
	try:
		main_menu()
	except KeyboardInterrupt:
		reset()
		print("\nInterrupted. Reset console color and exiting.")

# lägg till att det visar tid!