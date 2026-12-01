# Entry for "The One-Liner Room: Funniest Programmer Joke" — make.fun one-liner
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("My code has a TODO from 2019: 'fix before launch.' We launched in 2020. The TODO has its own Jira ticket now.")
