def wall_sqft(length, width, height):
    return 2 * length * height + 2 * width * height

def ceiling_sqft(length, width):
    return length * width

answer = input("Continue? (Yes/No): ")
while answer.lower() == "yes":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    height = float(input("Enter height: "))
    walls = wall_sqft(length, width, height)
    gallons_walls = walls / 50
    print(f"Wall gallons: {gallons_walls:.2f}")
    ceil = ceiling_sqft(length, width)
    gallons_ceil = ceil / 50
    print(f"Ceiling gallons: {gallons_ceil:.2f}")
    answer = input("Continue? (Yes/No): ")
