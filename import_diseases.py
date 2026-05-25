"""
import_diseases.py
------------------
Imports all 42 crop disease entries into the database.
Maps each disease to its dataset folder name.
Run ONCE: python import_diseases.py
"""

import sqlite3
from config import Config


def get_db():
    db = sqlite3.connect(Config.DATABASE)
    db.row_factory = sqlite3.Row
    return db


def import_diseases():
    db = get_db()

    # Create table if not exists
    db.execute('''
        CREATE TABLE IF NOT EXISTS crop_diseases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name TEXT NOT NULL,
            disease_name_hi TEXT,
            category TEXT,
            affected_crops TEXT,
            kaggle_folder TEXT,
            symptoms TEXT,
            symptoms_hi TEXT,
            cause TEXT,
            solution TEXT,
            solution_hi TEXT,
            prevention TEXT,
            prevention_hi TEXT
        )
    ''')

    count = db.execute("SELECT COUNT(*) FROM crop_diseases").fetchone()[0]
    if count > 0:
        print(f"Already has {count} diseases. Skipping.")
        db.close()
        return

    diseases = [
        {
            'disease_name': 'Cotton American Bollworm',
            'disease_name_hi': 'कपास अमेरिकी बॉलवर्म',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_american_bollworm',
            'symptoms': 'Holes in bolls and squares. Larvae feed inside bolls causing damage. Frass visible near entry holes. Premature boll dropping.',
            'symptoms_hi': 'टिंडों और स्क्वायर में छेद। लार्वा टिंडों के अंदर खाकर नुकसान करता है। प्रवेश छेद के पास मल दिखाई देता है।',
            'cause': 'Helicoverpa armigera moth larvae',
            'solution': 'Install pheromone traps at 5/hectare. Spray Emamectin Benzoate 5% SG at 0.4g/litre. Use NPV (Nuclear Polyhedrosis Virus) biological control. Hand pick and destroy larvae.',
            'solution_hi': 'फेरोमोन ट्रैप 5/हेक्टेयर लगाएं। इमामेक्टिन बेंजोएट 5% SG 0.4 ग्राम/लीटर छिड़काव। NPV जैविक नियंत्रण करें। लार्वा हाथ से चुनकर नष्ट करें।',
            'prevention': 'Early sowing. Use Bt cotton varieties. Crop rotation with non-host crops. Deep ploughing after harvest to destroy pupae.',
            'prevention_hi': 'जल्दी बुवाई करें। Bt कपास किस्में लगाएं। गैर-मेजबान फसलों के साथ फसल चक्र। कटाई के बाद गहरी जुताई।'
        },
        {
            'disease_name': 'Cotton Anthracnose',
            'disease_name_hi': 'कपास एन्थ्रेक्नोज',
            'category': 'Fungal Disease',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_anthracnose',
            'symptoms': 'Small reddish-brown spots on leaves and bolls. Spots enlarge and develop dark centers. Premature defoliation. Boll rot with pink spore masses.',
            'symptoms_hi': 'पत्तियों और टिंडों पर छोटे लाल-भूरे धब्बे। धब्बे बढ़कर गहरे केंद्र विकसित करते हैं। समय से पहले पत्ती गिरना।',
            'cause': 'Colletotrichum gossypii fungus',
            'solution': 'Spray Mancozeb 75% WP at 2.5g/litre. Apply Carbendazim 50% WP at 1g/litre. Remove and burn infected plant parts.',
            'solution_hi': 'मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर छिड़काव। कार्बेंडाज़िम 50% WP 1 ग्राम/लीटर लगाएं। संक्रमित भागों को हटाकर जलाएं।',
            'prevention': 'Use disease-free certified seeds. Treat seeds with Thiram at 3g/kg. Maintain proper plant spacing. Avoid overhead irrigation.',
            'prevention_hi': 'रोग-मुक्त प्रमाणित बीज उपयोग करें। बीज उपचार थिरम 3 ग्राम/किलो। उचित पौध दूरी रखें।'
        },
        {
            'disease_name': 'Cotton Aphid',
            'disease_name_hi': 'कपास माहू',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_aphid',
            'symptoms': 'Curling and yellowing of leaves. Sticky honeydew on leaves. Black sooty mold growth. Stunted plant growth. Colony of small green insects on undersides of leaves.',
            'symptoms_hi': 'पत्तियों का मुड़ना और पीला पड़ना। पत्तियों पर चिपचिपा शहद जैसा पदार्थ। काला कालिख फफूंद। पौधे की वृद्धि रुकना।',
            'cause': 'Aphis gossypii (sap-sucking insect)',
            'solution': 'Spray Imidacloprid 17.8% SL at 0.3ml/litre. Use neem oil 5ml/litre as organic option. Spray Dimethoate 30% EC at 1.7ml/litre for severe infestation.',
            'solution_hi': 'इमिडाक्लोप्रिड 17.8% SL 0.3 मिली/लीटर छिड़काव। नीम तेल 5 मिली/लीटर जैविक विकल्प। गंभीर संक्रमण में डाइमेथोएट 30% EC 1.7 मिली/लीटर।',
            'prevention': 'Install yellow sticky traps. Encourage natural predators like ladybird beetles. Avoid excess nitrogen fertilizer. Regular field monitoring.',
            'prevention_hi': 'पीले चिपचिपे जाल लगाएं। लेडीबर्ड बीटल जैसे प्राकृतिक शिकारियों को प्रोत्साहित करें। अत्यधिक नाइट्रोजन से बचें।'
        },
        {
            'disease_name': 'Cotton Bacterial Blight',
            'disease_name_hi': 'कपास जीवाणु झुलसा',
            'category': 'Bacterial Disease',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_bacterial_blight',
            'symptoms': 'Angular water-soaked spots on leaves. Spots turn brown to black. Vein blackening (black arm). Boll rot with bacterial ooze.',
            'symptoms_hi': 'पत्तियों पर कोणीय पानी भरे धब्बे। धब्बे भूरे से काले हो जाते हैं। नस काली पड़ना (ब्लैक आर्म)। टिंडा सड़न।',
            'cause': 'Xanthomonas citri pv. malvacearum bacteria',
            'solution': 'Spray Streptocycline 0.01% + Copper Oxychloride 0.3%. Remove and destroy infected plants. Apply Bordeaux mixture 1%.',
            'solution_hi': 'स्ट्रेप्टोसाइक्लिन 0.01% + कॉपर ऑक्सीक्लोराइड 0.3% छिड़काव। संक्रमित पौधे हटाकर नष्ट करें। बोर्डो मिश्रण 1% लगाएं।',
            'prevention': 'Use resistant varieties. Acid delinting of seeds. Crop rotation for 2-3 years. Avoid working in wet fields.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। बीज का अम्ल उपचार। 2-3 साल फसल चक्र। गीले खेत में काम से बचें।'
        },
        {
            'disease_name': 'Cotton Bollworm',
            'disease_name_hi': 'कपास बॉलवर्म',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_bollworm',
            'symptoms': 'Bore holes in bolls and squares. Larvae inside bolls eating seeds and lint. Damaged bolls fail to open properly. Reduced yield.',
            'symptoms_hi': 'टिंडों और स्क्वायर में छेद। लार्वा टिंडों के अंदर बीज और रेशा खाता है। क्षतिग्रस्त टिंडे ठीक से नहीं खुलते।',
            'cause': 'Earias vittella and Earias insulana moths',
            'solution': 'Spray Quinalphos 25% EC at 2ml/litre. Use Spinosad 45% SC at 0.3ml/litre. Install pheromone traps. Collect and destroy damaged bolls.',
            'solution_hi': 'क्विनालफॉस 25% EC 2 मिली/लीटर छिड़काव। स्पिनोसैड 45% SC 0.3 मिली/लीटर। फेरोमोन ट्रैप लगाएं। क्षतिग्रस्त टिंडे इकट्ठे करके नष्ट करें।',
            'prevention': 'Timely sowing. Use Bt cotton. Remove alternate host plants. Deep summer ploughing.',
            'prevention_hi': 'समय पर बुवाई। Bt कपास उपयोग करें। वैकल्पिक मेजबान पौधे हटाएं। गर्मी में गहरी जुताई।'
        },
        {
            'disease_name': 'Cotton Boll Rot',
            'disease_name_hi': 'कपास टिंडा सड़न',
            'category': 'Fungal Disease',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_boll_rot',
            'symptoms': 'Bolls turn brown and soft. Fungal growth visible on bolls. Bolls fail to open. Foul smell from rotting bolls. Lint discoloration.',
            'symptoms_hi': 'टिंडे भूरे और नरम हो जाते हैं। टिंडों पर फफूंद वृद्धि दिखाई देती है। टिंडे खुल नहीं पाते। सड़ती बदबू।',
            'cause': 'Multiple fungi including Aspergillus, Fusarium, and Rhizopus',
            'solution': 'Spray Copper Oxychloride 50% WP at 3g/litre. Apply Mancozeb 75% WP at 2.5g/litre. Remove and destroy infected bolls immediately.',
            'solution_hi': 'कॉपर ऑक्सीक्लोराइड 50% WP 3 ग्राम/लीटर छिड़काव। मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर। संक्रमित टिंडे तुरंत हटाकर नष्ट करें।',
            'prevention': 'Ensure proper drainage. Avoid excess irrigation during boll formation. Maintain proper spacing. Control bollworm to prevent entry wounds.',
            'prevention_hi': 'उचित जल निकास सुनिश्चित करें। टिंडा बनने के दौरान अत्यधिक सिंचाई से बचें। उचित दूरी रखें।'
        },
        {
            'disease_name': 'Cotton Leaf Curl',
            'disease_name_hi': 'कपास पत्ती मरोड़',
            'category': 'Viral Disease',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_leaf_curl',
            'symptoms': 'Upward or downward curling of leaves. Thickening of leaf veins. Leaf enations (outgrowths) on underside. Stunted plant growth. Reduced boll formation.',
            'symptoms_hi': 'पत्तियों का ऊपर या नीचे मुड़ना। पत्ती की नसों का मोटा होना। पत्ती के नीचे उभार। पौधे की वृद्धि रुकना।',
            'cause': 'Cotton Leaf Curl Virus (CLCuV) transmitted by whitefly',
            'solution': 'Control whitefly vector with Thiamethoxam 25% WG at 0.3g/litre. Uproot and destroy infected plants. No direct cure for viral disease.',
            'solution_hi': 'थायमेथोक्सम 25% WG 0.3 ग्राम/लीटर से सफेद मक्खी नियंत्रण। संक्रमित पौधे उखाड़कर नष्ट करें। वायरल रोग का सीधा इलाज नहीं।',
            'prevention': 'Use CLCuV resistant varieties. Early sowing to escape whitefly peak. Install yellow sticky traps. Avoid late sowing.',
            'prevention_hi': 'CLCuV प्रतिरोधी किस्में लगाएं। सफेद मक्खी चरम से बचने के लिए जल्दी बुवाई। पीले चिपचिपे जाल लगाएं।'
        },
        {
            'disease_name': 'Cotton Mealy Bug',
            'disease_name_hi': 'कपास मिलीबग',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_mealy_bug',
            'symptoms': 'White cottony masses on stems, leaves, and bolls. Stunted and bushy growth. Sooty mold on honeydew secretions. Distorted plant parts.',
            'symptoms_hi': 'तनों, पत्तियों और टिंडों पर सफेद रुई जैसा पदार्थ। बौनी और झाड़ीदार वृद्धि। शहद स्राव पर काली फफूंद।',
            'cause': 'Phenacoccus solenopsis (sap-sucking pest)',
            'solution': 'Spray Profenophos 50% EC at 2ml/litre. Use Neem oil 2% spray. Release Cryptolaemus montrouzieri (predatory beetle) as biological control.',
            'solution_hi': 'प्रोफेनोफॉस 50% EC 2 मिली/लीटर छिड़काव। नीम तेल 2% स्प्रे। जैविक नियंत्रण के लिए क्रिप्टोलेमस बीटल छोड़ें।',
            'prevention': 'Destroy crop residues after harvest. Control ant colonies that protect mealy bugs. Regular field scouting. Avoid over-fertilization with nitrogen.',
            'prevention_hi': 'कटाई के बाद फसल अवशेष नष्ट करें। मिलीबग की रक्षा करने वाली चींटियों को नियंत्रित करें। नियमित निगरानी।'
        },
        {
            'disease_name': 'Cotton Pink Bollworm',
            'disease_name_hi': 'कपास गुलाबी बॉलवर्म',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_pink_bollworm',
            'symptoms': 'Rosetted flowers (petals stuck together). Double seeds (two seeds stuck). Pink larvae inside bolls. Holes at base of bolls. Stained lint.',
            'symptoms_hi': 'गुलाबी फूल (पंखुड़ियां चिपकी हुई)। जुड़े हुए बीज। टिंडों के अंदर गुलाबी लार्वा। टिंडों के आधार पर छेद।',
            'cause': 'Pectinophora gossypiella moth larvae',
            'solution': 'Install pheromone traps at 5/hectare for monitoring. Spray Quinalphos 25% EC at 2ml/litre. Mass trapping with 40 traps/hectare. Destroy crop residues after picking.',
            'solution_hi': 'निगरानी के लिए 5/हेक्टेयर फेरोमोन ट्रैप लगाएं। क्विनालफॉस 25% EC 2 मिली/लीटर छिड़काव। 40 ट्रैप/हेक्टेयर मास ट्रैपिंग।',
            'prevention': 'Timely picking of bolls. Use Bt cotton with Bollgard-II. Avoid late season crop. Destroy crop stalks by shredding.',
            'prevention_hi': 'समय पर टिंडे तोड़ें। बॉलगार्ड-II Bt कपास उपयोग करें। देर की फसल से बचें। तने काटकर नष्ट करें।'
        },
        {
            'disease_name': 'Cotton Red Bug',
            'disease_name_hi': 'कपास लाल बग',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_red_bug',
            'symptoms': 'Red-colored bugs on open bolls. Staining of lint to yellow-brown. Oily spots on seeds. Reduced seed germination. Lower grade cotton.',
            'symptoms_hi': 'खुले टिंडों पर लाल रंग के कीड़े। रेशे पर पीला-भूरा दाग। बीजों पर तैलीय धब्बे। बीज अंकुरण में कमी।',
            'cause': 'Dysdercus koenigii (red cotton bug)',
            'solution': 'Dust with Malathion 5% at 25 kg/hectare. Spray Lambda-cyhalothrin 5% EC at 1ml/litre. Collect and destroy bugs manually.',
            'solution_hi': 'मैलाथियॉन 5% 25 किलो/हेक्टेयर धूल। लैम्बडा-साइहैलोथ्रिन 5% EC 1 मिली/लीटर छिड़काव। कीड़े हाथ से इकट्ठे करके नष्ट करें।',
            'prevention': 'Timely picking of open bolls. Remove alternate host plants like hollyhock. Clean cultivation around fields.',
            'prevention_hi': 'खुले टिंडे समय पर तोड़ें। गुलखैरा जैसे वैकल्पिक मेजबान पौधे हटाएं। खेत के आसपास साफ खेती।'
        },
        {
            'disease_name': 'Cotton Thrips',
            'disease_name_hi': 'कपास थ्रिप्स',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_thrips',
            'symptoms': 'Silvery patches on leaves. Upward leaf curling. Brown leaf edges. Tiny elongated insects visible under magnification. Reduced leaf size.',
            'symptoms_hi': 'पत्तियों पर चांदी जैसे धब्बे। पत्ती ऊपर की ओर मुड़ना। भूरे पत्ती किनारे। सूक्ष्म लम्बे कीड़े दिखाई देते हैं।',
            'cause': 'Thrips tabaci (tiny sap-sucking insects)',
            'solution': 'Spray Fipronil 5% SC at 1.5ml/litre. Use Thiamethoxam 25% WG at 0.3g/litre. Neem oil 5ml/litre as organic option.',
            'solution_hi': 'फिप्रोनिल 5% SC 1.5 मिली/लीटर छिड़काव। थायमेथोक्सम 25% WG 0.3 ग्राम/लीटर। नीम तेल 5 मिली/लीटर जैविक विकल्प।',
            'prevention': 'Seed treatment with Imidacloprid. Install blue sticky traps. Avoid excess nitrogen. Intercropping with maize.',
            'prevention_hi': 'इमिडाक्लोप्रिड से बीज उपचार। नीले चिपचिपे जाल लगाएं। अत्यधिक नाइट्रोजन से बचें। मक्का के साथ अंतरफसल।'
        },
        {
            'disease_name': 'Cotton Whitefly',
            'disease_name_hi': 'कपास सफेद मक्खी',
            'category': 'Pest',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'cotton_whitefly',
            'symptoms': 'Tiny white flies on leaf undersides. Sticky honeydew on leaves. Black sooty mold. Yellowing and premature leaf drop. Vector for leaf curl virus.',
            'symptoms_hi': 'पत्ती के नीचे छोटी सफेद मक्खियां। पत्तियों पर चिपचिपा शहद। काली कालिख फफूंद। पीलापन और समय से पहले पत्ती गिरना।',
            'cause': 'Bemisia tabaci (sap-sucking pest and virus vector)',
            'solution': 'Spray Diafenthiuron 50% WP at 1.2g/litre. Use Spiromesifen 22.9% SC at 0.5ml/litre. Neem oil 1% spray for early stage.',
            'solution_hi': 'डायफेंथियूरॉन 50% WP 1.2 ग्राम/लीटर छिड़काव। स्पाइरोमेसिफेन 22.9% SC 0.5 मिली/लीटर। शुरुआती अवस्था में नीम तेल 1%।',
            'prevention': 'Install yellow sticky traps at 12/hectare. Avoid planting near other whitefly host crops. Use resistant varieties. Avoid late sowing.',
            'prevention_hi': '12/हेक्टेयर पीले चिपचिपे जाल लगाएं। सफेद मक्खी मेजबान फसलों के पास न लगाएं। प्रतिरोधी किस्में उपयोग करें।'
        },
        {
            'disease_name': 'Army Worm',
            'disease_name_hi': 'सैनिक कीड़ा',
            'category': 'Pest',
            'affected_crops': 'Cotton, Maize, Rice, Wheat, Sugarcane',
            'kaggle_folder': 'general_army_worm',
            'symptoms': 'Skeletonized leaves (only veins remain). Larvae march in groups across fields. Severe defoliation overnight. Ear damage in maize. Head clipping in wheat.',
            'symptoms_hi': 'पत्तियों का कंकाल बनना (केवल नसें बचती हैं)। लार्वा समूह में खेत में चलते हैं। रात भर में गंभीर पत्ती नुकसान।',
            'cause': 'Spodoptera frugiperda (Fall Armyworm) or Mythimna separata',
            'solution': 'Spray Emamectin Benzoate 5% SG at 0.4g/litre. Use Chlorantraniliprole 18.5% SC at 0.4ml/litre. Apply Spinosad 45% SC at 0.3ml/litre.',
            'solution_hi': 'इमामेक्टिन बेंजोएट 5% SG 0.4 ग्राम/लीटर छिड़काव। क्लोरेंट्रानिलिप्रोल 18.5% SC 0.4 मिली/लीटर। स्पिनोसैड 45% SC 0.3 मिली/लीटर।',
            'prevention': 'Early detection through pheromone traps. Deep ploughing to expose pupae. Bird perches in fields. Intercropping to confuse pest.',
            'prevention_hi': 'फेरोमोन ट्रैप से जल्दी पहचान। प्यूपा को उजागर करने के लिए गहरी जुताई। खेत में पक्षी बैठक। अंतरफसल।'
        },
        {
            'disease_name': 'General Wilt',
            'disease_name_hi': 'सामान्य म्लानि',
            'category': 'Fungal Disease',
            'affected_crops': 'Cotton, Sugarcane, Multiple Crops',
            'kaggle_folder': 'general_wilt',
            'symptoms': 'Wilting of entire plant or branches. Yellowing of lower leaves first. Brown discoloration of vascular tissue. Plant death. Roots may show rot.',
            'symptoms_hi': 'पूरे पौधे या शाखाओं का मुरझाना। पहले निचली पत्तियों का पीलापन। संवहनी ऊतक का भूरा रंग। पौधे की मृत्यु।',
            'cause': 'Fusarium oxysporum or Verticillium dahliae fungi',
            'solution': 'Apply Trichoderma viride in soil at 2.5 kg/hectare. Drench with Carbendazim 1g/litre. Uproot and destroy wilted plants.',
            'solution_hi': 'ट्राइकोडर्मा विरिडी 2.5 किलो/हेक्टेयर मिट्टी में डालें। कार्बेंडाज़िम 1 ग्राम/लीटर ड्रेंच। मुरझाए पौधे उखाड़कर नष्ट करें।',
            'prevention': 'Use resistant varieties. Crop rotation with cereals. Soil solarization in summer. Balanced fertilizer use.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। अनाज के साथ फसल चक्र। गर्मी में मिट्टी सोलराइजेशन। संतुलित खाद उपयोग।'
        },
        {
            'disease_name': 'Healthy Cotton',
            'disease_name_hi': 'स्वस्थ कपास',
            'category': 'Healthy',
            'affected_crops': 'Cotton',
            'kaggle_folder': 'healthy_cotton',
            'symptoms': 'No disease symptoms. Green healthy leaves. Normal boll development. Good plant vigor.',
            'symptoms_hi': 'कोई रोग लक्षण नहीं। हरी स्वस्थ पत्तियां। सामान्य टिंडा विकास। अच्छी पौध शक्ति।',
            'cause': 'No disease - healthy plant',
            'solution': 'Continue good agricultural practices. Maintain proper irrigation and fertilization.',
            'solution_hi': 'अच्छी कृषि पद्धतियां जारी रखें। उचित सिंचाई और खाद बनाए रखें।',
            'prevention': 'Regular monitoring. Balanced nutrition. Proper spacing.',
            'prevention_hi': 'नियमित निगरानी। संतुलित पोषण। उचित दूरी।'
        },
        {
            'disease_name': 'Healthy Maize',
            'disease_name_hi': 'स्वस्थ मक्का',
            'category': 'Healthy',
            'affected_crops': 'Maize',
            'kaggle_folder': 'healthy_maize',
            'symptoms': 'No disease symptoms. Green healthy leaves. Normal ear development. Strong stalks.',
            'symptoms_hi': 'कोई रोग लक्षण नहीं। हरी स्वस्थ पत्तियां। सामान्य भुट्टा विकास। मजबूत तने।',
            'cause': 'No disease - healthy plant',
            'solution': 'Continue good agricultural practices.',
            'solution_hi': 'अच्छी कृषि पद्धतियां जारी रखें।',
            'prevention': 'Regular monitoring. Balanced nutrition.',
            'prevention_hi': 'नियमित निगरानी। संतुलित पोषण।'
        },
        {
            'disease_name': 'Healthy Sugarcane',
            'disease_name_hi': 'स्वस्थ गन्ना',
            'category': 'Healthy',
            'affected_crops': 'Sugarcane',
            'kaggle_folder': 'healthy_sugarcane',
            'symptoms': 'No disease symptoms. Green healthy leaves. Normal cane development. Good tillering.',
            'symptoms_hi': 'कोई रोग लक्षण नहीं। हरी स्वस्थ पत्तियां। सामान्य गन्ना विकास। अच्छी किल्लाबंदी।',
            'cause': 'No disease - healthy plant',
            'solution': 'Continue good agricultural practices.',
            'solution_hi': 'अच्छी कृषि पद्धतियां जारी रखें।',
            'prevention': 'Regular monitoring. Balanced nutrition.',
            'prevention_hi': 'नियमित निगरानी। संतुलित पोषण।'
        },
        {
            'disease_name': 'Healthy Wheat',
            'disease_name_hi': 'स्वस्थ गेहूं',
            'category': 'Healthy',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'healthy_wheat',
            'symptoms': 'No disease symptoms. Green healthy leaves. Normal ear development. Good tillering.',
            'symptoms_hi': 'कोई रोग लक्षण नहीं। हरी स्वस्थ पत्तियां। सामान्य बाली विकास। अच्छी किल्लाबंदी।',
            'cause': 'No disease - healthy plant',
            'solution': 'Continue good agricultural practices.',
            'solution_hi': 'अच्छी कृषि पद्धतियां जारी रखें।',
            'prevention': 'Regular monitoring. Balanced nutrition.',
            'prevention_hi': 'नियमित निगरानी। संतुलित पोषण।'
        },
        {
            'disease_name': 'Maize Common Rust',
            'disease_name_hi': 'मक्का सामान्य रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Maize',
            'kaggle_folder': 'maize_common_rust',
            'symptoms': 'Small oval to elongated brown pustules on both leaf surfaces. Pustules produce powdery brown spores. Severe cases cause leaf drying.',
            'symptoms_hi': 'दोनों पत्ती सतहों पर छोटे अंडाकार भूरे फफोले। फफोलों से भूरे बीजाणु निकलते हैं। गंभीर मामलों में पत्ती सूखना।',
            'cause': 'Puccinia sorghi fungus',
            'solution': 'Spray Mancozeb 75% WP at 2.5g/litre. Apply Propiconazole 25% EC at 1ml/litre. Two sprays at 10-day interval.',
            'solution_hi': 'मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर छिड़काव। प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर। 10 दिन के अंतराल पर दो छिड़काव।',
            'prevention': 'Use rust resistant hybrids. Early planting. Avoid excess nitrogen. Remove volunteer corn plants.',
            'prevention_hi': 'रतुआ प्रतिरोधी संकर किस्में लगाएं। जल्दी बुवाई। अत्यधिक नाइट्रोजन से बचें।'
        },
        {
            'disease_name': 'Maize Ear Rot',
            'disease_name_hi': 'मक्का भुट्टा सड़न',
            'category': 'Fungal Disease',
            'affected_crops': 'Maize',
            'kaggle_folder': 'maize_ear_rot',
            'symptoms': 'White to pink mold on ear and kernels. Kernels turn brown and soft. Musty smell from infected ears. Reduced grain quality. Mycotoxin contamination.',
            'symptoms_hi': 'भुट्टे और दानों पर सफेद से गुलाबी फफूंद। दाने भूरे और नरम हो जाते हैं। संक्रमित भुट्टों से बासी गंध।',
            'cause': 'Fusarium verticillioides or Aspergillus flavus fungi',
            'solution': 'No effective chemical treatment after infection. Harvest early to prevent spread. Dry grain quickly to below 14% moisture.',
            'solution_hi': 'संक्रमण के बाद प्रभावी रासायनिक उपचार नहीं। फैलने से रोकने के लिए जल्दी कटाई। अनाज को 14% नमी से नीचे सुखाएं।',
            'prevention': 'Use resistant hybrids. Control ear borers. Harvest at proper maturity. Proper storage conditions.',
            'prevention_hi': 'प्रतिरोधी संकर किस्में उपयोग करें। भुट्टा बेधक नियंत्रण। उचित परिपक्वता पर कटाई। उचित भंडारण।'
        },
        {
            'disease_name': 'Maize Fall Armyworm',
            'disease_name_hi': 'मक्का फॉल आर्मीवर्म',
            'category': 'Pest',
            'affected_crops': 'Maize',
            'kaggle_folder': 'maize_fall_armyworm',
            'symptoms': 'Ragged feeding damage on leaves. Presence of frass in leaf whorl. Larvae with inverted Y mark on head. Windowpane effect on leaves. Ear damage.',
            'symptoms_hi': 'पत्तियों पर अनियमित खाने का नुकसान। पत्ती भंवर में मल की उपस्थिति। सिर पर उल्टा Y चिह्न वाला लार्वा।',
            'cause': 'Spodoptera frugiperda moth larvae',
            'solution': 'Spray Emamectin Benzoate 5% SG at 0.4g/litre. Apply Chlorantraniliprole 18.5% SC at 0.4ml/litre. Apply poison bait with rice bran + jaggery + Thiodicarb.',
            'solution_hi': 'इमामेक्टिन बेंजोएट 5% SG 0.4 ग्राम/लीटर छिड़काव। क्लोरेंट्रानिलिप्रोल 18.5% SC 0.4 मिली/लीटर। जहरीला चारा लगाएं।',
            'prevention': 'Early sowing. Pheromone traps at 5/hectare. Intercropping with pulses. Release Trichogramma egg parasitoids.',
            'prevention_hi': 'जल्दी बुवाई। 5/हेक्टेयर फेरोमोन ट्रैप। दालों के साथ अंतरफसल। ट्राइकोग्रामा अंडा परजीवी छोड़ें।'
        },
        {
            'disease_name': 'Maize Grey Leaf Spot',
            'disease_name_hi': 'मक्का भूरा पत्ती धब्बा',
            'category': 'Fungal Disease',
            'affected_crops': 'Maize',
            'kaggle_folder': 'maize_grey_leaf_spot',
            'symptoms': 'Rectangular grey to tan lesions between leaf veins. Lesions run parallel to veins. Severe infection causes premature leaf death. Reduced grain filling.',
            'symptoms_hi': 'पत्ती नसों के बीच आयताकार भूरे धब्बे। धब्बे नसों के समानांतर चलते हैं। गंभीर संक्रमण से पत्ती जल्दी मरती है।',
            'cause': 'Cercospora zeae-maydis fungus',
            'solution': 'Spray Propiconazole 25% EC at 1ml/litre. Apply Azoxystrobin 23% SC at 1ml/litre at first symptoms. Two sprays at 15-day interval.',
            'solution_hi': 'प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। पहले लक्षणों पर एज़ोक्सिस्ट्रोबिन 23% SC 1 मिली/लीटर। 15 दिन के अंतराल पर दो छिड़काव।',
            'prevention': 'Crop rotation with non-host crops. Tillage to bury crop residues. Use resistant hybrids. Balanced fertilization.',
            'prevention_hi': 'गैर-मेजबान फसलों के साथ फसल चक्र। फसल अवशेषों को दबाने के लिए जुताई। प्रतिरोधी संकर किस्में।'
        },
        {
            'disease_name': 'Maize Stem Borer',
            'disease_name_hi': 'मक्का तना छेदक',
            'category': 'Pest',
            'affected_crops': 'Maize',
            'kaggle_folder': 'maize_stem_borer',
            'symptoms': 'Shot holes in leaves (rows of holes). Dead heart in young plants. Bore holes in stems with frass. Broken tassels. Lodging of plants.',
            'symptoms_hi': 'पत्तियों में छोटे छेद (छेदों की पंक्तियां)। छोटे पौधों में डेड हार्ट। तनों में छेद और मल। टूटे हुए नर फूल।',
            'cause': 'Chilo partellus moth larvae',
            'solution': 'Apply Carbofuran 3G granules at 8-10 kg/hectare in leaf whorl. Spray Chlorantraniliprole 18.5% SC at 0.4ml/litre. Release Trichogramma chilonis.',
            'solution_hi': 'कार्बोफ्यूरॉन 3G दाने 8-10 किलो/हेक्टेयर पत्ती भंवर में डालें। क्लोरेंट्रानिलिप्रोल 18.5% SC 0.4 मिली/लीटर छिड़काव।',
            'prevention': 'Early sowing. Destroy crop stubbles after harvest. Light trap installation. Intercropping with cowpea.',
            'prevention_hi': 'जल्दी बुवाई। कटाई के बाद ठूंठ नष्ट करें। लाइट ट्रैप लगाएं। लोबिया के साथ अंतरफसल।'
        },
        {
            'disease_name': 'Rice Bacterial Blight',
            'disease_name_hi': 'धान जीवाणु झुलसा',
            'category': 'Bacterial Disease',
            'affected_crops': 'Rice',
            'kaggle_folder': 'rice_bacterial_blight',
            'symptoms': 'Water-soaked streaks on leaf margins. Leaves turn white then grey. Milky bacterial ooze from cut leaves. Entire leaves dry up. Kresek phase in seedlings.',
            'symptoms_hi': 'पत्ती किनारों पर पानी भरी धारियां। पत्तियां सफेद फिर भूरी होती हैं। कटी पत्तियों से दूधिया जीवाणु रिसाव।',
            'cause': 'Xanthomonas oryzae pv. oryzae bacteria',
            'solution': 'Spray Streptocycline 0.01% + Copper Oxychloride 0.25%. Drain excess water from fields. Apply Pseudomonas fluorescens as biocontrol.',
            'solution_hi': 'स्ट्रेप्टोसाइक्लिन 0.01% + कॉपर ऑक्सीक्लोराइड 0.25% छिड़काव। खेत से अतिरिक्त पानी निकालें।',
            'prevention': 'Use resistant varieties like Improved Samba Mahsuri. Avoid excess nitrogen. Balanced NPK use. Clean seed source.',
            'prevention_hi': 'इम्प्रूव्ड सांबा महसूरी जैसी प्रतिरोधी किस्में उपयोग करें। अत्यधिक नाइट्रोजन से बचें।'
        },
        {
            'disease_name': 'Rice Blast',
            'disease_name_hi': 'धान ब्लास्ट',
            'category': 'Fungal Disease',
            'affected_crops': 'Rice',
            'kaggle_folder': 'rice_blast',
            'symptoms': 'Diamond-shaped spots with grey center on leaves. Neck blast causes panicle breakage. Node blast at stem nodes. White heads (empty panicles).',
            'symptoms_hi': 'पत्तियों पर भूरे केंद्र वाले हीरे आकार के धब्बे। गर्दन ब्लास्ट से बाली टूटना। तने की गांठों पर ब्लास्ट। सफेद बालियां।',
            'cause': 'Magnaporthe oryzae (Pyricularia oryzae) fungus',
            'solution': 'Spray Tricyclazole 75% WP at 0.6g/litre. Apply Isoprothiolane 40% EC at 1.5ml/litre. Two sprays at heading stage.',
            'solution_hi': 'ट्राइसाइक्लाज़ोल 75% WP 0.6 ग्राम/लीटर छिड़काव। आइसोप्रोथियोलेन 40% EC 1.5 मिली/लीटर। बाली निकलने पर दो छिड़काव।',
            'prevention': 'Use resistant varieties. Avoid excess nitrogen. Maintain proper spacing. Silicon application increases resistance.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। अत्यधिक नाइट्रोजन से बचें। उचित दूरी रखें। सिलिकॉन प्रतिरोधकता बढ़ाता है।'
        },
        {
            'disease_name': 'Rice Brown Spot',
            'disease_name_hi': 'धान भूरा धब्बा',
            'category': 'Fungal Disease',
            'affected_crops': 'Rice',
            'kaggle_folder': 'rice_brown_spot',
            'symptoms': 'Oval brown spots with grey center on leaves. Spots also on glumes and panicle. Poor grain filling. Associated with nutrient deficiency.',
            'symptoms_hi': 'पत्तियों पर भूरे केंद्र वाले अंडाकार भूरे धब्बे। ग्लूम और बाली पर भी धब्बे। खराब दाना भराव।',
            'cause': 'Bipolaris oryzae (Helminthosporium oryzae) fungus',
            'solution': 'Spray Mancozeb 75% WP at 2.5g/litre. Apply Propiconazole 25% EC at 1ml/litre. Correct potassium deficiency with MOP.',
            'solution_hi': 'मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर छिड़काव। प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर। MOP से पोटाश की कमी दूर करें।',
            'prevention': 'Balanced fertilizer application. Seed treatment with Carbendazim 2g/kg. Use healthy certified seeds.',
            'prevention_hi': 'संतुलित खाद उपयोग। कार्बेंडाज़िम 2 ग्राम/किलो से बीज उपचार। स्वस्थ प्रमाणित बीज उपयोग करें।'
        },
        {
            'disease_name': 'Rice Leaf Smut',
            'disease_name_hi': 'धान पत्ती कंड',
            'category': 'Fungal Disease',
            'affected_crops': 'Rice',
            'kaggle_folder': 'rice_leaf_smut',
            'symptoms': 'Small black powdery spots on leaves. Angular black spots between veins. Leaves may appear dirty black. Mild infection with minimal yield loss.',
            'symptoms_hi': 'पत्तियों पर छोटे काले चूर्ण धब्बे। नसों के बीच कोणीय काले धब्बे। पत्तियां गंदी काली दिखाई देती हैं।',
            'cause': 'Entyloma oryzae fungus',
            'solution': 'Spray Mancozeb 75% WP at 2.5g/litre. Apply Copper Oxychloride 50% WP at 3g/litre if severe.',
            'solution_hi': 'मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर छिड़काव। गंभीर होने पर कॉपर ऑक्सीक्लोराइड 50% WP 3 ग्राम/लीटर।',
            'prevention': 'Use disease-free seeds. Balanced nitrogen application. Remove crop debris.',
            'prevention_hi': 'रोग-मुक्त बीज उपयोग करें। संतुलित नाइट्रोजन। फसल अवशेष हटाएं।'
        },
        {
            'disease_name': 'Rice Tungro',
            'disease_name_hi': 'धान टुंग्रो',
            'category': 'Viral Disease',
            'affected_crops': 'Rice',
            'kaggle_folder': 'rice_tungro',
            'symptoms': 'Yellow to orange discoloration of leaves from tip. Stunted plant growth. Reduced tillering. Delayed flowering. Incomplete panicle emergence.',
            'symptoms_hi': 'पत्तियों के सिरे से पीला से नारंगी रंग बदलना। पौधे की वृद्धि रुकना। कम किल्ले। विलंबित फूल आना।',
            'cause': 'Rice Tungro Bacilliform Virus (RTBV) + Rice Tungro Spherical Virus (RTSV), transmitted by green leafhopper',
            'solution': 'No direct cure for viral disease. Control green leafhopper vector with Thiamethoxam 25% WG at 0.2g/litre. Uproot and destroy infected hills.',
            'solution_hi': 'वायरल रोग का सीधा इलाज नहीं। हरे फुदके को थायमेथोक्सम 25% WG 0.2 ग्राम/लीटर से नियंत्रित करें। संक्रमित पौधे उखाड़कर नष्ट करें।',
            'prevention': 'Use resistant varieties. Synchronize planting in area. Control leafhopper with seed treatment.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। क्षेत्र में समन्वित रोपाई। बीज उपचार से फुदका नियंत्रण।'
        },
        {
            'disease_name': 'Sugarcane Mosaic',
            'disease_name_hi': 'गन्ना मोज़ेक',
            'category': 'Viral Disease',
            'affected_crops': 'Sugarcane',
            'kaggle_folder': 'sugarcane_mosaic',
            'symptoms': 'Light and dark green mosaic pattern on leaves. Chlorotic stripes. Stunted growth. Reduced cane thickness. Lower sugar content.',
            'symptoms_hi': 'पत्तियों पर हल्के और गहरे हरे रंग का मोज़ेक पैटर्न। पीली धारियां। बौनी वृद्धि। कम गन्ना मोटाई।',
            'cause': 'Sugarcane Mosaic Virus (SCMV) transmitted by aphids',
            'solution': 'Remove and destroy infected plants immediately. Control aphid vectors with Imidacloprid. Use virus-free seed cane.',
            'solution_hi': 'संक्रमित पौधे तुरंत हटाकर नष्ट करें। इमिडाक्लोप्रिड से माहू नियंत्रण। वायरस-मुक्त बीज गन्ना उपयोग करें।',
            'prevention': 'Use disease-free setts from certified nurseries. Hot water treatment of setts at 52C for 30 minutes. Rogue out infected plants regularly.',
            'prevention_hi': 'प्रमाणित नर्सरी से रोग-मुक्त सेट्स उपयोग करें। 52°C पर 30 मिनट गर्म पानी उपचार। संक्रमित पौधे नियमित रूप से हटाएं।'
        },
        {
            'disease_name': 'Sugarcane Red Rot',
            'disease_name_hi': 'गन्ना लाल सड़न',
            'category': 'Fungal Disease',
            'affected_crops': 'Sugarcane',
            'kaggle_folder': 'sugarcane_red_rot',
            'symptoms': 'Drying of top leaves (crown drying). Red discoloration of internal cane tissue with white patches. Alcoholic smell from split cane. Withering of entire plant.',
            'symptoms_hi': 'ऊपरी पत्तियों का सूखना (क्राउन सूखना)। गन्ने के अंदरूनी ऊतक का सफेद धब्बों के साथ लाल रंग। फटे गन्ने से शराब जैसी गंध।',
            'cause': 'Colletotrichum falcatum fungus',
            'solution': 'No effective chemical control once infected. Uproot and destroy infected clumps. Treat healthy setts with Carbendazim 0.1% before planting.',
            'solution_hi': 'संक्रमण के बाद प्रभावी रासायनिक नियंत्रण नहीं। संक्रमित गुच्छे उखाड़कर नष्ट करें। स्वस्थ सेट्स को कार्बेंडाज़िम 0.1% से उपचारित करें।',
            'prevention': 'Use resistant varieties (CoC 671, Co 86032). Hot water treatment of setts. Avoid ratoon cropping in infected fields. Crop rotation.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें (CoC 671, Co 86032)। सेट्स का गर्म पानी उपचार। संक्रमित खेतों में रैटून से बचें।'
        },
        {
            'disease_name': 'Sugarcane Red Rust',
            'disease_name_hi': 'गन्ना लाल रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Sugarcane',
            'kaggle_folder': 'sugarcane_red_rust',
            'symptoms': 'Small elongated reddish-brown pustules on leaves. Pustules mostly on lower leaf surface. Severe infection causes leaf drying. Reduced photosynthesis.',
            'symptoms_hi': 'पत्तियों पर छोटे लम्बे लाल-भूरे फफोले। फफोले ज्यादातर पत्ती की निचली सतह पर। गंभीर संक्रमण से पत्ती सूखना।',
            'cause': 'Puccinia melanocephala fungus',
            'solution': 'Spray Mancozeb 75% WP at 2.5g/litre. Apply Propiconazole 25% EC at 1ml/litre. Remove severely infected leaves.',
            'solution_hi': 'मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर छिड़काव। प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर। गंभीर रूप से संक्रमित पत्तियां हटाएं।',
            'prevention': 'Use resistant varieties. Avoid excess nitrogen. Proper spacing for air circulation. Balanced fertilization.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। अत्यधिक नाइट्रोजन से बचें। हवा संचार के लिए उचित दूरी।'
        },
        {
            'disease_name': 'Sugarcane Yellow Rust',
            'disease_name_hi': 'गन्ना पीला रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Sugarcane',
            'kaggle_folder': 'sugarcane_yellow_rust',
            'symptoms': 'Yellow to orange pustules on leaves. Pustules arranged in lines. Premature leaf senescence. Reduced cane weight and sugar content.',
            'symptoms_hi': 'पत्तियों पर पीले से नारंगी फफोले। फफोले पंक्तियों में व्यवस्थित। समय से पहले पत्ती बुढ़ापा। कम गन्ना वजन।',
            'cause': 'Puccinia kuehnii fungus',
            'solution': 'Spray fungicides containing Propiconazole or Tebuconazole. Apply at first appearance of pustules. Repeat after 15 days if needed.',
            'solution_hi': 'प्रोपिकोनाज़ोल या टेबुकोनाज़ोल युक्त फफूंदनाशक छिड़काव। फफोले पहली बार दिखने पर लगाएं। जरूरत पड़ने पर 15 दिन बाद दोहराएं।',
            'prevention': 'Plant resistant varieties. Remove infected leaves. Avoid dense planting. Balanced nutrition.',
            'prevention_hi': 'प्रतिरोधी किस्में लगाएं। संक्रमित पत्तियां हटाएं। घनी बुवाई से बचें। संतुलित पोषण।'
        },
        {
            'disease_name': 'Wheat Aphid',
            'disease_name_hi': 'गेहूं माहू',
            'category': 'Pest',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_aphid',
            'symptoms': 'Colonies of small green insects on leaves and ears. Honeydew secretion on leaves. Sooty mold growth. Yellowing and curling of leaves. Shriveled grains.',
            'symptoms_hi': 'पत्तियों और बालियों पर छोटे हरे कीड़ों के समूह। पत्तियों पर शहद स्राव। काली फफूंद। पत्तियों का पीलापन और मुड़ना।',
            'cause': 'Sitobion avenae or Rhopalosiphum padi (grain aphids)',
            'solution': 'Spray Imidacloprid 17.8% SL at 0.3ml/litre. Use Dimethoate 30% EC at 1.5ml/litre. Neem oil 5ml/litre for organic management.',
            'solution_hi': 'इमिडाक्लोप्रिड 17.8% SL 0.3 मिली/लीटर छिड़काव। डाइमेथोएट 30% EC 1.5 मिली/लीटर। जैविक प्रबंधन के लिए नीम तेल 5 मिली/लीटर।',
            'prevention': 'Timely sowing. Avoid excess nitrogen. Encourage natural predators like ladybird beetles. Yellow sticky traps for monitoring.',
            'prevention_hi': 'समय पर बुवाई। अत्यधिक नाइट्रोजन से बचें। लेडीबर्ड बीटल जैसे प्राकृतिक शिकारियों को प्रोत्साहित करें।'
        },
        {
            'disease_name': 'Wheat Black Rust',
            'disease_name_hi': 'गेहूं काला रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_black_rust',
            'symptoms': 'Dark brown to black pustules on stems and leaves. Pustules burst through epidermis. Severe stem infection causes lodging. Shriveled grains.',
            'symptoms_hi': 'तनों और पत्तियों पर गहरे भूरे से काले फफोले। फफोले बाहरी परत को फाड़कर निकलते हैं। गंभीर तना संक्रमण से गिरना।',
            'cause': 'Puccinia graminis tritici fungus',
            'solution': 'Spray Propiconazole 25% EC at 1ml/litre immediately. Apply Tebuconazole 25% EC at 1ml/litre. Two sprays at 15-day interval.',
            'solution_hi': 'तुरंत प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। टेबुकोनाज़ोल 25% EC 1 मिली/लीटर। 15 दिन के अंतराल पर दो छिड़काव।',
            'prevention': 'Use resistant varieties. Timely sowing. Remove barberry bushes (alternate host). Early detection and reporting.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। समय पर बुवाई। बारबेरी झाड़ियां (वैकल्पिक मेजबान) हटाएं।'
        },
        {
            'disease_name': 'Wheat Brown Rust',
            'disease_name_hi': 'गेहूं भूरा रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_brown_rust',
            'symptoms': 'Small round orange-brown pustules mainly on upper leaf surface. Pustules scattered randomly. Less severe than black rust but more common. Premature leaf death.',
            'symptoms_hi': 'मुख्य रूप से ऊपरी पत्ती सतह पर छोटे गोल नारंगी-भूरे फफोले। फफोले बेतरतीब बिखरे हुए। काले रतुआ से कम गंभीर लेकिन अधिक सामान्य।',
            'cause': 'Puccinia triticina fungus',
            'solution': 'Spray Propiconazole 25% EC at 1ml/litre. Apply Mancozeb 75% WP at 2.5g/litre for preventive spray. Repeat after 15 days.',
            'solution_hi': 'प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। रोकथाम के लिए मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर। 15 दिन बाद दोहराएं।',
            'prevention': 'Grow resistant varieties. Timely sowing. Avoid late sowing. Balanced nitrogen application.',
            'prevention_hi': 'प्रतिरोधी किस्में उगाएं। समय पर बुवाई। देर से बुवाई से बचें। संतुलित नाइट्रोजन।'
        },
        {
            'disease_name': 'Wheat Flag Smut',
            'disease_name_hi': 'गेहूं ध्वज कंड',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_flag_smut',
            'symptoms': 'Long grey to black streaks on leaves and stems. Streaks burst open releasing black powdery spores. Twisted and curled leaves. Dwarfed plants.',
            'symptoms_hi': 'पत्तियों और तनों पर लंबी भूरी से काली धारियां। धारियां फटकर काले चूर्ण बीजाणु छोड़ती हैं। मुड़ी और मरोड़ी पत्तियां।',
            'cause': 'Urocystis agropyri fungus (soil-borne)',
            'solution': 'Seed treatment with Carboxin 75% WP at 2.5g/kg seed. Treat with Tebuconazole 2% DS at 1.5g/kg seed. Remove and destroy infected plants.',
            'solution_hi': 'कार्बोक्सिन 75% WP 2.5 ग्राम/किलो बीज से बीज उपचार। टेबुकोनाज़ोल 2% DS 1.5 ग्राम/किलो बीज। संक्रमित पौधे हटाकर नष्ट करें।',
            'prevention': 'Mandatory seed treatment. Crop rotation for 3-4 years. Use certified disease-free seeds. Deep ploughing.',
            'prevention_hi': 'अनिवार्य बीज उपचार। 3-4 साल फसल चक्र। प्रमाणित रोग-मुक्त बीज उपयोग करें। गहरी जुताई।'
        },
        {
            'disease_name': 'Wheat Leaf Blight',
            'disease_name_hi': 'गेहूं पत्ती झुलसा',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_leaf_blight',
            'symptoms': 'Oval to elongated brown spots on leaves. Spots may have yellow halo. Spots merge causing large blighted areas. Premature leaf death reduces grain filling.',
            'symptoms_hi': 'पत्तियों पर अंडाकार से लम्बे भूरे धब्बे। धब्बों के चारों ओर पीला घेरा हो सकता है। धब्बे मिलकर बड़े झुलसे क्षेत्र बनाते हैं।',
            'cause': 'Bipolaris sorokiniana (Helminthosporium) fungus',
            'solution': 'Spray Propiconazole 25% EC at 1ml/litre. Apply Mancozeb 75% WP at 2.5g/litre. Start spraying at first appearance of symptoms.',
            'solution_hi': 'प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। मैंकोज़ेब 75% WP 2.5 ग्राम/लीटर। लक्षण पहली बार दिखने पर छिड़काव शुरू करें।',
            'prevention': 'Seed treatment with Vitavax at 2.5g/kg. Crop rotation. Balanced fertilization. Avoid late sowing.',
            'prevention_hi': 'वीटावैक्स 2.5 ग्राम/किलो से बीज उपचार। फसल चक्र। संतुलित खाद। देर से बुवाई से बचें।'
        },
        {
            'disease_name': 'Wheat Mite',
            'disease_name_hi': 'गेहूं माइट',
            'category': 'Pest',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_mite',
            'symptoms': 'Silvery white streaks on leaves. Leaf edges curl inward. Stunted plant growth. Tiny mites visible under magnification. Leaves may turn brown.',
            'symptoms_hi': 'पत्तियों पर चांदी जैसी सफेद धारियां। पत्ती किनारे अंदर मुड़ना। पौधे की वृद्धि रुकना। सूक्ष्म माइट आवर्धक से दिखाई देते हैं।',
            'cause': 'Petrobia latens (brown wheat mite) or other mite species',
            'solution': 'Spray Dicofol 18.5% EC at 2.5ml/litre. Use Sulphur 80% WP at 3g/litre. Propargite 57% EC at 1ml/litre for severe infestation.',
            'solution_hi': 'डाइकोफॉल 18.5% EC 2.5 मिली/लीटर छिड़काव। सल्फर 80% WP 3 ग्राम/लीटर। गंभीर संक्रमण में प्रोपारगाइट 57% EC 1 मिली/लीटर।',
            'prevention': 'Avoid water stress. Proper irrigation schedule. Remove weedy hosts. Balanced nutrition.',
            'prevention_hi': 'पानी की कमी से बचें। उचित सिंचाई अनुसूची। खरपतवार मेजबान हटाएं। संतुलित पोषण।'
        },
        {
            'disease_name': 'Wheat Powdery Mildew',
            'disease_name_hi': 'गेहूं चूर्णिल फफूंद',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_powdery_mildew',
            'symptoms': 'White powdery fungal growth on leaves and stems. Leaves turn yellow then brown. Black fruiting bodies appear later. Reduced photosynthesis and grain filling.',
            'symptoms_hi': 'पत्तियों और तनों पर सफेद चूर्ण फफूंद वृद्धि। पत्तियां पीली फिर भूरी होती हैं। बाद में काले फलन काय दिखाई देते हैं।',
            'cause': 'Blumeria graminis (Erysiphe graminis) fungus',
            'solution': 'Spray Sulphur 80% WP at 3g/litre. Apply Propiconazole 25% EC at 1ml/litre. Karathane 48% EC at 1ml/litre.',
            'solution_hi': 'सल्फर 80% WP 3 ग्राम/लीटर छिड़काव। प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर। कैराथेन 48% EC 1 मिली/लीटर।',
            'prevention': 'Use resistant varieties. Avoid excess nitrogen. Proper plant spacing. Good air circulation.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें। अत्यधिक नाइट्रोजन से बचें। उचित पौध दूरी। अच्छा वायु संचार।'
        },
        {
            'disease_name': 'Wheat Scab',
            'disease_name_hi': 'गेहूं स्कैब',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_scab',
            'symptoms': 'Premature bleaching of spikelets. Pink to orange fungal growth on glumes. Shriveled lightweight grains. Tombstone kernels. Mycotoxin contamination.',
            'symptoms_hi': 'बालियों का समय से पहले सफेद होना। ग्लूम पर गुलाबी से नारंगी फफूंद वृद्धि। सिकुड़े हल्के दाने। माइकोटॉक्सिन संदूषण।',
            'cause': 'Fusarium graminearum fungus',
            'solution': 'Spray Tebuconazole 25% EC at 1ml/litre at flowering. Apply Carbendazim 50% WP at 1g/litre. Timing at anthesis is critical.',
            'solution_hi': 'फूल आने पर टेबुकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। कार्बेंडाज़िम 50% WP 1 ग्राम/लीटर। फूल आने पर समय महत्वपूर्ण।',
            'prevention': 'Crop rotation with non-cereal crops. Tillage to bury infected residues. Avoid irrigation during flowering. Use moderately resistant varieties.',
            'prevention_hi': 'गैर-अनाज फसलों के साथ फसल चक्र। संक्रमित अवशेषों को दबाने के लिए जुताई। फूल आने पर सिंचाई से बचें।'
        },
        {
            'disease_name': 'Wheat Stem Fly',
            'disease_name_hi': 'गेहूं तना मक्खी',
            'category': 'Pest',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_stem_fly',
            'symptoms': 'Dead heart in young plants (central shoot dries). Maggot feeding inside stem. Yellowing of central leaf. Easy pulling of dead central shoot. Reduced tillering.',
            'symptoms_hi': 'छोटे पौधों में डेड हार्ट (केंद्रीय टहनी सूखना)। तने के अंदर मैगट खाता है। केंद्रीय पत्ती का पीलापन।',
            'cause': 'Atherigona naqvii (shoot fly) or Cephus cinctus (wheat stem sawfly)',
            'solution': 'Seed treatment with Imidacloprid 70% WS at 7g/kg seed. Spray Fipronil 5% SC at 1ml/litre on young crop. Foliar spray of Dimethoate 30% EC.',
            'solution_hi': 'इमिडाक्लोप्रिड 70% WS 7 ग्राम/किलो बीज से बीज उपचार। छोटी फसल पर फिप्रोनिल 5% SC 1 मिली/लीटर छिड़काव।',
            'prevention': 'Timely sowing (avoid late sowing). Higher seed rate to compensate losses. Remove volunteer wheat plants. Destroy crop stubbles.',
            'prevention_hi': 'समय पर बुवाई (देर से बुवाई से बचें)। नुकसान की भरपाई के लिए अधिक बीज दर। स्वयंसेवी गेहूं पौधे हटाएं।'
        },
        {
            'disease_name': 'Wheat Yellow Rust',
            'disease_name_hi': 'गेहूं पीला रतुआ',
            'category': 'Fungal Disease',
            'affected_crops': 'Wheat',
            'kaggle_folder': 'wheat_yellow_rust',
            'symptoms': 'Yellow-orange pustules arranged in stripes along leaf veins. Appears first on upper leaves. Severe infection causes complete leaf drying. Major yield loss up to 70%.',
            'symptoms_hi': 'पत्ती नसों के साथ धारियों में व्यवस्थित पीले-नारंगी फफोले। पहले ऊपरी पत्तियों पर दिखाई देता है। गंभीर संक्रमण से पूरी पत्ती सूखना। 70% तक उपज हानि।',
            'cause': 'Puccinia striiformis fungus (cool weather pathogen)',
            'solution': 'Spray Propiconazole 25% EC at 1ml/litre immediately on detection. Apply Tebuconazole 250 EC at 1ml/litre. Two sprays at 15-day interval give best control.',
            'solution_hi': 'पहचान होते ही तुरंत प्रोपिकोनाज़ोल 25% EC 1 मिली/लीटर छिड़काव। टेबुकोनाज़ोल 250 EC 1 मिली/लीटर। 15 दिन के अंतराल पर दो छिड़काव सबसे अच्छा नियंत्रण।',
            'prevention': 'Use resistant varieties (HD-3086, DBW-187). Timely sowing in November. Avoid very early sowing in October. Report outbreaks to agriculture department.',
            'prevention_hi': 'प्रतिरोधी किस्में उपयोग करें (HD-3086, DBW-187)। नवंबर में समय पर बुवाई। अक्टूबर में बहुत जल्दी बुवाई से बचें।'
        },
    ]

    for disease in diseases:
        db.execute('''
            INSERT INTO crop_diseases
            (disease_name, disease_name_hi, category, affected_crops,
             kaggle_folder, symptoms, symptoms_hi, cause,
             solution, solution_hi, prevention, prevention_hi)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
        ''', (
            disease['disease_name'], disease['disease_name_hi'],
            disease['category'], disease['affected_crops'],
            disease['kaggle_folder'], disease['symptoms'],
            disease['symptoms_hi'], disease['cause'],
            disease['solution'], disease['solution_hi'],
            disease['prevention'], disease['prevention_hi']
        ))
        print(f"   ✅ Added: {disease['disease_name']}")

    db.commit()
    db.close()
    print(f"\n✅ Imported {len(diseases)} crop diseases!")


if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("🌾 IMPORTING CROP DISEASE DATA")
    print("=" * 50 + "\n")
    import_diseases()
    print("\n✅ DONE! Now run: python app.py\n")