import cmath  # To handle complex numbers


def solve_quadratic(a, b, c):
    # Calculate the discriminant
    discriminant = cmath.sqrt(b ** 2 - 4 * a * c)

    # Calculate the two solutions
    root1 = (-b + discriminant) / (2 * a)
    root2 = (-b - discriminant) / (2 * a)

    return (root1, root2)


def main():
    # Get coefficients from the user
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))

    # Check if 'a' is zero to avoid division by zero in the quadratic formula
    if a == 0:
        print("Coefficient 'a' cannot be zero in a quadratic equation.")
        return

    # Solve the quadratic equation
    roots = solve_quadratic(a, b, c)

    # Print the roots
    print(f"The roots of the equation are: {roots[0]} and {roots[1]}")


# Run the main function
if __name__ == "__main__":
    main()
