import sympy as sp

def optimize_function():
    x = sp.symbols('x')

    print("Calculus Optimization Program")
    print("Enter a function in terms of x.")
    print("Example: x**2 - 4*x + 3")
    print("Example: -x**2 + 6*x + 10")
    print()

    user_input = input("f(x) = ")

    try:
        f = sp.sympify(user_input)

        first_derivative = sp.diff(f, x)
        second_derivative = sp.diff(first_derivative, x)

        critical_points = sp.solve(first_derivative, x)

        print("\nFunction:")
        print("f(x) =", f)

        print("\nFirst derivative:")
        print("f'(x) =", first_derivative)

        print("\nSecond derivative:")
        print("f''(x) =", second_derivative)

        print("\nCritical points:")

        if not critical_points:
            print("No critical points found.")
            return

        for point in critical_points:
            y_value = f.subs(x, point)
            second_value = second_derivative.subs(x, point)

            print(f"\nx = {point}")
            print(f"f({point}) = {y_value}")

            if second_value > 0:
                print("Classification: Local minimum")
            elif second_value < 0:
                print("Classification: Local maximum")
            else:
                print("Classification: Inconclusive")

    except Exception as e:
        print("Invalid input.")
        print("Error:", e)


optimize_function()