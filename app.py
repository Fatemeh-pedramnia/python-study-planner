"""Beginner-friendly study planner."""

TOPICS = {
    "python": [
        "Setup, print(), and variables",
        "Strings, numbers, and user input",
        "Conditions with if, elif, and else",
        "Loops with for and while",
        "Lists and dictionaries",
        "Functions and reusable code",
        "Files, errors, and a small final project",
    ],
    "ai": [
        "What AI is and where it is used",
        "Prompt-writing fundamentals",
        "Evaluating AI answers",
        "Python basics for AI",
        "Working with structured data",
        "AI safety and responsible use",
        "Build and review a small AI workflow",
    ],
}


def get_positive_number(message, number_type=float):
    while True:
        try:
            value = number_type(input(message))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a number greater than zero.")


def select_topics(goal):
    goal_lower = goal.lower()
    if "python" in goal_lower:
        return TOPICS["python"]
    if "ai" in goal_lower or "artificial intelligence" in goal_lower:
        return TOPICS["ai"]
    return [
        "Understand the goal and collect resources",
        "Learn the basic concepts",
        "Practice the most important skill",
        "Complete a small exercise",
        "Review mistakes and questions",
        "Apply the skill to a real task",
        "Review progress and plan the next step",
    ]


def build_plan(goal, days, hours_per_day):
    topics = select_topics(goal)
    plan = []
    for day in range(1, days + 1):
        topic = topics[(day - 1) % len(topics)]
        if day % 3 == 1:
            activity = "Learn and take notes"
        elif day % 3 == 2:
            activity = "Practice with a small exercise"
        else:
            activity = "Review and explain what you learned"
        plan.append(
            f"Day {day}: {topic}\n"
            f"  Time: {hours_per_day:g} hour(s)\n"
            f"  Activity: {activity}"
        )
    return plan


def main():
    print("\nPython Study Planner")
    print("--------------------")

    goal = input("What do you want to learn? ").strip()
    while not goal:
        print("Please enter a learning goal.")
        goal = input("What do you want to learn? ").strip()

    days = get_positive_number("How many days do you have? ", int)
    hours = get_positive_number("How many hours can you study each day? ")

    print(f"\nYour {days}-day plan for: {goal}\n")
    for item in build_plan(goal, days, hours):
        print(item)
        print()

    print(f"Total planned study time: {days * hours:g} hours")


if __name__ == "__main__":
    main()
