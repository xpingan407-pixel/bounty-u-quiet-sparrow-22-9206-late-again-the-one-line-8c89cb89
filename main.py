import os

# Create /output directory if it doesn't exist
os.makedirs("/output", exist_ok=True)  # sandbox root

# Write the exact text into /output/entry.txt
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("The bus was on time. I was the thing running late. I stood at the wrong stop for eleven minutes, believing in myself.")