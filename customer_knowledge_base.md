# 📁 AeroVista Airlines – Customer Knowledge Base Structure

```
airline_customer_knowledge_base/
│
├── about_airline/
│   ├── airline_overview.md         # Full company introduction, mission, tagline, overview of services, ticket classes, baggage, hotels, loyalty program, airport/check-in
│   ├── contact_us.md               # Customer support contact information
│   └── terms_and_conditions.md     # Legal terms, policies, and rules
│
├── flights/
│   ├── flight_services.md          # Overview of flight types: Direct, Connect, Flex
│
├── flights_data/
│   ├── routes.csv                  # Origin, destination, flight_number, flight_type
│   ├── schedules.csv               # Flight number, departure, arrival, days_of_week
│   └── fares.csv                   # Flight number, class, price_USD
│
├── hotels_and_packages/
│   ├── hotel_services.md           # Overview of hotels, travel packages, and bundled services
│
├── hotels_data/
│   ├── hotels.csv                  # Hotel name, city, category (Standard/Premium), partner type
│   ├── packages.csv                # Package name, included services, eligible hotels
│   └── rates.csv                   # Hotel name, room type, price_per_night_USD
│
├── loyalty_program/
│   ├── loyalty_program_overview.md # Overview of VistaMiles program, tiers, earning and redemption rules
│   └── members.csv                 # Simulated member IDs, tier, points balance (for query examples)
│
├── check_in_and_airport_services/
│   ├── airport_services.md         # Check-in options, lounge access, special assistance
│   └── airport_services.csv        # Structured data for check-in, lounge eligibility, priority boarding
│
├── customer_support/
│   ├── faqs.csv                    # Frequently asked questions and answers
│   ├── manage_booking.csv          # Sample booking IDs and modification rules
│   ├── complaints_and_feedback.csv # Sample complaint types and resolutions
│   └── lost_and_found.csv          # Sample lost items, tracking info, and resolution
│
├── offers_and_promotions/
│   ├── offers.csv                  # Current seasonal discounts, partner deals, loyalty offers
│
└── travel_information/
    ├── travel_rules.csv            # Visa requirements, health advisories, prohibited items


```