# ============================================================
# CodeToAGI — Episode 6: Loops (for & while)
# GitHub : https://github.com/CodeToAGI/python-course
# ============================================================
# Try the challenge yourself FIRST before looking at this!
# Challenge: Build a Countdown Timer
# ============================================================

# Part 1: Times Table Generator (shown in video)
def times_table():
    num = int(input("Enter a number for the times table: "))
    print(f"\n  Times Table for {num}\n  " + "-"*22)
    for i in range(1, 11):
        result = num * i
        print(f"  {num} x {i:2d} = {result}")
    print()

# Part 2: Countdown Timer (your challenge!)
def countdown_timer():
    n = int(input("Enter starting number for countdown: "))
    print()
    while n > 0:
        print(f"  {n}...")
        n -= 1
    print("  Blast off!\n")

# Run both projects
if __name__ == "__main__":
    print("\n" + "="*44)
    print("  CodeToAGI - Episode 6 Projects")
    print("  Loops: for & while")
    print("="*44)
    print("\n[Project 1] Times Table Generator")
    times_table()
    print("[Project 2] Countdown Timer")
    countdown_timer()
