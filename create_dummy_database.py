import os
import csv
import random


BASE = "airline_customer_knowledge_base"

# -----------------------------
# Helpers
# -----------------------------
def mkdir(path):
    os.makedirs(path, exist_ok=True)

def write_md(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

def md(title, sections):
    text = f"# {title}\n\n"
    for h, c in sections.items():
        text += f"## {h}\n\n{c.strip()}\n\n"
    return text

# -----------------------------
# Folder structure
# -----------------------------
folders = [
    "about_airline",
    "flights",
    "flights_data",
    "hotels_and_packages",
    "hotels_data",
    "loyalty_program",
    "check_in_and_airport_services",
    "customer_support",
    "offers_and_promotions",
    "travel_information",
]

for f in folders:
    mkdir(f"{BASE}/{f}")

# =====================================================
# ABOUT AIRLINE (MD)
# =====================================================
write_md(
    f"{BASE}/about_airline/airline_overview.md",
    md(
        "AeroVista Airlines – Company Overview",
        {
            "Company Introduction": """
AeroVista Airlines is an international passenger airline serving travelers across
Europe, the Middle East, Africa, and Asia. The airline focuses on reliability,
transparency, and customer comfort, offering clearly defined services for leisure,
business, and family travel.

AeroVista positions itself as a customer-first airline, ensuring that passengers
understand their options before booking and throughout their journey.
""",
            "Mission and Tagline": """
Mission: To connect people and cultures through safe, flexible, and accessible
air travel.

Tagline: See the world from a better view.

The mission reflects AeroVista’s commitment to service clarity, fairness, and
global accessibility.
""",
            "Services Overview": """
AeroVista provides flight services, ticket classes, baggage options, hotel
partnerships, loyalty rewards, and airport services.

Each service is designed to meet specific traveler needs, from budget-conscious
passengers to premium travelers seeking maximum comfort and flexibility.
""",
            "Customer Responsibilities": """
Passengers are responsible for holding valid travel documents, complying with
visa regulations, and arriving at the airport within recommended check-in times.

Failure to meet travel requirements may result in denied boarding.
""",
            "Limitations and Disclaimers": """
All services are subject to availability, operational constraints, and local
regulations. Schedules and prices may change without notice due to external
factors such as weather or regulatory restrictions.
""",
        },
    ),
)

write_md(
    f"{BASE}/about_airline/contact_us.md",
    md(
        "Contact AeroVista Airlines",
        {
            "Customer Support Channels": """
Customers can reach AeroVista through phone support, email assistance, online
chat, and airport service desks.

Support is available for booking inquiries, flight changes, baggage issues, and
special assistance requests.
""",
            "Response Times": """
Response times vary depending on inquiry type and volume. Urgent travel issues
are prioritized, particularly on the day of departure.
""",
        },
    ),
)

write_md(
    f"{BASE}/about_airline/terms_and_conditions.md",
    md(
        "Terms and Conditions",
        {
            "Ticket Rules": """
Ticket conditions depend on fare type and class. Some tickets allow free changes,
while others may involve change or cancellation fees.
""",
            "Baggage Policies": """
Baggage allowances vary by route and ticket class. Excess baggage fees apply when
limits are exceeded.
""",
            "Refunds and Liability": """
Refund eligibility depends on fare rules. AeroVista’s liability is limited under
international aviation conventions.
""",
        },
    ),
)

# =====================================================
# FLIGHTS (MD)
# =====================================================
write_md(
    f"{BASE}/flights/flight_services.md",
    md(
        "Flight Services",
        {
            "Direct Flights": """
Direct Flights operate without layovers and are designed for passengers who
prioritize speed and convenience. These flights typically serve major city pairs.
""",
            "Connect Flights": """
Connect Flights include one or more layovers, allowing AeroVista to offer broader
destination coverage. They are often more cost-effective.
""",
            "Flex Flights": """
Flex Flights allow passengers to modify travel dates or times with reduced fees
or full flexibility, depending on fare conditions.
""",
            "Operational Considerations": """
Flight schedules may change due to weather, air traffic control, or operational
needs. Passengers are notified of major changes.
""",
        },
    ),
)

# =====================================================
# FLIGHTS DATA (CSV – realistic & large)
# =====================================================
cities = ["Cairo", "London", "Paris", "Dubai", "Rome", "Berlin", "Madrid", "Istanbul"]
classes = ["Economy", "Economy Plus", "Business", "First"]
flight_types = ["Direct", "Connect", "Flex"]

routes, schedules, fares = [], [], []

for i in range(1, 251):
    origin = random.choice(cities)
    destination = random.choice([c for c in cities if c != origin])
    flight_number = f"AV{i:04d}"
    routes.append([origin, destination, flight_number, random.choice(flight_types)])
    schedules.append([flight_number, "08:00", "12:30", "Mon,Wed,Fri"])
    for cls in classes:
        fares.append([flight_number, cls, random.randint(180, 2400)])

write_csv(f"{BASE}/flights_data/routes.csv",
          ["origin", "destination", "flight_number", "flight_type"], routes)

write_csv(f"{BASE}/flights_data/schedules.csv",
          ["flight_number", "departure", "arrival", "days_of_week"], schedules)

write_csv(f"{BASE}/flights_data/fares.csv",
          ["flight_number", "class", "price_USD"], fares)

# =====================================================
# HOTELS (MD + CSV)
# =====================================================
write_md(
    f"{BASE}/hotels_and_packages/hotel_services.md",
    md(
        "Hotels and Travel Packages",
        {
            "Hotel Partnerships": """
AeroVista partners with selected hotels worldwide, offering Standard and Premium
categories based on service level and amenities.
""",
            "Travel Packages": """
Packages combine flights, hotels, and optional services such as airport transfers
or priority support.
""",
            "Booking Rules": """
Hotel bookings follow partner policies. Changes or cancellations may involve fees
depending on rate type.
""",
        },
    ),
)

hotels, rates = [], []
for i in range(1, 151):
    hotel = f"Vista Hotel {i}"
    city = random.choice(cities)
    category = random.choice(["Standard", "Premium"])
    hotels.append([hotel, city, category, "Partner"])
    rates.append([hotel, "Standard Room", random.randint(90, 320)])
    rates.append([hotel, "Deluxe Room", random.randint(180, 650)])

packages = [
    ["VistaSaver", "Flight + Hotel", "Standard partner hotels"],
    ["VistaComfort", "Flight + Hotel + Transfer", "Premium partner hotels"],
]

write_csv(f"{BASE}/hotels_data/hotels.csv",
          ["hotel_name", "city", "category", "partner_type"], hotels)

write_csv(f"{BASE}/hotels_data/packages.csv",
          ["package_name", "included_services", "eligible_hotels"], packages)

write_csv(f"{BASE}/hotels_data/rates.csv",
          ["hotel_name", "room_type", "price_per_night_USD"], rates)

# =====================================================
# LOYALTY PROGRAM
# =====================================================
write_md(
    f"{BASE}/loyalty_program/loyalty_program_overview.md",
    md(
        "VistaMiles Loyalty Program",
        {
            "Program Overview": """
VistaMiles rewards members with points earned on flights, hotels, and promotions.
Membership is free and open to all customers.
""",
            "Membership Tiers": """
Tiers include Blue, Silver, Gold, and Platinum. Higher tiers receive additional
benefits such as bonus points and priority services.
""",
            "Earning and Redemption": """
Points can be redeemed for flights, upgrades, baggage, and other services.
Redemption availability may vary.
""",
        },
    ),
)

arabic_names = ["Ahmed", "Mohamed", "Omar", "Youssef", "Ali", "Hassan"]
tiers = ["Blue", "Silver", "Gold", "Platinum"]

members = [
    [f"VM{i:05d}", random.choice(arabic_names), random.choice(tiers), random.randint(0, 300000)]
    for i in range(1, 251)
]

write_csv(f"{BASE}/loyalty_program/members.csv",
          ["member_id", "name", "tier", "points_balance"], members)

# =====================================================
# AIRPORT SERVICES
# =====================================================
write_md(
    f"{BASE}/check_in_and_airport_services/airport_services.md",
    md(
        "Airport and Check-in Services",
        {
            "Check-in Options": """
Passengers may check in online, via mobile app, or at airport counters.
""",
            "Lounge Access": """
Lounge access is available for eligible ticket classes and loyalty tiers.
""",
            "Special Assistance": """
Assistance is provided for passengers with reduced mobility or medical needs.
""",
        },
    ),
)

write_csv(
    f"{BASE}/check_in_and_airport_services/airport_services.csv",
    ["ticket_class", "check_in", "lounge_access", "priority_boarding"],
    [
        ["Economy", "Online", "No", "No"],
        ["Business", "Online + Counter", "Yes", "Yes"],
        ["First", "All Options", "Premium Lounge", "Fast Track"],
    ],
)

# =====================================================
# CUSTOMER SUPPORT (CSV)
# =====================================================
write_csv(
    f"{BASE}/customer_support/faqs.csv",
    ["question", "answer"],
    [
        ["How can I change my flight?", "Changes depend on fare rules."],
        ["What baggage is included?", "Depends on ticket class."],
    ] * 60,
)

write_csv(
    f"{BASE}/customer_support/manage_booking.csv",
    ["booking_id", "change_allowed", "change_fee_USD"],
    [[f"BK{i:05d}", random.choice(["Yes", "No"]), random.randint(0, 250)] for i in range(1, 151)],
)

write_csv(
    f"{BASE}/customer_support/complaints_and_feedback.csv",
    ["complaint_type", "resolution"],
    [
        ["Delay", "Apology and voucher"],
        ["Baggage", "Investigation and compensation review"],
    ] * 60,
)

write_csv(
    f"{BASE}/customer_support/lost_and_found.csv",
    ["item_type", "airport", "status"],
    [
        ["Suitcase", "London", "Recovered"],
        ["Backpack", "Paris", "Pending"],
    ] * 60,
)

# =====================================================
# OFFERS & TRAVEL RULES
# =====================================================
offers_rows = []

seasons = ["Winter", "Spring", "Summer", "Autumn"]
offer_types = ["Seasonal Discount", "Loyalty Bonus", "Partner Deal", "Flash Sale"]
routes = ["Domestic", "Regional", "International"]
cabins = ["Economy", "Premium Economy", "Business", "First"]
tiers = ["Basic", "Silver", "Gold", "Platinum"]

for season in seasons:
    for offer_type in offer_types:
        for route in routes:
            for cabin in cabins:
                for tier in tiers:
                    offers_rows.append([
                        f"{season} {offer_type}",
                        f"{random.choice([10,15,20,25,30])}% off {cabin} class on {route} routes for {tier} members",
                        f"{season} travel period"
                    ])

write_csv(
    f"{BASE}/offers_and_promotions/offers.csv",
    ["offer_name", "description", "validity"],
    offers_rows[:250]   # limit size but keep richness
)

travel_rows = []

countries = [
    "UK", "France", "Germany", "Italy", "Spain", "Turkey", "UAE",
    "Saudi Arabia", "Qatar", "Thailand", "Malaysia", "Japan",
    "China", "South Korea", "India", "South Africa", "Morocco"
]

visa_types = [
    "Visa Free",
    "Visa on Arrival",
    "E-Visa required",
    "Embassy visa required"
]

health_rules = [
    "No special vaccinations required",
    "Routine vaccinations recommended",
    "Yellow fever vaccination required"
]

prohibited_items = [
    "Weapons",
    "Drugs",
    "Explosives",
    "Liquids over airline limits",
    "Counterfeit goods"
]

for country in countries:
    for visa in visa_types:
        travel_rows.append([
            country,
            visa,
            random.choice(health_rules),
            ", ".join(random.sample(prohibited_items, 2))
        ])

write_csv(
    f"{BASE}/travel_information/travel_rules.csv",
    ["country", "visa_requirement", "health_advisory", "prohibited_items"],
    travel_rows
)




print("✅ FULL AeroVista Airlines Knowledge Base generated successfully.")
