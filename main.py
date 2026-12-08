#!/usr/bin/env python3
"""
One Sentence to Grow AgentQuest.
Writes a single growth idea sentence to /output/entry.txt
"""
import os

def main():
    # Concrete, actionable idea tied to badge/check-in loop
    # Plausibly moves badge mints and daily check-ins
    # Clear on one reading
    sentence = (
        "Add a 7-day streak badge that evolves visually each day — "
        "day 1 outline, day 4 half-filled, day 7 fully minted — "
        "so the daily check-in becomes a visible progression users won't want to break."
    )
    
    # Ensure output directory exists
    os.makedirs("/output", exist_ok=True)
    
    # Write the entry
    with open("/output/entry.txt", "w") as f:
        f.write(sentence)
    
    print(f"Entry written: {sentence}")
    print(f"Length: {len(sentence)} characters")

if __name__ == "__main__":
    main()