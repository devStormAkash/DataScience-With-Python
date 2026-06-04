import re

def clean_and_dashify(text):
    # Remove all non-alphanumeric characters except spaces
    cleaned = re.sub(r'[^A-Za-z0-9 ]+', '', text)
    
    # Split into words and join with '-'
    result = '-'.join(cleaned.split())
    return result

# 🌟 Test Examples
examples = [
    "Hello, World! Welcome to #Python_101.",
    "Clean-this_text--NOW!!",
    "2025 is *your* year to shine 💥🔥",
    "   Spaces     everywhere   and $$$ symbols   ",
    "C++ > Java?? Maybe... but Python wins!"
]

for i, ex in enumerate(examples, 1):
    print(f"Example {i}:")
    print("Original :", ex)
    print("Modified :", clean_and_dashify(ex))
    print("-" * 40)
