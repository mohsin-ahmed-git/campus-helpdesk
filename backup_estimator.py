import math


def ask_positive(prompt, whole=False):
    """Keep asking until the user types a number greater than zero."""
    while True:
        try:
            value = int(input(prompt)) if whole else float(input(prompt))
        except ValueError:
            print("Please enter a whole number." if whole else "Please enter a number.")
            continue
        if value > 0 and math.isfinite(value):
            return value
        print("The value must be greater than zero.")


count = ask_positive("Number of files: ", whole=True)
total_mb = 0
for number in range(1, count + 1):
    total_mb += ask_positive(f"Size of file {number} in MB: ")

storage_gb = ask_positive("Available storage in GB: ")
speed_mbps = ask_positive("Speed in Mbps: ")
copies = ask_positive("Number of backup copies: ", whole=True)

needed_mb = total_mb * copies
storage_mb = storage_gb * 1024
seconds = needed_mb * 8 / speed_mbps

print(f"\nSize of one copy: {total_mb:.2f} MB")
print(f"Total for {copies} copies: {needed_mb:.2f} MB")
print(f"Estimated time: {seconds:.2f} seconds")

if needed_mb > storage_mb:
    print("The backup does NOT fit.")
elif needed_mb > 0.8 * storage_mb:
    print("The backup fits. Warning: it uses more than 80% of the free space.")
else:
    print("The backup fits.")
