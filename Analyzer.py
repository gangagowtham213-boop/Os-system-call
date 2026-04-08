import subprocess
import re

def run_strace():
    print("Running program with system call tracing...\n")
    subprocess.run("strace -o trace.txt ./program", shell=True)

def analyze_trace():
    calls = {}

    with open("trace.txt", "r") as file:
        for line in file:
            match = re.match(r"(\w+)\(", line)
            if match:
                call = match.group(1)
                calls[call] = calls.get(call, 0) + 1

    print("\n=== System Call Analysis Result ===\n")
    for call, count in sorted(calls.items()):
        print(f"{call:15} : {count}")

if __name__ == "__main__":
    run_strace()
    analyze_trace()
