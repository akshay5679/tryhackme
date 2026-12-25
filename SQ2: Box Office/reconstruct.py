import re
from pathlib import Path

# Read the extracted hidden data
hidden = Path("free.bin").read_bytes()

# Find the 128-character ELF header
match = re.search(
    rb"7f454c46[0-9a-fA-F]{120}",
    hidden
)

if not match:
    raise ValueError("ELF header not found")

# Convert hexadecimal text into binary bytes
header = bytes.fromhex(match.group().decode())

# Read the original video
video = bytearray(
    Path("challenge.mp4").read_bytes()
)

# Replace the first 64 bytes
video[:64] = header

# Save the reconstructed executable
Path("yeti.elf").write_bytes(video)

print("ELF reconstructed successfully")

