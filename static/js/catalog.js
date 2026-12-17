const UI_TRANSLATIONS = {
  en: {
    brand_sub: "Fresh from Farm to Family",
    search_placeholder: "Search vegetables, fruits, millets (EN / తెలుగు / हिन्दी)...",
    nav_cart: "Cart",
    add: "ADD",
    view_cart: "View Cart →",
    your_cart: "Your Cart",
    continue_shopping: "Continue Shopping",
    clear_cart: "Clear Cart",
    item_total: "Item Total",
    delivery_fee: "Delivery Fee",
    grand_total: "Grand Total",
    place_order: "Place Order",
    cart_empty: "Your cart is empty",
    browse_produce: "Browse Fresh Produce",
    remove: "Remove",
    free: "Free",
    items_label: "items",
    cats: {
      "All": "All",
      "Vegetables": "Vegetables",
      "Fruits": "Fruits",
      "Dry Fruits": "Dry Fruits",
      "Grains & Millets": "Grains & Millets",
      "Pulses & Dals": "Pulses & Dals",
      "Dairy & Protein": "Dairy & Protein",
      "Seeds & Spices": "Seeds & Spices"
    }
  },
  te: {
    brand_sub: "రైతు నుండి నేరుగా మీ ఇంటికి",
    search_placeholder: "కూరగాయలు, పండ్లు, చిరుధాన్యాలు వెతకండి...",
    nav_cart: "కార్ట్",
    add: "జోడించు",
    view_cart: "కార్ట్ చూడండి →",
    your_cart: "మీ కార్ట్",
    continue_shopping: "షాపింగ్ కొనసాగించండి",
    clear_cart: "కార్ట్ ఖాళీ చేయండి",
    item_total: "వస్తువుల మొత్తం",
    delivery_fee: "డెలివరీ ఛార్జీ",
    grand_total: "మొత్తం బిల్లు",
    place_order: "ఆర్డర్ చేయండి",
    cart_empty: "మీ కార్ట్ ఖాళీగా ఉంది",
    browse_produce: "తాజా పంటలు చూడండి",
    remove: "తొలగించు",
    free: "ఉచితం",
    items_label: "వస్తువులు",
    cats: {
      "All": "అన్నీ",
      "Vegetables": "కూరగాయలు",
      "Fruits": "పండ్లు",
      "Dry Fruits": "డ్రై ఫ్రూట్స్",
      "Grains & Millets": "ధాన్యాలు & చిరుధాన్యాలు",
      "Pulses & Dals": "పప్పుధాన్యాలు",
      "Dairy & Protein": "పాలు & ప్రోటీన్",
      "Seeds & Spices": "గింజలు & సుగంధ ద్రవ్యాలు"
    }
  },
  hi: {
    brand_sub: "खेत से सीधे आपके परिवार तक",
    search_placeholder: "सब्ज़ियाँ, फल, बाजरा खोजें...",
    nav_cart: "कार्ट",
    add: "जोड़ें",
    view_cart: "कार्ट देखें →",
    your_cart: "आपका कार्ट",
    continue_shopping: "खरीदारी जारी रखें",
    clear_cart: "कार्ट खाली करें",
    item_total: "सामान का कुल",
    delivery_fee: "डिलीवरी शुल्क",
    grand_total: "कुल राशि",
    place_order: "ऑर्डर दें",
    cart_empty: "आपका कार्ट खाली है",
    browse_produce: "ताज़ा उपज देखें",
    remove: "हटाएं",
    free: "मुफ़्त",
    items_label: "आइटम",
    cats: {
      "All": "सभी",
      "Vegetables": "सब्ज़ियाँ",
      "Fruits": "फल",
      "Dry Fruits": "सूखे मेवे",
      "Grains & Millets": "अनाज और बाजरा",
      "Pulses & Dals": "दालें",
      "Dairy & Protein": "डेयरी और प्रोटीन",
      "Seeds & Spices": "बीज और मसाले"
    }
  }
};

const CATALOG = [
  // Vegetables (10)
  { id: 1, category: "Vegetables", price: 45, unit: "1 kg", image: "/static/images/products/tomatoes.jpg?v=5", name_en: "Tomato", name_te: "టమోటా", name_hi: "टमाटर" },
  { id: 2, category: "Vegetables", price: 42, unit: "1 kg", image: "/static/images/products/onion.jpg?v=5", name_en: "Red Onion", name_te: "ఉల్లిపాయ", name_hi: "प्याज़" },
  { id: 3, category: "Vegetables", price: 38, unit: "1 kg", image: "/static/images/products/potatoes.jpg?v=5", name_en: "Potato", name_te: "బంగాళదుంప", name_hi: "आलू" },
  { id: 4, category: "Vegetables", price: 55, unit: "1 kg", image: "/static/images/products/carrots.jpg?v=5", name_en: "Carrot", name_te: "క్యారెట్", name_hi: "गाजर" },
  { id: 5, category: "Vegetables", price: 30, unit: "500 g", image: "/static/images/products/spinach.jpg?v=5", name_en: "Spinach (Palak)", name_te: "పాలకూర", name_hi: "पालक" },
  { id: 6, category: "Vegetables", price: 50, unit: "500 g", image: "/static/images/products/okra.jpg?v=5", name_en: "Okra (Bhindi)", name_te: "బెండకాయ", name_hi: "भिंडी" },
  { id: 7, category: "Vegetables", price: 48, unit: "500 g", image: "/static/images/products/brinjal.jpg?v=5", name_en: "Brinjal", name_te: "వంకాయ", name_hi: "बैंगन" },
  { id: 8, category: "Vegetables", price: 52, unit: "500 g", image: "/static/images/products/bitter-gourd.jpg?v=5", name_en: "Bitter Gourd", name_te: "కాకరకాయ", name_hi: "करेला" },
  { id: 9, category: "Vegetables", price: 40, unit: "250 g", image: "/static/images/products/drumstick.jpg?v=5", name_en: "Drumstick", name_te: "మునగకాయ", name_hi: "सहजन" },
  { id: 10, category: "Vegetables", price: 45, unit: "1 pc", image: "/static/images/products/cauliflower.jpg?v=5", name_en: "Cauliflower", name_te: "క్యాలీఫ్లవర్", name_hi: "फूलगोभी" },

  // Fruits (7)
  { id: 11, category: "Fruits", price: 70, unit: "1 kg", image: "/static/images/products/bananas.jpg?v=5", name_en: "Banana", name_te: "అరటిపండు", name_hi: "केला" },
  { id: 12, category: "Fruits", price: 180, unit: "1 kg", image: "/static/images/products/apples.jpg?v=5", name_en: "Apple", name_te: "ఆపిల్", name_hi: "सेब" },
  { id: 13, category: "Fruits", price: 450, unit: "1 kg", image: "/static/images/products/mangoes.jpg?v=5", name_en: "Alphonso Mango", name_te: "మామిడి పండు", name_hi: "आम" },
  { id: 14, category: "Fruits", price: 160, unit: "1 kg", image: "/static/images/products/pomegranate.jpg?v=5", name_en: "Pomegranate", name_te: "దానిమ్మ", name_hi: "अनार" },
  { id: 15, category: "Fruits", price: 75, unit: "1 kg", image: "/static/images/products/guava.jpg?v=5", name_en: "Guava", name_te: "జామపండు", name_hi: "अमरूद" },
  { id: 16, category: "Fruits", price: 65, unit: "1 kg", image: "/static/images/products/papaya.jpg?v=5", name_en: "Papaya", name_te: "బొప్పాయి", name_hi: "पपीता" },
  { id: 17, category: "Fruits", price: 55, unit: "1 kg", image: "/static/images/products/watermelon.jpg?v=5", name_en: "Watermelon", name_te: "పుచ్చకాయ", name_hi: "तरबूज" },

  // Dry Fruits (5)
  { id: 18, category: "Dry Fruits", price: 580, unit: "500 g", image: "/static/images/products/almonds.jpg?v=5", name_en: "Almonds", name_te: "బాదం పప్పు", name_hi: "बादाम" },
  { id: 19, category: "Dry Fruits", price: 620, unit: "500 g", image: "/static/images/products/cashews.jpg?v=5", name_en: "Cashews", name_te: "జీడిపప్పు", name_hi: "काजू" },
  { id: 20, category: "Dry Fruits", price: 240, unit: "500 g", image: "/static/images/products/raisins.jpg?v=5", name_en: "Raisins", name_te: "కిస్మిస్", name_hi: "किशमिश" },
  { id: 21, category: "Dry Fruits", price: 690, unit: "500 g", image: "/static/images/products/walnuts.jpg?v=5", name_en: "Walnuts", name_te: "వాల్నట్స్", name_hi: "अखरोट" },
  { id: 22, category: "Dry Fruits", price: 320, unit: "500 g", image: "/static/images/products/dates.jpg?v=5", name_en: "Dates", name_te: "ఖర్జూరం", name_hi: "खजूर" },

  // Grains & Millets (5)
  { id: 23, category: "Grains & Millets", price: 85, unit: "1 kg", image: "/static/images/products/ragi.jpg?v=5", name_en: "Ragi (Finger Millet)", name_te: "రాగులు", name_hi: "रागी" },
  { id: 24, category: "Grains & Millets", price: 78, unit: "1 kg", image: "/static/images/products/jowar.jpg?v=5", name_en: "Jowar (Sorghum)", name_te: "జొన్నలు", name_hi: "ज्वार" },
  { id: 25, category: "Grains & Millets", price: 72, unit: "1 kg", image: "/static/images/products/bajra.jpg?v=5", name_en: "Bajra (Pearl Millet)", name_te: "సజ్జలు", name_hi: "बाजरा" },
  { id: 26, category: "Grains & Millets", price: 110, unit: "1 kg", image: "/static/images/products/millets.jpg?v=5", name_en: "Foxtail Millet", name_te: "కొర్రలు", name_hi: "कंगनी" },
  { id: 27, category: "Grains & Millets", price: 145, unit: "1 kg", image: "/static/images/products/rice.jpg?v=5", name_en: "Brown Rice", name_te: "బ్రౌన్ రైస్", name_hi: "ब्राउन राइस" },

  // Pulses & Dals (5)
  { id: 28, category: "Pulses & Dals", price: 155, unit: "1 kg", image: "/static/images/products/toor-dal.jpg?v=5", name_en: "Toor Dal", name_te: "కందిపప్పు", name_hi: "अरहर दाल" },
  { id: 29, category: "Pulses & Dals", price: 140, unit: "1 kg", image: "/static/images/products/moong-dal.jpg?v=5", name_en: "Moong Dal", name_te: "పెసరపప్పు", name_hi: "मूंग दाल" },
  { id: 30, category: "Pulses & Dals", price: 115, unit: "1 kg", image: "/static/images/products/chana-dal.jpg?v=5", name_en: "Chana Dal", name_te: "శనగపప్పు", name_hi: "चना दाल" },
  { id: 31, category: "Pulses & Dals", price: 165, unit: "1 kg", image: "/static/images/products/rajma.jpg?v=5", name_en: "Rajma", name_te: "రాజ్మా", name_hi: "राजमा" },
  { id: 32, category: "Pulses & Dals", price: 135, unit: "1 kg", image: "/static/images/products/chickpeas.jpg?v=5", name_en: "Chickpeas (Kabuli Chana)", name_te: "కాబూలీ శనగలు", name_hi: "काबुली चना" },

  // Dairy & Protein (4)
  { id: 33, category: "Dairy & Protein", price: 85, unit: "1 L", image: "/static/images/products/milk.jpg?v=5", name_en: "A2 Cow Milk", name_te: "ఆవు పాలు", name_hi: "गाय का दूध" },
  { id: 34, category: "Dairy & Protein", price: 120, unit: "250 g", image: "/static/images/products/paneer.jpg?v=5", name_en: "Fresh Paneer", name_te: "పనీర్", name_hi: "पनीर" },
  { id: 35, category: "Dairy & Protein", price: 95, unit: "500 g", image: "/static/images/products/yogurt.jpg?v=5", name_en: "Greek Yogurt", name_te: "పెరుగు", name_hi: "दही" },
  { id: 36, category: "Dairy & Protein", price: 850, unit: "500 ml", image: "/static/images/products/ghee.jpg?v=5", name_en: "Bilona A2 Ghee", name_te: "ఆవు నెయ్యి", name_hi: "देसी घी" },

  // Seeds & Spices (4)
  { id: 37, category: "Seeds & Spices", price: 95, unit: "1 kg", image: "/static/images/products/jaggery.jpg?v=5", name_en: "Organic Jaggery", name_te: "బెల్లం", name_hi: "गुड़" },
  { id: 38, category: "Seeds & Spices", price: 210, unit: "250 g", image: "/static/images/products/chia-seeds.jpg?v=5", name_en: "Chia Seeds", name_te: "చియా గింజలు", name_hi: "चिया बीज" },
  { id: 39, category: "Seeds & Spices", price: 140, unit: "250 g", image: "/static/images/products/flax-seeds.jpg?v=5", name_en: "Flax Seeds", name_te: "అవిసె గింజలు", name_hi: "अलसी के बीज" },
  { id: 40, category: "Seeds & Spices", price: 180, unit: "250 g", image: "/static/images/products/turmeric.jpg?v=5", name_en: "Turmeric Powder", name_te: "పసుపు", name_hi: "हल्दी" }
];
