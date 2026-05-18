import sympy as sp

x, y = sp.symbols('x y')

def optimize_func():
    print("Welcome To The Calculus Optimization Program!")
    print("Use x and y as variables.")
    print()
    print("Example fence problem:")
    print("Objective: x*y")
    print("Constraint: 2*x + y - 100")
    print("This means 2x + y = 100")
    print()

    objective_input = input("Enter objective function to optimize:\nA(x,y) = ")
    constraint_input = input("Enter constraint equation set equal to 0\n(For example, move the total amount of fence over to the other side of the equation to set it equal to 0):\nConstraint = ")

    try:
        objective = sp.sympify(objective_input)
        constraint = sp.sympify(constraint_input)

        # Solve constraint for y
        solved_y = sp.solve(constraint, y)

        if not solved_y:
            print("Could not solve constraint for y.")
            return

        y_expr = solved_y[0]

        # Substitute y into objective
        one_variable_objective = objective.subs(y, y_expr)

        # Find derivative
        derivative = sp.diff(one_variable_objective, x)

        # Find critical points
        critical_points = sp.solve(derivative, x)

        print("\nConstraint solved for y:")
        print("y =", y_expr)

        print("\nObjective in one variable:")
        print("A(x) =", one_variable_objective)

        print("\nDerivative:")
        print("A'(x) =", derivative)

        if not critical_points:
            print("No critical points found.")
            return

        for point in critical_points:
            y_value = y_expr.subs(x, point)
            max_or_min_value = objective.subs({x: point, y: y_value})

            second_derivative = sp.diff(derivative, x)
            second_value = second_derivative.subs(x, point)

            print("\nCritical point:")
            print("x =", point)
            print("y =", y_value)
            print("Optimized value =", max_or_min_value)

            if second_value < 0:
                print("This is a maximum.")
            elif second_value > 0:
                print("This is a minimum.")
            else:
                print("Second derivative test is inconclusive.")

    except Exception as e:
        print("Error:", e)


optimize_func()