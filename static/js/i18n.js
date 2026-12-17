const I18N = {
  en: {
    nav_home: "Home",
    nav_products: "Products",
    nav_categories: "Categories",
    nav_about: "About Us",
    nav_contact: "Contact",
    nav_cart: "Cart",
    nav_login: "Login",
    nav_register: "Register",
    nav_logout: "Logout",
    btn_add: "ADD",
    btn_view_cart: "View Cart",
    btn_place_order: "Place Order",
    btn_continue_shopping: "Continue Shopping",
    btn_clear_cart: "Clear Cart",
    btn_remove: "Remove",
    search_placeholder: "Search products (English / తెలుగు / हिन्दी)...",
    cart_title: "Your Shopping Cart",
    cart_empty: "Your cart is empty",
    cart_items_total: "Items Total",
    cart_delivery: "Delivery Fee",
    cart_grand_total: "Grand Total",
    hero_title: "Pure, Chemical-Free Harvests Direct from Indian Farmers",
    hero_cta: "Shop Fresh Harvest",
    cat_vegetables: "Fresh Vegetables",
    cat_fruits: "Fresh Fruits",
    cat_grains: "Grains & Millets",
    cat_pulses: "Pulses & Lentils",
    cat_dairy: "A2 Dairy & Ghee",
    cat_dry_fruits: "Dry Fruits & Nuts",
  },
  te: {
    nav_home: "హోమ్",
    nav_products: "ఉత్పత్తులు",
    nav_categories: "వర్గాలు",
    nav_about: "మా గురించి",
    nav_contact: "సంప్రదించండి",
    nav_cart: "కార్ట్",
    nav_login: "లాగిన్",
    nav_register: "నమోదు",
    nav_logout: "లాగౌట్",
    btn_add: "జోడించు",
    btn_view_cart: "కార్ట్ చూడండి",
    btn_place_order: "ఆర్డర్ చేయండి",
    btn_continue_shopping: "షాపింగ్ కొనసాగించండి",
    btn_clear_cart: "కార్ట్ ఖాళీ చేయండి",
    btn_remove: "తొలగించు",
    search_placeholder: "ఉత్పత్తులను వెతకండి...",
    cart_title: "మీ షాపింగ్ కార్ట్",
    cart_empty: "మీ కార్ట్ ఖాళీగా ఉంది",
    cart_items_total: "వస్తువుల మొత్తం",
    cart_delivery: "డెలివరీ ఛార్జీ",
    cart_grand_total: "మొత్తం బిల్లు",
    hero_title: "భారతీయ రైతుల నుండి నేరుగా రసాయన రహిత తాజా పంటలు",
    hero_cta: "తాజా పంటలు కొనండి",
    cat_vegetables: "తాజా కూరగాయలు",
    cat_fruits: "తాజా పండ్లు",
    cat_grains: "ధాన్యాలు & చిరుధాన్యాలు",
    cat_pulses: "పప్పుధాన్యాలు",
    cat_dairy: "A2 పాలు & నెయ్యి",
    cat_dry_fruits: "డ్రై ఫ్రూట్స్ & నట్స్",
  },
  hi: {
    nav_home: "होम",
    nav_products: "उत्पाद",
    nav_categories: "श्रेणियाँ",
    nav_about: "हमारे बारे में",
    nav_contact: "संपर्क करें",
    nav_cart: "कार्ट",
    nav_login: "लॉगिन",
    nav_register: "रजिस्टर",
    nav_logout: "लॉगआउट",
    btn_add: "जोड़ें",
    btn_view_cart: "कार्ट देखें",
    btn_place_order: "ऑर्डर दें",
    btn_continue_shopping: "खरीदारी जारी रखें",
    btn_clear_cart: "कार्ट खाली करें",
    btn_remove: "हटाएं",
    search_placeholder: "उत्पाद खोजें...",
    cart_title: "आपका शॉपिंग कार्ट",
    cart_empty: "आपका कार्ट खाली है",
    cart_items_total: "सामान का कुल",
    cart_delivery: "डिलीवरी शुल्क",
    cart_grand_total: "कुल राशि",
    hero_title: "भारतीय किसानों से सीधे शुद्ध, रसायन-मुक्त ताज़ा उपज",
    hero_cta: "ताज़ा उपज खरीदें",
    cat_vegetables: "ताज़ी सब्ज़ियाँ",
    cat_fruits: "ताज़े फल",
    cat_grains: "अनाज और बाजरा",
    cat_pulses: "दालें",
    cat_dairy: "A2 दूध और घी",
    cat_dry_fruits: "सूखे मेवे",
  }
};

function getCurrentLang() {
  return localStorage.getItem('f2h_lang') || 'en';
}

function t(key) {
  const lang = getCurrentLang();
  return (I18N[lang] && I18N[lang][key]) || I18N.en[key] || key;
}

function getLocalizedName(item) {
  const lang = getCurrentLang();
  if (lang === 'te') return item.name_te || item.name_en || item.name;
  if (lang === 'hi') return item.name_hi || item.name_en || item.name;
  return item.name_en || item.name;
}

function setLanguage(lang) {
  localStorage.setItem('f2h_lang', lang);
  applyTranslations();
  window.dispatchEvent(new CustomEvent('f2h:langchange', { detail: { lang } }));
}

function applyTranslations() {
  const lang = getCurrentLang();
  const sel = document.getElementById('lang-selector');
  if (sel) sel.value = lang;

  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    el.textContent = t(key);
  });
  document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
    const key = el.getAttribute('data-i18n-placeholder');
    el.setAttribute('placeholder', t(key));
  });
}

document.addEventListener('DOMContentLoaded', applyTranslations);
