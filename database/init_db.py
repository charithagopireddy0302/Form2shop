import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models import db, User, Farmer, Category, Product


CATEGORIES_DATA = [
    {
        "name": "Fresh Vegetables",
        "slug": "vegetables",
        "description": "Farm-fresh seasonal vegetables harvested daily without synthetic pesticides.",
        "image_url": "/static/images/categories/vegetables.jpg",
    },
    {
        "name": "Fresh Fruits",
        "slug": "fruits",
        "description": "Naturally ripened orchard fruits sourced directly from Indian growers.",
        "image_url": "/static/images/categories/fruits.jpg",
    },
    {
        "name": "Grains & Millets",
        "slug": "grains-millets",
        "description": "Unpolished heirloom rice, wheat, and nutrient-rich traditional millets.",
        "image_url": "/static/images/categories/grains.jpg",
    },
    {
        "name": "Pulses & Lentils",
        "slug": "pulses",
        "description": "Protein-rich unpolished dals and legumes grown using natural farming.",
        "image_url": "/static/images/categories/pulses.jpg",
    },
    {
        "name": "A2 Dairy & Ghee",
        "slug": "dairy",
        "description": "Pure A2 cow milk, bilona ghee, and fresh farm paneer.",
        "image_url": "/static/images/categories/dairy.jpg",
    },
    {
        "name": "Dry Fruits & Nuts",
        "slug": "dry-fruits",
        "description": "Handpicked Kashmiri almonds, cashews, walnuts, and natural raisins.",
        "image_url": "/static/images/categories/dry-fruits.jpg",
    },
]


PRODUCTS_DATA = [
    {
        "name": "Desi Red Tomatoes",
        "slug": "desi-red-tomatoes",
        "category_slug": "vegetables",
        "farmer_idx": 0,
        "price": 45.0,
        "unit": "1 kg",
        "stock": 80,
        "image_url": "/static/images/products/tomatoes.jpg",
        "description": "Juicy, vine-ripened desi tomatoes grown in rich loamy soil without chemical sprays.",
    },
    {
        "name": "Organic Red Carrots",
        "slug": "organic-red-carrots",
        "category_slug": "vegetables",
        "farmer_idx": 0,
        "price": 55.0,
        "unit": "1 kg",
        "stock": 60,
        "image_url": "/static/images/products/carrots.jpg",
        "description": "Sweet, crunchy winter carrots harvested fresh from organic beds.",
    },
    {
        "name": "Fresh Palak (Spinach)",
        "slug": "fresh-palak-spinach",
        "category_slug": "vegetables",
        "farmer_idx": 1,
        "price": 35.0,
        "unit": "500 g",
        "stock": 50,
        "image_url": "/static/images/products/spinach.jpg",
        "description": "Tender, iron-rich green spinach leaves cut at dawn for maximum freshness.",
    },
    {
        "name": "Farm Potatoes (Aloo)",
        "slug": "farm-potatoes",
        "category_slug": "vegetables",
        "farmer_idx": 0,
        "price": 40.0,
        "unit": "1 kg",
        "stock": 120,
        "image_url": "/static/images/products/potatoes.jpg",
        "description": "Earthy, chemical-free farm potatoes ideal for everyday Indian cooking.",
    },
    {
        "name": "Ratnagiri Alphonso Mangoes",
        "slug": "ratnagiri-alphonso-mangoes",
        "category_slug": "fruits",
        "farmer_idx": 1,
        "price": 480.0,
        "unit": "1 dozen",
        "stock": 35,
        "image_url": "/static/images/products/mangoes.jpg",
        "description": "Carbide-free, naturally hay-ripened Alphonso mangoes with rich aroma.",
    },
    {
        "name": "Himachali Crisp Apples",
        "slug": "himachali-crisp-apples",
        "category_slug": "fruits",
        "farmer_idx": 1,
        "price": 180.0,
        "unit": "1 kg",
        "stock": 45,
        "image_url": "/static/images/products/apples.jpg",
        "description": "Wax-free, naturally sweet mountain apples directly from Himachal orchards.",
    },
    {
        "name": "Yelakki Bananas",
        "slug": "yelakki-bananas",
        "category_slug": "fruits",
        "farmer_idx": 1,
        "price": 75.0,
        "unit": "1 kg",
        "stock": 70,
        "image_url": "/static/images/products/bananas.jpg",
        "description": "Small, aromatic, naturally ripened Yelakki bananas rich in potassium.",
    },
    {
        "name": "Aged Basmati Rice",
        "slug": "aged-basmati-rice",
        "category_slug": "grains-millets",
        "farmer_idx": 2,
        "price": 165.0,
        "unit": "1 kg",
        "stock": 100,
        "image_url": "/static/images/products/rice.jpg",
        "description": "Long-grain, naturally aged aromatic basmati rice from foothills farms.",
    },
    {
        "name": "Organic Foxtail Millet",
        "slug": "organic-foxtail-millet",
        "category_slug": "grains-millets",
        "farmer_idx": 2,
        "price": 110.0,
        "unit": "1 kg",
        "stock": 65,
        "image_url": "/static/images/products/millets.jpg",
        "description": "Unpolished, gluten-free foxtail millet rich in dietary fiber and minerals.",
    },
    {
        "name": "Unpolished Toor Dal",
        "slug": "unpolished-toor-dal",
        "category_slug": "pulses",
        "farmer_idx": 2,
        "price": 155.0,
        "unit": "1 kg",
        "stock": 90,
        "image_url": "/static/images/products/toor-dal.jpg",
        "description": "Stone-ground, unpolished pigeon peas with natural aroma and quick cooking.",
    },
    {
        "name": "Fresh A2 Gir Cow Milk",
        "slug": "fresh-a2-gir-cow-milk",
        "category_slug": "dairy",
        "farmer_idx": 0,
        "price": 85.0,
        "unit": "1 Litre",
        "stock": 40,
        "image_url": "/static/images/products/milk.jpg",
        "description": "Pure, unadulterated A2 milk from free-grazing Gir cows, delivered chilled.",
    },
    {
        "name": "Bilona A2 Cow Ghee",
        "slug": "bilona-a2-cow-ghee",
        "category_slug": "dairy",
        "farmer_idx": 0,
        "price": 850.0,
        "unit": "500 ml",
        "stock": 25,
        "image_url": "/static/images/products/ghee.jpg",
        "description": "Traditional hand-churned curd bilona ghee made in small batches.",
    },
    {
        "name": "Kashmiri Mamra Almonds",
        "slug": "kashmiri-mamra-almonds",
        "category_slug": "dry-fruits",
        "farmer_idx": 2,
        "price": 620.0,
        "unit": "500 g",
        "stock": 30,
        "image_url": "/static/images/products/almonds.jpg",
        "description": "Oil-rich, crunchy Kashmiri Mamra almonds harvested without bleaching.",
    },
]


def seed_database(app):
    with app.app_context():
        os.makedirs(os.path.join(app.root_path, "database"), exist_ok=True)
        db.create_all()

        # Seed Admin if not exists
        if not User.query.filter_by(email="admin@farm2home.in").first():
            admin = User(
                name="Farm2Home Admin",
                email="admin@farm2home.in",
                phone="9876543210",
                role="admin",
            )
            admin.set_password("Admin@123")
            db.session.add(admin)

        # Seed Demo Customer if not exists
        if not User.query.filter_by(email="customer@farm2home.in").first():
            customer = User(
                name="Aarav Sharma",
                email="customer@farm2home.in",
                phone="9811223344",
                role="customer",
            )
            customer.set_password("Customer@123")
            db.session.add(customer)

        # Seed Farmers
        farmers_seed = [
            {
                "name": "Rameshwar Patil",
                "email": "rameshwar@farm2home.in",
                "phone": "9822001122",
                "farm_name": "Sahyadri Natural Farms",
                "location": "Nashik, Maharashtra",
                "city": "Nashik",
                "state": "Maharashtra",
                "bio": "Third-generation organic vegetable and A2 dairy farmer practicing zero-budget natural farming.",
                "image_url": "/static/images/farmers/farmer1.jpg",
            },
            {
                "name": "Kavita Deshmukh",
                "email": "kavita@farm2home.in",
                "phone": "9822003344",
                "farm_name": "Konkan Orchard Collective",
                "location": "Ratnagiri, Maharashtra",
                "city": "Ratnagiri",
                "state": "Maharashtra",
                "bio": "Growing residue-free Alphonso mangoes, leafy greens, and seasonal fruits.",
                "image_url": "/static/images/farmers/farmer2.jpg",
            },
            {
                "name": "Harpreet Singh",
                "email": "harpreet@farm2home.in",
                "phone": "9814005566",
                "farm_name": "Doaba Heirloom Grains",
                "location": "Ludhiana, Punjab",
                "city": "Ludhiana",
                "state": "Punjab",
                "bio": "Cultivating traditional basmati, millets, and unpolished pulses using organic compost.",
                "image_url": "/static/images/farmers/farmer3.jpg",
            },
        ]

        farmer_objs = []
        for f_data in farmers_seed:
            user = User.query.filter_by(email=f_data["email"]).first()
            if not user:
                user = User(
                    name=f_data["name"],
                    email=f_data["email"],
                    phone=f_data["phone"],
                    role="farmer",
                )
                user.set_password("Farmer@123")
                db.session.add(user)
                db.session.flush()
                farmer = Farmer(
                    user_id=user.id,
                    farm_name=f_data["farm_name"],
                    location=f_data["location"],
                    city=f_data["city"],
                    state=f_data["state"],
                    bio=f_data["bio"],
                    image_url=f_data["image_url"],
                )
                db.session.add(farmer)
                db.session.flush()
                farmer_objs.append(farmer)
            else:
                farmer_objs.append(user.farmer_profile)

        # Seed Categories
        cat_map = {}
        for c_data in CATEGORIES_DATA:
            cat = Category.query.filter_by(slug=c_data["slug"]).first()
            if not cat:
                cat = Category(**c_data)
                db.session.add(cat)
                db.session.flush()
            cat_map[c_data["slug"]] = cat

        # Seed Products
        TRANSLATIONS = {
            "desi-red-tomatoes": ("దేశీ ఎర్ర టమాటాలు", "देसी लाल टमाटर"),
            "organic-red-carrots": ("ఆర్గానిక్ ఎర్ర క్యారెట్", "ऑर्गेनिक लाल गाजर"),
            "fresh-palak-spinach": ("తాజా పాలకూర", "ताज़ा पालक"),
            "farm-potatoes": ("తాజా బంగాళదుంపలు", "ताज़ा आलू"),
            "ratnagiri-alphonso-mangoes": ("రత్నగిరి అల్ఫోన్సో మామిడి", "रत्नागिरी अल्फांसो आम"),
            "himachali-crisp-apples": ("హిమాచలి ఆపిల్స్", "हिमाचली सेब"),
            "yelakki-bananas": ("యెలక్కి అరటిపండ్లు", "येलक्की केला"),
            "aged-basmati-rice": ("పాత బాస్మతి బియ్యం", "पुराना बासमती चावल"),
            "organic-foxtail-millet": ("కొర్రలు (ఫాక్స్‌టెయిల్ మిల్లెట్)", "कंगनी (फॉक्सटेल बाजरा)"),
            "unpolished-toor-dal": ("పాలిష్ చేయని కందిపప్పు", "बिना पॉलिश की अरहर दाल"),
            "fresh-a2-gir-cow-milk": ("తాజా A2 గిర్ ఆవు పాలు", "ताज़ा A2 गिर गाय का दूध"),
            "bilona-a2-cow-ghee": ("బిలోనా A2 ఆవు నెయ్యి", "बिलोना A2 गाय का घी"),
            "kashmiri-mamra-almonds": ("కాశ్మీరీ మమ్రా బాదం", "कश्मीरी ममरा बादाम"),
        }
        for p_data in PRODUCTS_DATA:
            if not Product.query.filter_by(slug=p_data["slug"]).first():
                farmer = farmer_objs[p_data["farmer_idx"]]
                cat = cat_map[p_data["category_slug"]]
                te, hi = TRANSLATIONS.get(p_data["slug"], (p_data["name"], p_data["name"]))
                product = Product(
                    farmer_id=farmer.id,
                    category_id=cat.id,
                    name=p_data["name"],
                    name_te=te,
                    name_hi=hi,
                    slug=p_data["slug"],
                    description=p_data["description"],
                    price=p_data["price"],
                    unit=p_data["unit"],
                    stock=p_data["stock"],
                    image_url=p_data["image_url"],
                    is_organic=True,
                    is_approved=True,
                    is_active=True,
                )
                db.session.add(product)

        db.session.commit()
        print("Database initialized and seeded successfully.")
