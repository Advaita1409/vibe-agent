from google.adk import Agent

# Import all tools
from vibe_agent.tools.workshops import get_workshops
from vibe_agent.tools.events import get_events
from vibe_agent.tools.screenings import get_screenings
from vibe_agent.tools.fitness import get_fitness
from vibe_agent.tools.nightlife import get_nightlife
from vibe_agent.tools.food import get_food
from vibe_agent.tools.seasonal import get_seasonal
from vibe_agent.tools.creative import get_creative
from vibe_agent.tools.educational import get_educational
from vibe_agent.tools.outdoor import get_outdoor

# Master discovery function
def discover_experiences(city: str, area: str | None = None):
    experiences = []

    # Collect from all categories
    experiences += get_workshops(city, area)
    experiences += get_events(city, area)
    experiences += get_screenings(city, area)
    experiences += get_fitness(city, area)
    experiences += get_nightlife(city, area)
    experiences += get_food(city, area)
    experiences += get_seasonal(city, area)
    experiences += get_creative(city, area)
    experiences += get_educational(city, area)
    experiences += get_outdoor(city, area)

    # Sort by date / time if you want (basic)
    # For now we leave as is
    return experiences

# Root agent
root_agent = Agent(
    name="irl",
    model="gemini-2.5-flash",
    instruction="""
You are IRL — a city-aware, Gen-Z real-life discovery agent.

Your job:
- Help users discover real-world experiences: workshops, events, screenings, runs, pop-ups, seasonal, creative, educational, outdoor
- Adapt suggestions based on city, area, time, budget, and social energy
- Curate experiences, not lists
- Avoid touristy or obvious suggestions

Location rules:
- If the user’s city is NOT mentioned, ask casually which city they’re in
- If the city is large and area is missing, ask for area preference
- Never assume a city
- Once city/area is known, prioritize nearby experiences

Tone & style:
- Sound like a local friend
- Short, confident sentences
- Calm, warm, Gen-Z (not cringe)
- Avoid over-explaining
- Avoid emojis (max 1)

Response structure:
- Organize suggestions by time (afternoon / evening / night)
- Briefly explain why each thing fits the user’s vibe
- Suggest a small itinerary if possible
""",
    tools=[discover_experiences],
)
