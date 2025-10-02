def get_area_of_triangle(base, height):
    return 0.5 * base * height
def get_area_of_rectangle(length, width):
    return length * width
def main():
    choice = input().strip().lower()
    a = float(input())
    b = float(input())
    if choice == "triangle":
        print(get_area_of_triangle(a, b))
    elif choice == "rectangle":
        print(get_area_of_rectangle(a, b))
main()