# utils/translator.py

# State -> Primary official/local language code mapping
state_language_map = {
    "Andhra Pradesh": "te",
    "Arunachal Pradesh": "hi",   # diverse, fallback to Hindi
    "Assam": "as",
    "Bihar": "hi",
    "Chhattisgarh": "hi",
    "Goa": "kok",
    "Gujarat": "gu",
    "Haryana": "hi",
    "Himachal Pradesh": "hi",
    "Jharkhand": "hi",
    "Karnataka": "kn",
    "Kerala": "ml",
    "Madhya Pradesh": "hi",
    "Maharashtra": "mr",
    "Manipur": "mni",
    "Meghalaya": "en",           # Khasi & Garo omitted, fallback to English
    "Mizoram": "lus",
    "Nagaland": "en",
    "Odisha": "or",
    "Punjab": "pa",
    "Rajasthan": "hi",
    "Sikkim": "ne",
    "Tamil Nadu": "ta",
    "Telangana": "te",
    "Tripura": "bn",
    "Uttar Pradesh": "hi",
    "Uttarakhand": "hi",
    "West Bengal": "bn",
    "Delhi": "hi"

}

# Translation map: risk levels and recommendations
translation_map = {
    "hi": {
        "High": "अत्यधिक जोखिम", "Medium": "मध्यम जोखिम", "Low": "कम जोखिम",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 पेड़ लगाएं और जल निकायों को तुरंत पुनर्जीवित करें।",
        "🛠️ Implement mild conservation actions.": "🛠️ हल्के संरक्षण उपाय लागू करें।",
        "✅ Area is stable. Monitor regularly.": "✅ क्षेत्र स्थिर है। नियमित निगरानी करें।"
    },
    "kn": {
        "High": "ಅತಿಯಾದ ಅಪಾಯ", "Medium": "ಮಧ್ಯಮ ಅಪಾಯ", "Low": "ಕಡಿಮೆ ಅಪಾಯ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 ಮರಗಳನ್ನು ನೆಡಿ ಮತ್ತು ಜಲಾಶಯಗಳನ್ನು ಪುನಃಸ್ಥಾಪಿಸಿ.",
        "🛠️ Implement mild conservation actions.": "🛠️ ಲಘು ಸಂರಕ್ಷಣಾ ಕ್ರಮಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ.",
        "✅ Area is stable. Monitor regularly.": "✅ ಪ್ರದೇಶ ಸ್ಥಿರವಾಗಿದೆ. ನಿಯಮಿತವಾಗಿ ಗಮನಿಸಿ."
    },
    "ta": {
        "High": "அதிக ஆபத்து", "Medium": "நடுத்தர ஆபத்து", "Low": "குறைந்த ஆபத்து",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 மரங்களை நட்டு நீர்நிலைகளை உடனே மீட்டெடுக்கவும்.",
        "🛠️ Implement mild conservation actions.": "🛠️ லேசான பாதுகாப்பு நடவடிக்கைகளை மேற்கொள்ளவும்.",
        "✅ Area is stable. Monitor regularly.": "✅ பகுதி நிலையாக உள்ளது. தவறாமல் கண்காணிக்கவும்."
    },
    "bn": {
        "High": "উচ্চ ঝুঁকি", "Medium": "মাঝারি ঝুঁকি", "Low": "কম ঝুঁকি",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 গাছ লাগান এবং জলাশয় অবিলম্বে পুনরুদ্ধার করুন।",
        "🛠️ Implement mild conservation actions.": "🛠️ মৃদু সংরক্ষণ ব্যবস্থা গ্রহণ করুন।",
        "✅ Area is stable. Monitor regularly.": "✅ এলাকা স্থিতিশীল। নিয়মিত পর্যবেক্ষণ করুন।"
    },
    "mr": {
        "High": "उच्च धोका", "Medium": "मध्यम धोका", "Low": "कमी धोका",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 झाडे लावा आणि जलसाठे लवकर पुनर्स्थित करा.",
        "🛠️ Implement mild conservation actions.": "🛠️ सौम्य संवर्धनाच्या उपाययोजना करा.",
        "✅ Area is stable. Monitor regularly.": "✅ क्षेत्र स्थिर आहे. नियमित देखरेख ठेवा."
    },
    "te": {
        "High": "అత్యధిక ప్రమాదం", "Medium": "మధ్యస్థ ప్రమాదం", "Low": "తక్కువ ప్రమాదం",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 వృక్షాలను నాటి నీటి వనరులను తక్షణం పునరుద్ధరించండి.",
        "🛠️ Implement mild conservation actions.": "🛠️ స్వల్ప పరిరక్షణ చర్యలు అమలు చేయండి.",
        "✅ Area is stable. Monitor regularly.": "✅ ప్రాంతం స్థిరంగా ఉంది. క్రమం తప్పకుండా పర్యవేక్షించండి."
    },
    "as": {
        "High": "উচ্চ বিপদ", "Medium": "মধ্যম বিপদ", "Low": "কম বিপদ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 গছ লগাওক আৰু পানীৰ উৎস পুনৰুদ্ধাৰ কৰক।",
        "🛠️ Implement mild conservation actions.": "🛠️ মাঝারি সংৰক্ষণৰ ব্যৱস্থা লওক।",
        "✅ Area is stable. Monitor regularly.": "✅ এলাকা স্থিৰ আছে। নিয়মিত পৰ্যবেক্ষণ কৰক।"
    },
    "gu": {
        "High": "ઉચ્ચ જોખમ", "Medium": "મધ્યમ જોખમ", "Low": "નિચું જોખમ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 વૃક્ષો વાવો અને જળસ્રોતોને તાત્કાલિક પુનઃસ્થાપિત કરો.",
        "🛠️ Implement mild conservation actions.": "🛠️ નરમ સંરક્ષણ પગલાં લો.",
        "✅ Area is stable. Monitor regularly.": "✅ વિસ્તાર સ્થિર છે. નિયમિત દેખરેખ રાખો."
    },
    "ml": {
        "High": "ഉയർന്ന അപകടം", "Medium": "ഇടത്തരം അപകടം", "Low": "കുറഞ്ഞ അപകടം",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 വൃക്ഷങ്ങൾ നട്ട് ജലസ്രോതസ്സുകൾ പുനരുദ്ധരിക്കുക.",
        "🛠️ Implement mild conservation actions.": "🛠️ ചെറുതായുള്ള സംരക്ഷണ നടപടികൾ കൈക്കൊള്ളുക.",
        "✅ Area is stable. Monitor regularly.": "✅ പ്രദേശം സ്ഥിരമാണ്. പതിവായി നിരീക്ഷിക്കുക."
    },
    "or": {
        "High": "ଉଚ୍ଚ ବିପଦ", "Medium": "ମଧ୍ୟମ ବିପଦ", "Low": "ନିମ୍ନ ବିପଦ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 ଗଛ ଲଗାନ୍ତୁ ଏବଂ ଜଳସ୍ରୋତ ପୁନରୁଦ୍ଧାର କରନ୍ତୁ।",
        "🛠️ Implement mild conservation actions.": "🛠️ ମଧ୍ୟମ ସଂରକ୍ଷଣ କାର୍ଯ୍ୟଗୁଡିକ କରନ୍ତୁ।",
        "✅ Area is stable. Monitor regularly.": "✅ ଅଞ୍ଚଳ ସ୍ଥିର। ନିୟମିତ ନୀରିକ୍ଷଣ କରନ୍ତୁ।"
    },
    "pa": {
        "High": "ਉੱਚ ਜੋਖਮ", "Medium": "ਦਰਮਿਆਨਾ ਜੋਖਮ", "Low": "ਘੱਟ ਜੋਖਮ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 ਦਰੱਖਤ ਲਗਾਓ ਅਤੇ ਪਾਣੀ ਦੇ ਸਰੋਤਾਂ ਨੂੰ ਤੁਰੰਤ ਮੁੜ ਸਥਾਪਿਤ ਕਰੋ।",
        "🛠️ Implement mild conservation actions.": "🛠️ ਹਲਕੇ ਸੰਰਖਣ ਕਦਮ ਲਵੋ।",
        "✅ Area is stable. Monitor regularly.": "✅ ਖੇਤਰ ਸਥਿਰ ਹੈ। ਨਿਯਮਿਤ ਨਿਗਰਾਨੀ ਕਰੋ।"
    },
    "ne": {
        "High": "उच्च जोखिम", "Medium": "मध्यम जोखिम", "Low": "कम जोखिम",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 रुख रोप्नुहोस् र पानीका स्रोतहरू तुरुन्त पुनर्स्थापना गर्नुहोस्।",
        "🛠️ Implement mild conservation actions.": "🛠️ हल्का संरक्षणका कदम चाल्नुहोस्।",
        "✅ Area is stable. Monitor regularly.": "✅ क्षेत्र स्थिर छ। नियमित निगरानी गर्नुहोस्।"
    },
    "kok": {
        "High": "उच्च धोको", "Medium": "मध्यम धोको", "Low": "कमी धोको",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 झाड लावा आणि जलाशय पुनर्स्थापित करा.",
        "🛠️ Implement mild conservation actions.": "🛠️ सौम्य संवर्धनाची पावले घ्या.",
        "✅ Area is stable. Monitor regularly.": "✅ क्षेत्र स्थिर आसा. नियमित तपासणी करा."
    },
    "mni": {
        "High": "ꯍꯣꯡꯖꯤꯟ", "Medium": "ꯃꯤꯗꯤꯌꯥꯝ", "Low": "ꯂꯥꯢꯅꯤ",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 ꯅꯨꯡ ꯅꯥꯠꯅꯕ ꯐꯣꯡꯖꯤꯟ ꯑꯗ ꯄꯨꯅꯤ ꯍꯨꯡꯗ ꯂꯧꯡꯕ ꯇꯩ.",
        "🛠️ Implement mild conservation actions.": "🛠️ ꯑꯦꯝ ꯑꯦꯝ ꯂꯩ ꯅꯥꯡꯌꯥꯝ ꯑꯗ ꯃꯌꯦꯡ ꯍꯪꯂꯛ.",
        "✅ Area is stable. Monitor regularly.": "✅ ꯑꯦꯜ ꯑꯦꯜ ꯂꯥꯢꯅꯤ ꯑꯃꯁꯤ. ꯃꯌꯦꯡ ꯄꯨꯌꯦ ꯂꯧꯡꯗ ꯇꯩ."
    },
    "lus": {
        "High": "A hniar", "Medium": "A lêng", "Low": "A hnih",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 Leitang rawh leh tui ṭha a chhehna thawh hmasak rawh.",
        "🛠️ Implement mild conservation actions.": "🛠️ Changtlak tuipui siam thar mek tur a ni.",
        "✅ Area is stable. Monitor regularly.": "✅ Hmun hi dik a ni. Hriat reng ang che."
    },
    "en": {
        "High": "High", "Medium": "Medium", "Low": "Low",
        "🌳 Plant trees and restore water bodies urgently.": "🌳 Plant trees and restore water bodies urgently.",
        "🛠️ Implement mild conservation actions.": "🛠️ Implement mild conservation actions.",
        "✅ Area is stable. Monitor regularly.": "✅ Area is stable. Monitor regularly."
    }
}

def translate_to_regional(state, risk_level, recommendation):
    lang = state_language_map.get(state, "en")
    translations = translation_map.get(lang, {})
    return (
        translations.get(risk_level, risk_level),
        translations.get(recommendation, recommendation)
    )
