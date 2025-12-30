from google.adk import run_agent
from vibe_agent.agent import root_agent

def choose_from_list(prompt, options):
    print(prompt)
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    while True:
        choice = input("Enter the number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Invalid choice, try again.")

def main():
    print("Welcome to IRL — your Gen-Z city discovery agent!\n")

    CITIES = ["Bangalore", "Mumbai"]
    AREAS = {
        "Bangalore": ["Indiranagar", "Koramangala", "Cubbon Park", "MG Road", "Nandi Hills", "Ulsoor", "Whitefield"],
        "Mumbai": ["Bandra", "Juhu", "Versova"]
    }

    city = choose_from_list("Which city are you in?", CITIES)

    city_areas = AREAS.get(city, [])
    if city_areas:
        area_choice = input("Do you want to pick an area? (y/n) ").strip().lower()
        if area_choice == "y":
            area = choose_from_list("Pick an area:", city_areas)
        else:
            area = None
    else:
        area = None

    budget_input = input("Rough budget (optional, leave blank if none): ").strip()
    budget = int(budget_input) if budget_input.isdigit() else None

    vibe = input("Any specific vibe you want? (e.g., creative, low-key, social): ").strip()
    day = input("Which day are you planning for? ").strip()
    time_of_day = input("Preferred time? (afternoon/evening/night, optional): ").strip() or None

    user_query = f"{day} in {city}"
    if area:
        user_query += f", area {area}"
    if budget:
        user_query += f", budget {budget}"
    if vibe:
        user_query += f", vibe {vibe}"
    if time_of_day:
        user_query += f", time {time_of_day}"

    print("\nIRL is curating your experiences...\n")

    response = run_agent(root_agent, user_query)
    print(response)

if __name__ == "__main__":
    main()
