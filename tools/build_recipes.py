#!/usr/bin/env python3
"""Generate the static recipe pages in /recipes from the RECIPES data below.

Usage (from the repository root):
    python3 tools/build_recipes.py

To add a recipe: copy one entry in RECIPES, edit it, run the script, commit
the generated HTML. Masala quantities must match the planner settings in
index.html (PLANNER_DISHES) so customers see the same numbers everywhere.
"""
import html
import json
import os

SITE = "https://samadmasala.com"
GA_ID = "G-DXT9DZ6CE8"

PRODUCTS = {
    "p1": {"name": "Samad Biriyani Masala", "img": "biriyani-masala-480.webp", "ga_id": "samad-biriyani-masala"},
    "p2": {"name": "Royal Arabic Masala", "img": "arabic-masala-480.webp", "ga_id": "royal-arabic-masala"},
}

RECIPES = [
    {
        "slug": "thalassery-chicken-biriyani",
        "title": "Thalassery Chicken Biriyani",
        "description": "Classic Malabar dum biriyani with fragrant Jeerakasala rice, ghee-fried onions, cashews and no chilli powder, made easy with Samad Biriyani Masala.",
        "intro": "The queen of Malabar biriyanis. Short-grain Jeerakasala (Kaima) rice, a rich chicken masala with no chilli powder, plenty of ghee-fried onions and a slow dum finish.",
        "cuisine": "Kerala",
        "serves": "5–6",
        "prep": 30, "cook": 75,
        "product": "p1", "pack": "100g",
        "masala_note": "This recipe uses about 25 g of Samad Biriyani Masala for 1 kg of chicken.",
        "keywords": "Thalassery biriyani, Malabar chicken biriyani, Kerala dum biriyani, Jeerakasala rice biriyani",
        "ingredients": [
            ("For the chicken masala", [
                "1 kg chicken, bone-in, cut into medium pieces",
                "3 tbsp (about 25 g) Samad Biriyani Masala",
                "4 large onions (about 600 g), thinly sliced",
                "2 medium tomatoes, chopped",
                "2-inch piece ginger, 15 garlic cloves and 8–10 green chillies, crushed together",
                "½ cup thick curd",
                "½ cup chopped coriander leaves",
                "¼ cup mint leaves",
                "Juice of 1 lemon",
                "3 tbsp oil",
                "Salt to taste",
            ]),
            ("For the rice", [
                "1 kg Jeerakasala (Kaima) rice",
                "4 tbsp ghee",
                "2 cinnamon sticks, 4 cardamom pods, 4 cloves",
                "About 1.5 litres boiling water",
                "Juice of ½ lemon",
                "Salt to taste",
            ]),
            ("For the garnish", [
                "2 onions, thinly sliced",
                "¼ cup cashews and 2 tbsp raisins",
                "3 tbsp ghee, plus a little oil for frying",
            ]),
        ],
        "steps": [
            ("Prepare the rice", "Wash the rice until the water runs clear. Drain in a colander for 30 minutes."),
            ("Fry the garnish", "Heat the ghee with a little oil. Fry the sliced onions on medium heat until deep golden and crisp, then remove. Fry the cashews and raisins in the same ghee and remove. Keep this flavoured ghee."),
            ("Start the masala", "In a heavy-bottomed pot, heat the oil with a spoon of the flavoured ghee. Sauté the onions for 10–12 minutes until soft and light golden. Add the crushed ginger, garlic and green chillies and sauté for 2 minutes until the raw smell goes. Add the tomatoes and cook until soft."),
            ("Add the masala", "Lower the heat, add the Samad Biriyani Masala and stir for 1 minute without letting it burn."),
            ("Cook the chicken", "Add the chicken and salt, mix well, cover and cook for 10 minutes. Add the curd, lemon juice and half the coriander and mint. Cover and cook on low heat for 15–20 minutes until the chicken is just tender and the gravy is thick. Do not add water."),
            ("Cook the rice", "In another pot, heat the ghee and add the whole spices. Add the drained rice and roast gently for 3–4 minutes until the grains are coated. Add the boiling water, salt and lemon juice. Cook uncovered on high heat until the water is level with the rice, then cover and cook on very low heat for 5–7 minutes until the water is absorbed and the rice is about 80% cooked."),
            ("Layer", "Spread half the rice over the chicken masala. Sprinkle half the fried onions, cashews, raisins, the remaining coriander and mint, and a little flavoured ghee. Add the rest of the rice and top with the remaining garnish and ghee."),
            ("Dum", "Seal the pot with a tight lid (use foil or dough to seal the edge). Place it on a flat tawa over low heat for 20 minutes. Rest for 5 minutes before opening."),
            ("Serve", "Mix gently from the sides so the grains stay whole. Serve with date pickle, onion-curd raita and pappadam."),
        ],
        "tips": [
            "Do not add chilli powder. The masala and green chillies give Thalassery biriyani its gentle heat.",
            "The chicken gravy should be thick, not watery, or the rice turns soft during dum.",
            "Use a heavy-bottomed pot so the base does not burn during dum.",
        ],
        "video_query": "thalassery+biriyani",
    },
    {
        "slug": "malabar-beef-biriyani",
        "title": "Malabar Beef Biriyani (Kalyana Style)",
        "description": "Wedding-style Malabar beef biriyani with tender spiced beef, ghee rice and fennel aroma, made with Samad Biriyani Masala.",
        "intro": "The biriyani served at Malabar weddings: tender beef in a thick, deeply browned masala with a hint of fennel (perinjeerakam), layered with ghee rice and slow-cooked on dum.",
        "cuisine": "Kerala",
        "serves": "5–6",
        "prep": 30, "cook": 105,
        "product": "p1", "pack": "100g",
        "masala_note": "This recipe uses about 30 g of Samad Biriyani Masala for 1 kg of beef.",
        "keywords": "beef biriyani, Malabar beef biriyani, kalyana biriyani, Kerala wedding biriyani",
        "ingredients": [
            ("For the beef", [
                "1 kg beef, cut into medium pieces",
                "1 tbsp ginger-garlic paste",
                "½ tsp turmeric powder",
                "Salt to taste",
                "½ cup water",
            ]),
            ("For the masala", [
                "3½ tbsp (about 30 g) Samad Biriyani Masala (1 tbsp goes into the beef)",
                "4 large onions (about 600 g), thinly sliced",
                "2 medium tomatoes, chopped",
                "2-inch piece ginger, 12 garlic cloves and 6–8 green chillies, crushed together",
                "1 tsp fennel seeds (perinjeerakam), lightly crushed",
                "¼ cup curd (optional)",
                "½ cup chopped coriander leaves and ¼ cup mint leaves",
                "Juice of 1 lemon",
                "3 tbsp oil",
            ]),
            ("For the rice", [
                "1 kg Jeerakasala (Kaima) or basmati rice",
                "4 tbsp ghee",
                "2 cinnamon sticks, 4 cardamom pods, 4 cloves",
                "Beef stock from cooking, made up to about 1.5 litres with boiling water",
                "Salt to taste",
            ]),
            ("For the garnish", [
                "2 onions, thinly sliced and fried golden in ghee",
                "¼ cup cashews and 2 tbsp raisins, fried in ghee",
            ]),
        ],
        "steps": [
            ("Cook the beef", "Pressure cook the beef with the ginger-garlic paste, turmeric, 1 tbsp of the Samad Biriyani Masala, salt and ½ cup water for 4–5 whistles, until tender. Cooking time depends on the cut. Keep the stock."),
            ("Prepare the rice", "Wash the rice until the water runs clear and drain for 30 minutes. If using basmati, soak it for 20 minutes instead."),
            ("Brown the onions", "Heat the oil in a heavy-bottomed pot. Fry the onions on medium heat for 15 minutes until deep golden; beef needs a darker base than chicken."),
            ("Build the masala", "Add the crushed ginger, garlic and green chillies with the fennel and sauté for 2 minutes. Add the tomatoes and cook until soft. Lower the heat, add the remaining masala and stir for 1 minute."),
            ("Combine", "Add the cooked beef (without the stock) and the curd, if using. Cook on medium heat, stirring, until the masala is thick and coats the beef. Add the lemon juice and half the coriander and mint."),
            ("Cook the rice", "Heat the ghee in another pot and add the whole spices. Roast the drained rice for 3–4 minutes. Add the beef stock topped up with boiling water and salt. Cook uncovered until the liquid is level with the rice, then cover and cook on very low heat until the liquid is absorbed and the rice is about 80% cooked."),
            ("Layer and dum", "Layer half the rice over the beef masala, add half the garnish and herbs, then the rest of the rice and garnish. Seal tightly and cook on a tawa over low heat for 20–25 minutes. Rest for 5 minutes."),
            ("Serve", "Serve hot with date pickle, onion-curd raita and pappadam."),
        ],
        "tips": [
            "The beef masala must be thick before layering. Extra liquid makes the rice mushy.",
            "For a smoky, wedding-style flavour, use the charcoal smoking step from our Chicken Mandi recipe just before serving.",
        ],
        "video_query": "beef+biriyani",
    },
    {
        "slug": "chicken-mandi",
        "title": "Chicken Mandi at Home (Stovetop)",
        "description": "Smoky Arabian chicken mandi made on the stovetop with Royal Arabic Masala: spiced basmati rice, roasted chicken and a quick charcoal smoke.",
        "intro": "No tandoor needed. Chicken simmered in spiced stock, rice cooked in that same stock, a quick roast for colour and a charcoal smoke for the classic mandi aroma.",
        "cuisine": "Arabian",
        "serves": "4",
        "prep": 20, "cook": 70,
        "marinate": 60,
        "product": "p2", "pack": "100g",
        "masala_note": "This recipe uses about 24 g of Royal Arabic Masala for a 1.2 kg chicken, plus 1 tbsp for the rice.",
        "keywords": "chicken mandi, mandi at home, Arabic mandi recipe, kabsa, Kerala mandi",
        "ingredients": [
            ("For the chicken", [
                "1 whole chicken (about 1.2 kg), cut into 4 pieces, with deep cuts in the meat",
                "3 tbsp (about 24 g) Royal Arabic Masala",
                "1 tbsp ginger-garlic paste",
                "Juice of 1 lemon",
                "2 tbsp melted ghee or oil, plus extra for roasting",
                "1 tsp salt",
            ]),
            ("For the rice", [
                "3 cups (about 600 g) long-grain basmati rice, soaked for 30 minutes",
                "2 tbsp ghee and 1 tbsp oil",
                "1 large onion, sliced",
                "1 bay leaf, 4 cardamom pods, 4 cloves, 1 cinnamon stick, 1 tsp black peppercorns",
                "1 dried black lime (loomi), pierced (optional)",
                "1 tbsp Royal Arabic Masala",
                "2 green chillies, slit",
                "About 6 cups water",
                "Salt to taste",
            ]),
            ("For the smoke", [
                "1 piece of natural charcoal",
                "1 tsp ghee",
                "A small steel bowl or a cup made of foil",
            ]),
            ("For the tomato chutney (daqoos)", [
                "2 tomatoes, 2 green chillies, 2 garlic cloves",
                "A handful of coriander leaves, juice of ½ lemon, salt",
            ]),
        ],
        "steps": [
            ("Marinate", "Rub the chicken with the Royal Arabic Masala, ginger-garlic paste, lemon juice, ghee and salt. Marinate for at least 1 hour, or overnight in the fridge."),
            ("Make the spiced stock", "In a wide heavy pot, heat the ghee and oil and fry the onion until golden. Add the whole spices, black lime, green chillies and 1 tbsp masala and sauté for 30 seconds. Add the water and salt and bring to a boil."),
            ("Poach the chicken", "Add the chicken pieces to the boiling stock, cover and simmer for 15–18 minutes until just cooked. Lift out the chicken. Measure 4½ cups of stock for the rice, topping up with hot water if needed."),
            ("Cook the rice", "Bring the measured stock back to the boil and add the drained rice. Boil uncovered until the liquid is level with the rice, then cover and cook on the lowest heat for 12–15 minutes until the rice is done."),
            ("Roast the chicken", "While the rice cooks, brush the chicken with ghee and roast it in a hot pan for 4–5 minutes per side until golden. You can also use an oven or air fryer at 220 °C for 15–20 minutes."),
            ("Smoke", "Place the chicken on top of the rice. Heat the charcoal directly on a gas flame until red hot (about 5 minutes). Put the steel bowl in the centre of the rice, place the coal in it, pour the ghee over it and close the lid immediately. Leave for 10 minutes, then remove the bowl."),
            ("Make the chutney", "Blend the tomatoes, green chillies, garlic, coriander, lemon juice and salt to a coarse chutney."),
            ("Serve", "Spread the rice on a large platter, place the chicken on top and garnish with fried onions and toasted nuts. Serve with the tomato chutney and a simple salad."),
        ],
        "tips": [
            "Aged basmati gives the long, separate grains mandi is known for.",
            "Smoke in a well-ventilated kitchen and never leave burning charcoal unattended.",
            "The stock should taste slightly salty before the rice goes in; the rice absorbs it.",
        ],
        "video_query": "mandi",
    },
]


def iso_minutes(m):
    h, mm = divmod(m, 60)
    return "PT" + (f"{h}H" if h else "") + (f"{mm}M" if mm else "")


def fmt_minutes(m):
    h, mm = divmod(m, 60)
    if h and mm:
        return f"{h} hr {mm} min"
    return f"{h} hr" if h else f"{mm} min"


def page(r):
    e = html.escape
    prod = PRODUCTS[r["product"]]
    url = f"{SITE}/recipes/{r['slug']}.html"
    total = r["prep"] + r["cook"] + r.get("marinate", 0)
    all_ingredients = [i for _, items in r["ingredients"] for i in items]
    ld = {
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": r["title"],
        "description": r["description"],
        "image": [f"{SITE}/og-image.jpg"],
        "author": {"@type": "Organization", "name": "Samad Masala", "url": SITE + "/"},
        "prepTime": iso_minutes(r["prep"]),
        "cookTime": iso_minutes(r["cook"]),
        "totalTime": iso_minutes(total),
        "recipeYield": f"{r['serves']} servings",
        "recipeCategory": "Main course",
        "recipeCuisine": r["cuisine"],
        "keywords": r["keywords"],
        "recipeIngredient": all_ingredients,
        "recipeInstructions": [
            {"@type": "HowToStep", "name": n, "text": t, "url": f"{url}#step-{i}"}
            for i, (n, t) in enumerate(r["steps"], 1)
        ],
    }
    ingredients_html = "\n".join(
        f'<h3>{e(group)}</h3>\n<ul class="ingredients">\n'
        + "\n".join(f"<li>{e(i)}</li>" for i in items)
        + "\n</ul>"
        for group, items in r["ingredients"]
    )
    steps_html = "\n".join(
        f'<li id="step-{i}"><strong>{e(n)}.</strong> {e(t)}</li>'
        for i, (n, t) in enumerate(r["steps"], 1)
    )
    tips_html = "\n".join(f"<li>{e(t)}</li>" for t in r["tips"])
    others = [o for o in RECIPES if o["slug"] != r["slug"]]
    related_html = "\n".join(
        f'<a class="related-card" href="{o["slug"]}.html"><span>{e(o["title"])}</span><i class="ph ph-arrow-right" aria-hidden="true"></i></a>'
        for o in others
    )
    marinate = (
        f'<div class="meta-item"><i class="ph ph-timer" aria-hidden="true"></i><span>Marinate</span><strong>{fmt_minutes(r["marinate"])}</strong></div>'
        if r.get("marinate") else ""
    )
    add_link = f"../?add={r['product']}:{r['pack']}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#1A1A1A">
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){{dataLayer.push(arguments);}}
        gtag('js', new Date());
        gtag('config', '{GA_ID}');
    </script>
    <title>{e(r['title'])} Recipe | Samad Masala</title>
    <meta name="description" content="{e(r['description'])}">
    <link rel="canonical" href="{url}">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="Samad Masala">
    <meta property="og:title" content="{e(r['title'])} Recipe">
    <meta property="og:description" content="{e(r['description'])}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/og-image.jpg">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
    <link rel="apple-touch-icon" href="../apple-touch-icon.png">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    <script src="https://unpkg.com/@phosphor-icons/web" defer></script>
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=4)}
    </script>
    <link rel="stylesheet" href="recipe.css">
</head>
<body>
    <header class="top">
        <a href="../" class="brand"><img src="../logo-88.webp" alt="Samad Masala logo" width="44" height="44"><span>Samad Masala</span></a>
        <a href="../#product-container" class="shop-link">Shop</a>
    </header>

    <main class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a> / <a href="../#recipes">Recipes</a> / <span>{e(r['title'])}</span></nav>

        <h1>{e(r['title'])}</h1>
        <p class="intro">{e(r['intro'])}</p>

        <div class="meta">
            <div class="meta-item"><i class="ph ph-users" aria-hidden="true"></i><span>Serves</span><strong>{e(r['serves'])}</strong></div>
            <div class="meta-item"><i class="ph ph-knife" aria-hidden="true"></i><span>Prep</span><strong>{fmt_minutes(r['prep'])}</strong></div>
            {marinate}
            <div class="meta-item"><i class="ph ph-cooking-pot" aria-hidden="true"></i><span>Cook</span><strong>{fmt_minutes(r['cook'])}</strong></div>
        </div>

        <aside class="buy-box">
            <img src="../{prod['img']}" alt="{e(prod['name'])} pack" width="96" height="96">
            <div class="buy-text">
                <span class="buy-label">You'll need</span>
                <strong>{e(prod['name'])}</strong>
                <span class="buy-note">{e(r['masala_note'])}</span>
            </div>
            <a class="buy-btn" href="{add_link}" data-product="{r['product']}">Add {r['pack']} to cart</a>
        </aside>

        <section>
            <h2>Ingredients</h2>
            {ingredients_html}
        </section>

        <section>
            <h2>Method</h2>
            <ol class="steps">
{steps_html}
            </ol>
        </section>

        <section class="tips">
            <h2>Tips</h2>
            <ul>
{tips_html}
            </ul>
        </section>

        <a class="video-btn" href="https://www.youtube.com/@abdulsamadkuttur/search?query={r['video_query']}" target="_blank" rel="noopener">
            <i class="ph ph-youtube-logo" aria-hidden="true"></i> Watch Chef Samad's videos
        </a>

        <section>
            <h2>More recipes</h2>
            <div class="related">
{related_html}
            </div>
        </section>
    </main>

    <footer class="foot">
        <a href="../">Samad Masala</a> · <a href="https://wa.me/918547819465" target="_blank" rel="noopener">Questions? Chat on WhatsApp</a>
    </footer>

    <script>
        document.querySelector('.buy-btn').addEventListener('click', function () {{
            if (typeof gtag === 'function') gtag('event', 'select_item', {{ item_list_name: 'Recipe: {r['slug']}', items: [{{ item_id: '{prod['ga_id']}', item_name: '{prod['name']}', item_variant: '{r['pack']}' }}] }});
        }});
    </script>
</body>
</html>
"""


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root, "recipes")
    os.makedirs(out, exist_ok=True)
    for r in RECIPES:
        with open(os.path.join(out, r["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(page(r))
        print("wrote recipes/" + r["slug"] + ".html")


if __name__ == "__main__":
    main()
