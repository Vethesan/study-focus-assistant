import time
from datetime import datetime

LOG_FILE = "session_log.txt"


def break_task_into_steps(task: str):
    words = task.lower()
    steps = []

    if "study" in words or "exam" in words:
        steps = [
            "1. Pick one topic/chapter only (avoid trying to do everything).",
            "2. Study for 25 minutes with no distractions.",
            "3. Do 3 practice questions.",
            "4. Check mistakes and write what confused you.",
            "5. Repeat one more round."
        ]
    elif "assignment" in words or "project" in words:
        steps = [
            "1. Write the exact goal in one sentence.",
            "2. Break it into 3 small tasks.",
            "3. Start with the easiest task for momentum.",
            "4. Work for 25 minutes.",
            "5. Review progress and plan the next block."
        ]
    else:
        steps = [
            "1. Define the task clearly.",
            "2. Break it into 3 small steps.",
            "3. Do the first step for 25 minutes.",
            "4. Take a short break.",
            "5. Repeat until done."
        ]

    return steps


def start_timer(minutes: int):
    seconds = minutes * 60
    print(f"\nStarting a {minutes}-minute focus session...")
    while seconds > 0:
        mins = seconds // 60
        secs = seconds % 60
        print(f"\rTime left: {mins:02d}:{secs:02d}", end="")
        time.sleep(1)
        seconds -= 1
    print("\nSession complete. Nice work.\n")


def log_session(task: str, minutes: int):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | Task: {task} | Minutes: {minutes}\n")


def main():
    print("=== Study Focus Assistant ===")
    task = input("What are you working on today? ").strip()

    if not task:
        print("Task cannot be empty.")
        return

    print("\nSuggested steps:")
    for step in break_task_into_steps(task):
        print(step)

    try:
        minutes = int(input("\nHow many minutes do you want to focus? (e.g. 25): ").strip())
        if minutes <= 0:
            print("Please enter a positive number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    start = input("Start timer now? (y/n): ").strip().lower()
    if start == "y":
        start_timer(minutes)
        log_session(task, minutes)
        print(f"Session saved to {LOG_FILE}")
    else:
        print("Timer not started. You can still come back and run it.")


if __name__ == "__main__":
    main()