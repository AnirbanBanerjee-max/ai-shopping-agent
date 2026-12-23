"""Seed script to populate shop.db with ~50 grocery products and reviews."""

from pathlib import Path
from db import DB_PATH, get_connection, init_db

# Each product tuple:
# (name, category, price, rating, is_organic, is_dairy_free, description, reviews)
# reviews is a list of (rating, text) tuples (3 to 5 reviews per product).
PRODUCTS: list[tuple[str, str, float, float, int, int, str, list[tuple[float, str]]]] = [
    # --- HONEY (10 products) ---
    (
        "Wildflower Organic Honey",
        "honey",
        14.99,
        4.7,
        1,
        1,
        "Raw unfiltered organic wildflower honey with floral notes.",
        [
            (5.0, "Super fresh and naturally sweet, great in tea."),
            (4.5, "Smooth texture and nice floral aroma."),
            (4.6, "Best everyday organic honey under $15."),
        ],
    ),
    (
        "Clover Blossom Organic Honey",
        "honey",
        12.49,
        4.6,
        1,
        1,
        "Light and mild organic clover honey, great for baking and toast.",
        [
            (4.8, "Mild taste that kids love on pancakes."),
            (4.5, "Good value for certified organic honey."),
            (4.5, "Pours easily and never tastes artificial."),
        ],
    ),
    (
        "Mountain Raw Organic Honey",
        "honey",
        18.50,
        4.8,
        1,
        1,
        "Thick, raw organic honey harvested from high-altitude meadows.",
        [
            (5.0, "Rich flavor and thick consistency."),
            (4.7, "Worth every penny, tastes pure."),
            (4.7, "My go-to honey for morning lemon water."),
            (4.8, "Arrived well packaged and tastes amazing."),
        ],
    ),
    (
        "New Zealand Manuka Honey UMF 10+",
        "honey",
        34.99,
        4.9,
        1,
        1,
        "Authentic Manuka honey from New Zealand with rich earthy flavor.",
        [
            (5.0, "Helps soothe my throat during winter."),
            (5.0, "Thick, creamy, and unmistakably real Manuka."),
            (4.8, "Pricey but a little spoonful goes a long way."),
            (4.9, "Great quality, authentic UMF 10+ taste."),
            (4.8, "Love taking a teaspoon every morning."),
        ],
    ),
    (
        "Acacia Golden Honey",
        "honey",
        16.00,
        4.4,
        0,
        1,
        "Clear, slow-crystallizing acacia honey with a delicate finish.",
        [
            (4.5, "Stays liquid for months."),
            (4.2, "Very light flavor, good for coffee."),
            (4.5, "Nice squeeze bottle and clean taste."),
        ],
    ),
    (
        "Buckwheat Dark Honey",
        "honey",
        15.99,
        4.3,
        1,
        1,
        "Bold, molasses-like organic buckwheat honey rich in antioxidants.",
        [
            (4.5, "Strong, malty flavor—great for glazes."),
            (4.0, "A bit intense for tea, but awesome in oatmeal."),
            (4.4, "Deep dark color and very rich."),
        ],
    ),
    (
        "Orange Blossom Honey",
        "honey",
        13.99,
        4.5,
        0,
        1,
        "Sweet citrus-kissed honey from sunny orange groves.",
        [
            (4.6, "Subtle citrus aroma, delicious on yogurt."),
            (4.4, "Sweet and bright."),
            (4.5, "Pairs wonderfully with cheese."),
        ],
    ),
    (
        "Lavender Infused Honey",
        "honey",
        19.99,
        4.2,
        0,
        1,
        "Artisanal honey infused with culinary lavender buds.",
        [
            (4.0, "Nice floral twist, though strong."),
            (4.5, "Lovely in chamomile tea."),
            (4.1, "Unique giftable jar."),
        ],
    ),
    (
        "Everyday Pure Bear Honey",
        "honey",
        8.99,
        4.1,
        0,
        1,
        "Classic golden honey in an easy-squeeze bear bottle.",
        [
            (4.0, "Affordable and convenient."),
            (4.2, "Standard sweet honey for daily use."),
            (4.1, "No mess cap works well."),
        ],
    ),
    (
        "Eucalyptus Forest Honey",
        "honey",
        21.50,
        4.6,
        1,
        1,
        "Herbal, slightly mentholated organic eucalyptus honey.",
        [
            (4.7, "Great when you have a cold."),
            (4.5, "Earthy and not overly sweet."),
            (4.6, "Interesting herbal finish."),
        ],
    ),

    # --- COFFEE (10 products) ---
    (
        "Ethiopian Yirgacheffe Whole Bean",
        "coffee",
        16.99,
        4.9,
        1,
        1,
        "Single-origin light roast with blueberry and jasmine notes.",
        [
            (5.0, "Incredible berry aroma when ground fresh."),
            (4.9, "Best pour-over coffee I have bought this year."),
            (4.8, "Bright, clean, and zero bitterness."),
        ],
    ),
    (
        "Colombian Supremo Medium Roast",
        "coffee",
        14.50,
        4.8,
        1,
        1,
        "Balanced medium roast with caramel and nutty chocolate notes.",
        [
            (4.9, "Smooth daily drinker for drip or French press."),
            (4.7, "Rich body and pleasant sweetness."),
            (4.8, "Freshly roasted and smells amazing."),
        ],
    ),
    (
        "Sumatra Mandheling Dark Roast",
        "coffee",
        15.49,
        4.6,
        1,
        1,
        "Full-bodied dark roast with earthy cocoa and spice.",
        [
            (4.7, "Bold and low acidity, great for espresso."),
            (4.5, "Deep chocolatey finish."),
            (4.6, "Wakes me right up."),
        ],
    ),
    (
        "French Vanilla Ground Coffee",
        "coffee",
        10.99,
        4.1,
        0,
        1,
        "Medium roast ground coffee flavored with creamy vanilla.",
        [
            (4.0, "Nice vanilla scent in the morning."),
            (4.2, "A bit light, but tastes good with oat milk."),
            (4.1, "Good budget flavored coffee."),
        ],
    ),
    (
        "House Blend Decaf",
        "coffee",
        13.99,
        4.4,
        1,
        1,
        "Swiss Water processed organic decaf with smooth cocoa notes.",
        [
            (4.5, "Tastes just like regular coffee."),
            (4.3, "Great for evening cups."),
            (4.4, "No chemical aftertaste."),
        ],
    ),
    (
        "Italian Espresso Roast",
        "coffee",
        17.50,
        4.7,
        0,
        1,
        "Dark, velvety roast crafted for rich crema and lattes.",
        [
            (4.8, "Pulls thick crema every time."),
            (4.6, "Strong and smooth."),
            (4.7, "Great in a moka pot too."),
        ],
    ),
    (
        "Cold Brew Coarse Grind",
        "coffee",
        13.49,
        4.5,
        0,
        1,
        "Coarsely ground blend designed for smooth 16-hour cold brew.",
        [
            (4.6, "Makes super smooth iced coffee."),
            (4.4, "Easy to strain, low acidity."),
            (4.5, "Saved me from buying cafe cold brew."),
        ],
    ),
    (
        "Hazelnut Cream Roast",
        "coffee",
        11.49,
        3.9,
        0,
        1,
        "Light-medium roast with toasted hazelnut flavor.",
        [
            (3.8, "Aroma is stronger than the taste."),
            (4.0, "Decent for an afternoon cup."),
            (3.9, "Okay if you like sweet-smelling coffee."),
        ],
    ),
    (
        "Guatemala Antigua Organic",
        "coffee",
        18.00,
        4.8,
        1,
        1,
        "Volcanic-soil grown organic beans with spiced chocolate notes.",
        [
            (4.9, "Complex and velvety."),
            (4.7, "Super consistent roast."),
            (4.8, "My favorite weekend coffee."),
        ],
    ),
    (
        "Instant Classic Roast Jar",
        "coffee",
        7.99,
        3.7,
        0,
        1,
        "Quick-dissolving instant coffee for camping or busy mornings.",
        [
            (3.5, "Convenient when traveling."),
            (3.9, "Not gourmet, but does the job."),
            (3.7, "Good price for emergencies."),
        ],
    ),

    # --- SNACKS (10 products) ---
    (
        "Organic Sea Salt Popcorn",
        "snacks",
        4.99,
        4.7,
        1,
        1,
        "Lightly popped organic corn with coconut oil and sea salt.",
        [
            (4.8, "Crispy, airy, and not greasy."),
            (4.6, "Whole family finished the bag in one movie."),
            (4.7, "Simple clean ingredients."),
        ],
    ),
    (
        "Organic Roasted Chickpeas",
        "snacks",
        5.49,
        4.5,
        1,
        1,
        "Crunchy organic chickpeas seasoned with smoked paprika.",
        [
            (4.6, "Great high-protein crunch."),
            (4.4, "Nice smoky spice, not too hot."),
            (4.5, "Healthy alternative to chips."),
        ],
    ),
    (
        "Organic Apple Cinnamon Chips",
        "snacks",
        6.99,
        4.6,
        1,
        1,
        "Baked organic apple slices dusted with Ceylon cinnamon.",
        [
            (4.7, "Naturally sweet and super crispy."),
            (4.5, "Great lunchbox snack."),
            (4.6, "Tastes like apple pie without the guilt."),
        ],
    ),
    (
        "Organic Dark Chocolate Almonds",
        "snacks",
        8.99,
        4.8,
        1,
        1,
        "Roasted organic almonds coated in 70% dark chocolate.",
        [
            (4.9, "Rich chocolate and crunchy almonds."),
            (4.7, "Not too sweet, perfect afternoon treat."),
            (4.8, "Hard to stop eating these."),
        ],
    ),
    (
        "Kettle Cooked Jalapeno Chips",
        "snacks",
        3.99,
        4.3,
        0,
        1,
        "Thick-cut kettle potato chips with a spicy jalapeno kick.",
        [
            (4.4, "Nice crunch and real heat."),
            (4.2, "A bit salty, but tasty."),
            (4.3, "Great with sandwiches."),
        ],
    ),
    (
        "Trail Mix Berry & Nut",
        "snacks",
        7.49,
        4.4,
        0,
        1,
        "Cashews, almonds, cranberries, and pumpkin seeds.",
        [
            (4.5, "Good balance of sweet and savory."),
            (4.3, "Fresh nuts, not stale."),
            (4.4, "Handy for hikes."),
        ],
    ),
    (
        "Cheddar Cheese Crackers",
        "snacks",
        4.29,
        4.0,
        0,
        0,
        "Baked bite-sized crackers made with real cheddar cheese.",
        [
            (4.1, "Kids love them."),
            (3.9, "Classic cheesy snack."),
            (4.0, "Crispy and light."),
        ],
    ),
    (
        "Organic Coconut Date Bites",
        "snacks",
        9.49,
        4.6,
        1,
        1,
        "Chewy energy bites made from organic dates, coconut, and cacao.",
        [
            (4.7, "Great pre-workout energy."),
            (4.5, "Tastes like a healthy brownie."),
            (4.6, "No added sugar, love it."),
        ],
    ),
    (
        "Pretzel Twists Family Bag",
        "snacks",
        3.49,
        4.1,
        0,
        1,
        "Classic salted crunchy pretzel twists.",
        [
            (4.0, "Always fresh and crunchy."),
            (4.2, "Great with hummus."),
            (4.1, "Good value bag."),
        ],
    ),
    (
        "Seaweed Sesame Crisps",
        "snacks",
        4.49,
        4.2,
        1,
        1,
        "Thin roasted organic seaweed sheets with toasted sesame.",
        [
            (4.3, "Savory umami crunch."),
            (4.1, "Light and low calorie."),
            (4.2, "Nice sesame flavor."),
        ],
    ),

    # --- COOKING OIL (10 products) ---
    (
        "Extra Virgin Olive Oil Cold Pressed",
        "cooking oil",
        18.99,
        4.8,
        1,
        1,
        "First cold-pressed organic olive oil with peppery finish.",
        [
            (4.9, "Amazing on salads and dipping bread."),
            (4.7, "Fresh grassy aroma."),
            (4.8, "High quality dark glass bottle."),
        ],
    ),
    (
        "Refined Avocado Oil High Heat",
        "cooking oil",
        15.99,
        4.7,
        0,
        1,
        "Neutral-tasting avocado oil with a 500F smoke point.",
        [
            (4.8, "Zero smoke when searing steaks."),
            (4.6, "Clean, neutral flavor."),
            (4.7, "My everyday cooking oil now."),
        ],
    ),
    (
        "Organic Virgin Coconut Oil",
        "cooking oil",
        11.99,
        4.6,
        1,
        1,
        "Unrefined organic coconut oil with natural tropical aroma.",
        [
            (4.7, "Great for baking and stir-fries."),
            (4.5, "Smooth texture and smells fresh."),
            (4.6, "Good size jar for the price."),
        ],
    ),
    (
        "Toasted Sesame Oil",
        "cooking oil",
        8.49,
        4.7,
        0,
        1,
        "Rich aromatic toasted sesame oil for Asian dishes.",
        [
            (4.8, "A few drops transform fried rice."),
            (4.6, "Nutty and authentic."),
            (4.7, "Always keep a bottle in my pantry."),
        ],
    ),
    (
        "Pure Canola Cooking Oil",
        "cooking oil",
        5.99,
        4.0,
        0,
        1,
        "Light, neutral canola oil for everyday frying and baking.",
        [
            (4.0, "Inexpensive and does the job."),
            (4.1, "No strong taste."),
            (3.9, "Basic pantry staple."),
        ],
    ),
    (
        "Sunflower Seed Oil",
        "cooking oil",
        7.49,
        4.2,
        0,
        1,
        "Light golden sunflower oil rich in vitamin E.",
        [
            (4.3, "Good for crispy pan-frying."),
            (4.1, "Neutral and light."),
            (4.2, "Nice pour spout."),
        ],
    ),
    (
        "Vegetable Blend Frying Oil",
        "cooking oil",
        4.99,
        3.8,
        0,
        1,
        "Budget-friendly vegetable oil for deep frying.",
        [
            (3.7, "Cheap, works for occasional frying."),
            (3.9, "Nothing fancy, gets hot cleanly."),
            (3.8, "Decent value."),
        ],
    ),
    (
        "Garlic Infused Olive Oil",
        "cooking oil",
        14.99,
        4.4,
        0,
        1,
        "Extra virgin olive oil infused with roasted garlic.",
        [
            (4.5, "Saves time when making pasta."),
            (4.3, "Nice roasted garlic flavor."),
            (4.4, "Great for drizzling on pizza."),
        ],
    ),
    (
        "Organic Flaxseed Oil",
        "cooking oil",
        13.99,
        4.3,
        1,
        1,
        "Cold-pressed organic flaxseed oil high in omega-3s.",
        [
            (4.4, "Nutty taste, great in smoothies."),
            (4.2, "Must be kept in the fridge."),
            (4.3, "Fresh and not bitter."),
        ],
    ),
    (
        "Grapeseed Culinary Oil",
        "cooking oil",
        10.99,
        4.1,
        0,
        1,
        "Clean, light grapeseed oil for roasting and dressings.",
        [
            (4.2, "Very light, doesn't overpower herbs."),
            (4.0, "Good all-purpose oil."),
            (4.1, "Works well for homemade mayo."),
        ],
    ),

    # --- MILK ALTERNATIVES (10 products) ---
    (
        "Unsweetened Almond Milk",
        "milk alternatives",
        3.49,
        4.6,
        0,
        1,
        "Smooth, low-calorie unsweetened almond milk.",
        [
            (4.7, "Creamy and only 30 calories per cup."),
            (4.5, "Great in smoothies and cereal."),
            (4.6, "Affordable and tastes fresh."),
        ],
    ),
    (
        "Barista Oat Milk",
        "milk alternatives",
        4.79,
        4.9,
        0,
        1,
        "Rich, creamy oat milk formulated to foam for lattes.",
        [
            (5.0, "Steams just like dairy milk."),
            (4.8, "Delicious in iced coffee."),
            (4.9, "No separation in hot coffee."),
        ],
    ),
    (
        "Organic Soy Milk Original",
        "milk alternatives",
        3.99,
        4.5,
        1,
        1,
        "Protein-rich organic soy milk with a clean, creamy taste.",
        [
            (4.6, "8g protein per serving, great for baking."),
            (4.4, "Smooth and not beany."),
            (4.5, "My everyday dairy-free milk."),
        ],
    ),
    (
        "Organic Coconut Milk Carton",
        "milk alternatives",
        3.29,
        4.4,
        1,
        1,
        "Light, refreshing organic coconut milk beverage.",
        [
            (4.5, "Subtle coconut flavor, great in overnight oats."),
            (4.3, "Lighter than canned coconut milk."),
            (4.4, "Good price for organic."),
        ],
    ),
    (
        "Cashew Creamy Milk",
        "milk alternatives",
        4.29,
        4.5,
        0,
        1,
        "Velvety unsweetened cashew milk for cooking and coffee.",
        [
            (4.6, "Makes creamy pasta sauces without dairy."),
            (4.4, "Very neutral and smooth."),
            (4.5, "Thick and rich."),
        ],
    ),
    (
        "Value Rice Milk Classic",
        "milk alternatives",
        2.99,
        4.1,
        0,
        1,
        "Naturally sweet, allergen-friendly rice milk.",
        [
            (4.2, "Cheapest dairy-free option and nut-free."),
            (4.0, "A bit thin, but good on cereal."),
            (4.1, "Gentle on the stomach."),
        ],
    ),
    (
        "Organic Hemp Milk",
        "milk alternatives",
        4.99,
        4.3,
        1,
        1,
        "Nutty organic hemp seed milk with omega-3 fatty acids.",
        [
            (4.4, "Earthy flavor, great in matcha."),
            (4.2, "Good nutrition profile."),
            (4.3, "Froths decently."),
        ],
    ),
    (
        "Vanilla Almond Milk",
        "milk alternatives",
        3.79,
        4.4,
        0,
        1,
        "Lightly sweetened almond milk with natural vanilla.",
        [
            (4.5, "Delicious in chia pudding."),
            (4.3, "Nice vanilla hint without being sugary."),
            (4.4, "Kids love it."),
        ],
    ),
    (
        "Pea Protein Milk Unsweetened",
        "milk alternatives",
        4.49,
        4.6,
        0,
        1,
        "Creamy, nut-free milk alternative with 8g pea protein.",
        [
            (4.7, "High protein and super creamy."),
            (4.5, "No weird aftertaste."),
            (4.6, "Great post-workout."),
        ],
    ),
    (
        "Chocolate Oat Milk",
        "milk alternatives",
        4.59,
        4.7,
        0,
        1,
        "Rich cocoa-blended oat milk treat.",
        [
            (4.8, "Tastes like melted chocolate ice cream."),
            (4.6, "Great chilled after a run."),
            (4.7, "Smooth and not chalky."),
        ],
    ),
]


def seed_database(db_path: Path | str = DB_PATH) -> dict[str, int]:
    """Reset and populate the database with products and reviews."""
    init_db(db_path)

    with get_connection(db_path) as conn:
        # Clear existing data so re-running seed.py stays clean
        conn.execute("DELETE FROM orders;")
        conn.execute("DELETE FROM reviews;")
        conn.execute("DELETE FROM products;")
        conn.execute("DELETE FROM sqlite_sequence WHERE name IN ('products', 'reviews', 'orders');")

        product_count = 0
        review_count = 0

        for name, category, price, rating, is_organic, is_dairy_free, description, reviews in PRODUCTS:
            cursor = conn.execute(
                """
                INSERT INTO products (name, category, price, rating, is_organic, is_dairy_free, description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (name, category, price, rating, is_organic, is_dairy_free, description),
            )
            product_id = cursor.lastrowid
            product_count += 1

            for rev_rating, rev_text in reviews:
                conn.execute(
                    "INSERT INTO reviews (product_id, rating, text) VALUES (?, ?, ?)",
                    (product_id, rev_rating, rev_text),
                )
                review_count += 1

    return {"products": product_count, "reviews": review_count}


if __name__ == "__main__":
    counts = seed_database()
    print(f"Seeded {counts['products']} products and {counts['reviews']} reviews into {DB_PATH.name}.")
