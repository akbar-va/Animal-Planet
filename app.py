from flask import Flask, abort, jsonify, render_template, request

app = Flask(__name__)

ANIMALS = [
    {
        "slug": "african-lion",
        "name": "African Lion",
        "scientific_name": "Panthera leo",
        "category": "Mammals",
        "habitat": "Savanna & Grasslands",
        "diet": "Carnivore",
        "conservation_status": "Vulnerable",
        "lifespan": "10–14 years (wild)",
        "image": "images/lion.svg",
        "summary": (
            "Known as the king of the savanna, the African lion is the only truly "
            "social cat species, living in structured prides across sub-Saharan Africa."
        ),
        "facts": [
            "A lion's roar can be heard from up to 8 kilometers (5 miles) away.",
            "Lionesses do the majority of hunting for the pride, often working in coordinated groups.",
            "Lions spend 16 to 20 hours a day resting to conserve energy for hunting.",
        ],
    },
    {
        "slug": "bengal-tiger",
        "name": "Bengal Tiger",
        "scientific_name": "Panthera tigris tigris",
        "category": "Mammals",
        "habitat": "Tropical & Mangrove Forests",
        "diet": "Carnivore",
        "conservation_status": "Endangered",
        "lifespan": "8–10 years (wild)",
        "image": "images/tiger.svg",
        "summary": (
            "The Bengal tiger is a powerful solitary apex predator native to the "
            "Indian subcontinent, famous for its distinctive dark stripes on a vibrant orange coat."
        ),
        "facts": [
            "No two tigers have the exact same stripe pattern—each coat is as unique as a fingerprint.",
            "Unlike most cats, Bengal tigers are strong swimmers and enjoy cooling off in rivers.",
            "A single tiger can leap over 9 meters (30 feet) in one bound.",
        ],
    },
    {
        "slug": "african-elephant",
        "name": "African Bush Elephant",
        "scientific_name": "Loxodonta africana",
        "category": "Mammals",
        "habitat": "Savanna, Bush & Woodlands",
        "diet": "Herbivore",
        "conservation_status": "Endangered",
        "lifespan": "60–70 years",
        "image": "images/elephant.svg",
        "summary": (
            "The largest land mammal on Earth, the African bush elephant shapes entire "
            "ecosystems by dispersing seeds and carving paths through dense vegetation."
        ),
        "facts": [
            "An elephant's trunk contains over 40,000 muscles and can lift up to 350 kg.",
            "Elephants communicate across kilometers using low-frequency infrasound rumbles.",
            "Herds are matriarchal, led by the oldest and most experienced female.",
        ],
    },
    {
        "slug": "giant-panda",
        "name": "Giant Panda",
        "scientific_name": "Ailuropoda melanoleuca",
        "category": "Mammals",
        "habitat": "Temperate Bamboo Forests",
        "diet": "Herbivore (99% Bamboo)",
        "conservation_status": "Vulnerable",
        "lifespan": "20 years (wild)",
        "image": "images/panda.svg",
        "summary": (
            "Native to the misty mountain bamboo forests of central China, the giant panda "
            "is a global symbol of wildlife conservation."
        ),
        "facts": [
            "Giant pandas spend up to 12 hours a day eating—consuming 12 to 38 kg of bamboo daily.",
            "They have an elongated wrist bone that acts like an opposable thumb for gripping stalks.",
            "Newborn panda cubs are tiny, weighing only about 100 grams at birth.",
        ],
    },
    {
        "slug": "bald-eagle",
        "name": "Bald Eagle",
        "scientific_name": "Haliaeetus leucocephalus",
        "category": "Birds",
        "habitat": "Coasts, Rivers & Mountain Lakes",
        "diet": "Carnivore (Fish & Waterfowl)",
        "conservation_status": "Least Concern",
        "lifespan": "20–30 years",
        "image": "images/eagle.svg",
        "summary": (
            "A majestic sea eagle native to North America, the bald eagle is renowned "
            "for its snowy-white head, sharp eyesight, and soaring mastery over open waters."
        ),
        "facts": [
            "Bald eagles can spot a fish from more than a mile away while soaring.",
            "They build the largest tree nests of any North American bird, sometimes over 2.5 meters wide.",
            "Their wingspan can reach up to 2.3 meters (7.5 feet).",
        ],
    },
    {
        "slug": "bottlenose-dolphin",
        "name": "Bottlenose Dolphin",
        "scientific_name": "Tursiops truncatus",
        "category": "Marine",
        "habitat": "Temperate & Tropical Oceans",
        "diet": "Carnivore (Fish & Squid)",
        "conservation_status": "Least Concern",
        "lifespan": "40–60 years",
        "image": "images/dolphin.svg",
        "summary": (
            "Highly intelligent and social marine mammals, bottlenose dolphins travel "
            "in pods and navigate the oceans using sophisticated echolocation."
        ),
        "facts": [
            "Each dolphin develops a unique 'signature whistle' that functions like a personal name.",
            "They sleep with one half of their brain at a time so they can keep swimming and breathing.",
            "Dolphins can leap up to 6 meters (20 feet) out of the water.",
        ],
    },
]


def filter_animals(category: str = "", query: str = "") -> list[dict]:
    """Return animals matching the optional category and search query."""
    results = ANIMALS
    if category and category.lower() != "all":
        results = [a for a in results if a["category"].lower() == category.lower()]
    if query:
        q = query.strip().lower()
        results = [
            a
            for a in results
            if q in a["name"].lower()
            or q in a["scientific_name"].lower()
            or q in a["habitat"].lower()
            or q in a["summary"].lower()
        ]
    return results


@app.route("/")
def index():
    category = request.args.get("category", "All")
    query = request.args.get("q", "")
    categories = ["All", "Mammals", "Birds", "Marine"]
    animals = filter_animals(category=category, query=query)
    return render_template(
        "index.html",
        animals=animals,
        categories=categories,
        active_category=category,
        search_query=query,
    )


@app.route("/animal/<slug>")
def animal_detail(slug: str):
    animal = next((a for a in ANIMALS if a["slug"] == slug), None)
    if animal is None:
        abort(404)
    related = [a for a in ANIMALS if a["slug"] != slug][:3]
    return render_template("detail.html", animal=animal, related=related)


@app.route("/api/animals")
def api_animals():
    category = request.args.get("category", "")
    query = request.args.get("q", "")
    return jsonify(filter_animals(category=category, query=query))


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
