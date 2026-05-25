"""
import_data.py
──────────────
Imports soil types and crop diseases directly into database.
Data is embedded in this file to avoid CSV encoding issues.

Run ONCE: python import_data.py
"""

import sqlite3
from config import Config


def get_db():
    db = sqlite3.connect(Config.DATABASE)
    db.row_factory = sqlite3.Row
    return db


def create_tables():
    """Create soil_types and crop_diseases tables."""
    db = get_db()

    db.execute('''
        CREATE TABLE IF NOT EXISTS soil_types (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            soil_name TEXT NOT NULL,
            soil_name_hi TEXT,
            color TEXT,
            texture TEXT,
            source TEXT,
            keywords TEXT,
            characteristics TEXT,
            characteristics_hi TEXT,
            suitable_crops TEXT,
            suitable_crops_hi TEXT,
            found_in TEXT,
            found_in_hi TEXT,
            farming_tips TEXT,
            farming_tips_hi TEXT,
            ph_range TEXT,
            water_retention TEXT
        )
    ''')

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

    db.commit()
    db.close()
    print("✅ Tables created!")


def import_soil_types():
    """Insert soil type data directly."""
    db = get_db()

    # Check if already imported
    count = db.execute("SELECT COUNT(*) FROM soil_types").fetchone()[0]
    if count > 0:
        print(f"⚠️  Already has {count} soil types. Skipping.")
        db.close()
        return

    soils = [
        {
            'soil_name': 'Alluvial Soil',
            'soil_name_hi': 'जलोढ़ मिट्टी',
            'color': 'Light grey to ash brown',
            'texture': 'Loamy to silty',
            'source': 'Kaggle Dataset',
            'keywords': 'alluvial river flood plain silt fertile loamy light grey brown soft जलोढ़ नदी बाढ़ मैदान गाद उपजाऊ दोमट नरम',
            'characteristics': 'Most widespread and agriculturally productive soil in India covering entire Indo Gangetic plain. Deposited by rivers over thousands of years. Rich in potash but deficient in phosphorus. Contains adequate nitrogen and organic matter. Two types exist - Khadar (new alluvium near river banks) and Bhangar (old alluvium away from rivers).',
            'characteristics_hi': 'भारत की सबसे व्यापक और कृषि दृष्टि से उत्पादक मिट्टी जो पूरे गंगा-यमुना मैदान में फैली है। हजारों वर्षों में नदियों द्वारा जमा। पोटाश में समृद्ध लेकिन फॉस्फोरस में कमी। दो प्रकार - खादर (नई जलोढ़) और भांगर (पुरानी जलोढ़)।',
            'suitable_crops': 'Rice, Wheat, Sugarcane, Maize, Pulses, Oilseeds, All Vegetables, Jute, Tobacco, Cotton',
            'suitable_crops_hi': 'धान, गेहूं, गन्ना, मक्का, दालें, तिलहन, सभी सब्जियां, जूट, तम्बाकू, कपास',
            'found_in': 'Punjab, Haryana, Uttar Pradesh, Bihar, West Bengal, Assam, Gangetic Plain',
            'found_in_hi': 'पंजाब, हरियाणा, उत्तर प्रदेश, बिहार, पश्चिम बंगाल, असम, गंगा मैदान',
            'farming_tips': 'Add phosphorus fertilizer like DAP or SSP to correct phosphorus deficiency. Maintain organic matter with regular FYM at 10 tonnes per hectare. Practice crop rotation to maintain soil health.',
            'farming_tips_hi': 'फॉस्फोरस की कमी दूर करने के लिए DAP या SSP खाद डालें। 10 टन प्रति हेक्टेयर गोबर खाद से जैविक पदार्थ बनाएं। फसल चक्र अपनाएं।',
            'ph_range': '6.5-8.0',
            'water_retention': 'Medium'
        },
        {
            'soil_name': 'Black Soil',
            'soil_name_hi': 'काली मिट्टी',
            'color': 'Black to dark grey',
            'texture': 'Heavy clay',
            'source': 'Kaggle Dataset',
            'keywords': 'black dark sticky crack heavy clay hard wet काला काली चिपचिपा दरार भारी कठोर गीली',
            'characteristics': 'Rich in iron, magnesium, calcium carbonate and potash. Develops deep wide cracks during summer. Extremely sticky when wet and rock hard when dry. Very high moisture holding capacity. Also called Regur soil or Cotton soil. Formed from Deccan trap basalt rocks.',
            'characteristics_hi': 'लोहा, मैग्नीशियम, कैल्शियम कार्बोनेट और पोटाश से भरपूर। गर्मियों में गहरी चौड़ी दरारें। गीली होने पर अत्यंत चिपचिपी, सूखने पर पत्थर जैसी कठोर। रेगुर या कपास मिट्टी भी कहते हैं।',
            'suitable_crops': 'Cotton, Soybean, Sugarcane, Wheat, Jowar, Sunflower, Groundnut, Chickpea',
            'suitable_crops_hi': 'कपास, सोयाबीन, गन्ना, गेहूं, ज्वार, सूरजमुखी, मूंगफली, चना',
            'found_in': 'Maharashtra, Gujarat, Madhya Pradesh, Karnataka, Andhra Pradesh, Tamil Nadu',
            'found_in_hi': 'महाराष्ट्र, गुजरात, मध्य प्रदेश, कर्नाटक, आंध्र प्रदेश, तमिलनाडु',
            'farming_tips': 'Add gypsum at 2 tonnes per hectare to improve drainage. Deep ploughing in summer breaks clods. Avoid waterlogging by making drainage channels. Apply FYM at 10 tonnes per hectare before sowing.',
            'farming_tips_hi': 'जल निकासी सुधारने के लिए 2 टन प्रति हेक्टेयर जिप्सम मिलाएं। गर्मी में गहरी जुताई करें। नालियां बनाकर जलभराव से बचें।',
            'ph_range': '7.2-8.5',
            'water_retention': 'Very High'
        },
        {
            'soil_name': 'Cinder Soil',
            'soil_name_hi': 'सिंडर मिट्टी',
            'color': 'Dark grey to black withite fragments',
            'texture': 'Coarse gravelly porous',
            'source': 'Kaggle Dataset',
            'keywords': 'cinder volcanic rocky porous ash gravelly dark powdery सिंडर ज्वालामुखी पथरीली छिद्रपूर्ण राख कोयला',
            'characteristics': 'Volcanic origin soil containing rock fragments. Very porous with excellent drainage but poor water retention. Deficient in organic matter and most plant nutrients. Found near volcanic geological formations. Lightweight and well aerated.',
            'characteristics_hi': 'ज्वालामुखी मूल की मिट्टी जिसमें चट्टानी टुकड़े होते हैं। बहुत छिद्रपूर्ण, उत्तम जल निकासी लेकिन पानी रोकने की कम क्षमता। जैविक पदार्थ और पोषक तत्वों में कमी।',
            'suitable_crops': 'Coconut, Cashew, Arecanut, Pepper, Cardamom, Coffee, Rubber, Tea, Spices',
            'suitable_crops_hi': 'नारियल, काजू, सुपारी, काली मिर्च, इलायची, कॉफी, रबर, चाय, मसाले',
            'found_in': 'Parts of Karnataka, Deccan Plateau, Some areas of Tamil Nadu and Maharashtra',
            'found_in_hi': 'कर्नाटक के भाग, दक्कन पठार, तमिलनाडु और महाराष्ट्र के कुछ क्षेत्र',
            'farming_tips': 'Add heavy organic matter at 15-20 tonnes per hectare. Mulching is essential to retain moisture. Frequent light irrigation needed. Mix clay soil to improve water retention.',
            'farming_tips_hi': '15-20 टन प्रति हेक्टेयर जैविक खाद मिलाएं। नमी बनाने के लिए मल्चिंग आवश्यक। बार-बार हल्की सिंचाई जरूरी।',
            'ph_range': '6.0-7.5',
            'water_retention': 'Very Low'
        },
        {
            'soil_name': 'Red Soil',
            'soil_name_hi': 'लाल मिट्टी',
            'color': 'Red to reddish brown',
            'texture': 'Sandy to loamy',
            'source': 'Kaggle Dataset',
            'keywords': 'red reddish iron sandy porous acidic loam dry लाल लाली लोहा रेतीली छिद्रपूर्ण अम्लीय सूखी',
            'characteristics': 'Contains high iron oxide giving distinct red color. Generally acidic and deficient in nitrogen, phosphorus and humus. Porous texture with low water retention. Easy to plough. Responds well to irrigation and fertilizer application.',
            'characteristics_hi': 'लोहे के ऑक्साइड से विशिष्ट लाल रंग। सामान्यतः अम्लीय, नाइट्रोजन, फॉस्फोरस और ह्यूमस में कमी। छिद्रपूर्ण, कम पानी रोकने की क्षमता। जुताई में आसान।',
            'suitable_crops': 'Groundnut, Millets, Ragi, Bajra, Potato, Tobacco, Rice with irrigation, Pulses, Cashew',
            'suitable_crops_hi': 'मूंगफली, बाजरा, रागी, आलू, तम्बाकू, सिंचाई से धान, दालें, काजू',
            'found_in': 'Tamil Nadu, Karnataka, Jharkhand, Odisha, Chhattisgarh, Andhra Pradesh',
            'found_in_hi': 'तमिलनाडु, कर्नाटक, झारखंड, ओडिशा, छत्तीसगढ़, आंध्र प्रदेश',
            'farming_tips': 'Add lime at 2-4 tonnes per hectare to reduce acidity. Apply heavy organic manure for fertility. Use drip irrigation as soil drains quickly. Mulching helps retain moisture.',
            'farming_tips_hi': 'अम्लता कम करने के लिए 2-4 टन प्रति हेक्टेयर चूना डालें। उर्वरता के लिए भारी जैविक खाद डालें। ड्रिप सिंचाई करें।',
            'ph_range': '5.5-7.0',
            'water_retention': 'Low'
        },
        {
            'soil_name': 'Laterite Soil',
            'soil_name_hi': 'लैटेराइट मिट्टी',
            'color': 'Brick red to yellowish red',
            'texture': 'Gravelly clayey hard',
            'source': 'Additional Indian Soil',
            'keywords': 'laterite brick iron aluminium hard gravel acidic heavy rain लैटेराइट ईंट लोहा एल्युमिनियम कठोर बजरी अम्लीय',
            'characteristics': 'Formed by intense leaching in heavy rainfall areas. Rich in iron and aluminium oxide giving brick red color. Very poor in nitrogen, phosphorus, potash and organic matter. Becomes hard like brick when dried. Acidic nature.',
            'characteristics_hi': 'भारी वर्षा क्षेत्रों में लीचिंग से बनी। लोहे और एल्युमिनियम ऑक्साइड से ईंट जैसा लाल रंग। नाइट्रोजन, फॉस्फोरस और जैविक पदार्थ में अत्यंत कमी।',
            'suitable_crops': 'Tea, Coffee, Rubber, Coconut, Cashew, Arecanut, Tapioca, Pepper',
            'suitable_crops_hi': 'चाय, कॉफी, रबर, नारियल, काजू, सुपारी, टैपिओका, काली मिर्च',
            'found_in': 'Kerala, Western Ghats, Karnataka, Meghalaya, Assam, Tamil Nadu hills',
            'found_in_hi': 'केरल, पश्चिमी घाट, कर्नाटक, मेघालय, असम, तमिलनाडु की पहाड़ियां',
            'farming_tips': 'Heavy organic manure at 15-20 tonnes per hectare is essential. Add lime at 2-4 tonnes per hectare for acidity. Practice terrace farming on slopes. Green manuring with dhaincha helps.',
            'farming_tips_hi': '15-20 टन प्रति हेक्टेयर जैविक खाद अनिवार्य। अम्लता के लिए 2-4 टन चूना डालें। ढलानों पर सीढ़ीदार खेती करें।',
            'ph_range': '5.0-6.5',
            'water_retention': 'Low'
        },
        {
            'soil_name': 'Clay Soil',
            'soil_name_hi': 'चिकनी मिट्टी',
            'color': 'Dark brown to grey',
            'texture': 'Heavy fine clay',
            'source': 'Additional Indian Soil',
            'keywords': 'clay sticky wet heavy hard compact fine mud चिकनी गीली भारी कड़ी सख्त महीन कीचड़',
            'characteristics': 'Very fine mineral particles packed tightly. Extremely sticky when wet, rock hard when dry. Excellent nutrient and water holding capacity but poor drainage. Difficult to work with.',
            'characteristics_hi': 'बहुत महीन खनिज कणों से बनी। गीली होने पर अत्यंत चिपचिपी, सूखने पर पत्थर जैसी कठोर। उत्कृष्ट पोषक रोकने की क्षमता लेकिन खराब जल निकासी।',
            'suitable_crops': 'Rice, Wheat, Sugarcane, Jute, Cabbage, Broccoli, Beans, Cauliflower',
            'suitable_crops_hi': 'धान, गेहूं, गन्ना, जूट, पत्तागोभी, ब्रोकली, सेम, फूलगोभी',
            'found_in': 'Parts of Uttar Pradesh, Bihar, West Bengal, Coastal areas',
            'found_in_hi': 'उत्तर प्रदेश, बिहार, पश्चिम बंगाल, तटीय क्षेत्रों के भाग',
            'farming_tips': 'Add sand and organic compost to improve drainage. Use raised bed farming for vegetables. Avoid ploughing when too wet. Apply gypsum for workability.',
            'farming_tips_hi': 'जल निकासी सुधारने के लिए रेत और जैविक खाद मिलाएं। सब्जियों के लिए ऊंची क्यारी बनाएं। बहुत गीली होने पर जुताई न करें।',
            'ph_range': '6.0-8.0',
            'water_retention': 'Very High'
        },
        {
            'soil_name': 'Sandy Soil',
            'soil_name_hi': 'रेतीली मिट्टी',
            'color': 'Light yellowish to pale brown',
            'texture': 'Coarse sandy loose',
            'source': 'Additional Indian Soil',
            'keywords': 'sandy loose light dry grainy coarse desert रेतीली ढीली हल्की सूखी दानेदार मोटी रेगिस्तान',
            'characteristics': 'Large coarse particles with lots of air space. Water drains very quickly. Very poor nutrient retention. Easy to plough at any moisture level. Low organic matter content.',
            'characteristics_hi': 'बड़े मोटे कणों से बनी। पानी बहुत जल्दी निकल जाता है। पोषक तत्व बह जाते हैं। किसी भी नमी में जुताई आसान।',
            'suitable_crops': 'Watermelon, Muskmelon, Cucumber, Groundnut, Bajra, Barley, Carrot, Potato, Dates',
            'suitable_crops_hi': 'तरबूज, खरबूजा, खीरा, मूंगफली, बाजरा, जौ, गाजर, आलू, खजूर',
            'found_in': 'Rajasthan, Gujarat, Thar Desert, Parts of Punjab and Haryana',
            'found_in_hi': 'राजस्थान, गुजरात, थार मरुस्थल, पंजाब और हरियाणा के भाग',
            'farming_tips': 'Add clay and organic matter for water retention. Use mulching to reduce evaporation. Irrigate frequently with small amounts. Drip irrigation is best method.',
            'farming_tips_hi': 'पानी रोकने के लिए चिकनी मिट्टी और जैविक पदार्थ मिलाएं। मल्चिंग करें। बार-बार कम पानी दें। ड्रिप सिंचाई सबसे अच्छी।',
            'ph_range': '5.5-7.0',
            'water_retention': 'Very Low'
        },
        {
            'soil_name': 'Loamy Soil',
            'soil_name_hi': 'दोमट मिट्टी',
            'color': 'Dark brown',
            'texture': 'Balanced mix soft',
            'source': 'Additional Indian Soil',
            'keywords': 'loam loamy mixed soft fertile brown balanced crumbly दोमट मिश्रित नरम उपजाऊ भूरी संतुलित भुरभुरी',
            'characteristics': 'Perfect balance of sand, silt and clay. Best soil for agriculture. Excellent drainage with good water retention. High natural fertility. Rich in organic matter. Easy to cultivate.',
            'characteristics_hi': 'रेत, गाद और चिकनी मिट्टी का आदर्श संतुलन। कृषि के लिए सर्वोत्तम मिट्टी। उत्तम जल निकासी और पानी रोकने की क्षमता। उच्च प्राकृतिक उर्वरता।',
            'suitable_crops': 'All crops - Wheat, Rice, Sugarcane, Vegetables, Fruits, Pulses, Oilseeds',
            'suitable_crops_hi': 'सभी फसलें - गेहूं, धान, गन्ना, सब्जियां, फल, दालें, तिलहन',
            'found_in': 'Indo-Gangetic Plains, Irrigated areas across India',
            'found_in_hi': 'गंगा-यमुना मैदान, भारत भर के सिंचित क्षेत्र',
            'farming_tips': 'Maintain fertility with regular organic manure. Practice crop rotation. Minimal amendment needed. Ideal for all farming systems.',
            'farming_tips_hi': 'नियमित जैविक खाद से उर्वरता बनाएं। फसल चक्र अपनाएं। न्यूनतम सुधार जरूरी।',
            'ph_range': '6.0-7.5',
            'water_retention': 'Medium High'
        },
    ]

    # Insert each soil type
    for soil in soils:
        db.execute('''
            INSERT INTO soil_types
            (soil_name, soil_name_hi, color, texture, source, keywords,
             characteristics, characteristics_hi,
             suitable_crops, suitable_crops_hi,
             found_in, found_in_hi,
             farming_tips, farming_tips_hi,
             ph_range, water_retention)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ''', (
            soil['soil_name'], soil['soil_name_hi'],
            soil['color'], soil['texture'],
            soil['source'], soil['keywords'],
            soil['characteristics'], soil['characteristics_hi'],
            soil['suitable_crops'], soil['suitable_crops_hi'],
            soil['found_in'], soil['found_in_hi'],
            soil['farming_tips'], soil['farming_tips_hi'],
            soil['ph_range'], soil['water_retention']
        ))
        print(f"   ✅ Added: {soil['soil_name']}")

    db.commit()
    db.close()
    print(f"\n✅ Imported {len(soils)} soil types!")


# ================================================
# MAIN
# ================================================
if __name__ == '__main__':
    print("")
    print("=" * 50)
    print("📦 IMPORTING AGRICULTURAL DATA")
    print("=" * 50)
    print("")

    print("📋 Step 1: Creating tables...")
    create_tables()
    print("")

    print("🌍 Step 2: Importing soil types...")
    import_soil_types()
    print("")

    print("=" * 50)
    print("✅ ALL DONE!")
    print("=" * 50)
    print("")
    print("Now run: python app.py")
    print("")