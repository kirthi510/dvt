import pandas as pd

# Load Excel file
file_path = "messages.xlsx"

df = pd.read_excel(file_path, header=None)

binary_bytes = []

for _, row in df.iterrows():
    bits = "".join(str(int(x)) for x in row[:8])
    value = int(bits, 2)
    binary_bytes.append(value)

# Save as binary file
with open("messages.bin", "wb") as f:
    f.write(bytes(binary_bytes))

print("✅ messages.bin generated successfully!")
