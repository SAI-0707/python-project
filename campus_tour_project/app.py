from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from pymongo import MongoClient
from bson import ObjectId
import datetime

app = Flask(__name__)
app.secret_key = "campustour123"

client = MongoClient("mongodb://localhost:27017/")
db = client["campus_tour_db"]
buildings_col = db["buildings"]


def seed_data():
    if buildings_col.count_documents({}) == 0:
        buildings = [
            {
                "name": "Parul University Main Gate",
                "department": "Administration",
                "description": "The grand main entrance of Parul University on SH158 highway. The first point of contact for all visitors, students, and staff. Security cabin, visitor registration, and campus map boards are here.",
                "latitude": 22.287697038053878,
                "longitude": 73.36461606973826,
                "category": "Administration",
                "floor": "Ground",
                "timing": "Open 24 Hours",
                "tags": ["gate", "entrance", "security", "main gate"],
                "highlights": ["Main Entrance", "Security Cabin", "Visitor Registration"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Admin Block & VC Office",
                "department": "Administration",
                "description": "The central administrative building of Parul University housing the Vice Chancellor office, Registrar office, examination cell, and all administrative departments.",
                "latitude": 22.288399002217336,
                "longitude": 73.36389156542734,
                "category": "Administration",
                "floor": "Ground + 3 Floors",
                "timing": "9:00 AM - 5:00 PM",
                "tags": ["admin", "vc", "registrar", "examination"],
                "highlights": ["VC Office", "Registrar Office", "Exam Cell"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Bhagat Singh Bhavan (Engineering Block)",
                "department": "Engineering",
                "description": "The main engineering institute building of Parul University offering B.Tech and M.Tech programs in CSE, IT, Mechanical, Civil, Electrical, and EC. Houses 20+ labs and smart classrooms.",
                "latitude": 22.29144899557639,
                "longitude": 73.36319551020084,
                "category": "Academic",
                "floor": "Ground + 4 Floors",
                "timing": "8:00 AM - 6:00 PM",
                "tags": ["engineering", "btech", "mtech", "cse", "it", "mechanical"],
                "highlights": ["20+ Labs", "B.Tech Programs", "Research Center"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Parul Institute of Medical Sciences (PIMS)",
                "department": "Medical Sciences",
                "description": "A fully equipped medical college with MBBS, BDS, and nursing programs. Features a 700-bed teaching hospital, anatomy labs, and modern OPD facilities open to the public.",
                "latitude": 22.288230103691205,
                "longitude": 73.3653755391388,
                "category": "Academic",
                "floor": "Ground + 5 Floors",
                "timing": "24 Hours",
                "tags": ["medical", "mbbs", "hospital", "nursing", "bds"],
                "highlights": ["700-Bed Hospital", "MBBS Program", "OPD Services"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Central Library",
                "department": "Academics",
                "description": "Parul University central library with 1 lakh+ books, e-journals, and access to IEEE, Springer, and Elsevier databases. Has silent study zones and 24/7 reading halls.",
                "latitude": 22.288775025319737,
                "longitude": 73.36366282636422,
                "category": "Academic",
                "floor": "Ground + 2 Floors",
                "timing": "8:00 AM - 9:00 PM",
                "tags": ["library", "books", "study", "research", "reading"],
                "highlights": ["1 Lakh+ Books", "IEEE Access", "24/7 Reading Hall"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Central Auditorium",
                "department": "Administration",
                "description": "Grand auditorium for convocations, cultural festivals, TEDx events, and national conferences. Equipped with sound system and LED screens.",
                "latitude": 22.288849398547143,
                "longitude": 73.36382270233163,
                "category": "Facility",
                "floor": "Ground + Balcony",
                "timing": "By Booking",
                "tags": ["auditorium", "events", "cultural", "convocation"],
                "highlights": ["Large Seating", "Sound System", "Cultural Events"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Medical Auditorium",
                "department": "Medical Sciences",
                "description": "Dedicated auditorium for the medical college. Used for medical conferences, MBBS seminars, and guest lectures by medical professionals.",
                "latitude": 22.29312919715993,
                "longitude": 73.36714360799664,
                "category": "Facility",
                "floor": "Ground + Balcony",
                "timing": "By Booking",
                "tags": ["auditorium", "medical", "mbbs", "seminar"],
                "highlights": ["Medical Seminars", "Conference Hall", "Guest Lectures"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Football Ground",
                "department": "Physical Education",
                "description": "Full-size football ground with natural grass and floodlights. Also used for cricket and athletics. Hosts inter-university sports events.",
                "latitude": 22.289264378846582,
                "longitude": 73.36271461712379,
                "category": "Sports",
                "floor": "Open Ground",
                "timing": "6:00 AM - 8:00 PM",
                "tags": ["football", "sports", "ground", "athletics"],
                "highlights": ["Full-Size Ground", "Floodlights", "Inter-University Events"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Cricket Ground",
                "department": "Physical Education",
                "description": "Dedicated cricket ground with a proper pitch, outfield, and practice nets. Hosts inter-college cricket tournaments.",
                "latitude": 22.294469407188743,
                "longitude": 73.36881242147055,
                "category": "Sports",
                "floor": "Open Ground",
                "timing": "6:00 AM - 8:00 PM",
                "tags": ["cricket", "sports", "ground", "tournament"],
                "highlights": ["Cricket Pitch", "Practice Nets", "Tournament Ground"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Tennis Court",
                "department": "Physical Education",
                "description": "Well-maintained tennis courts open to all students. Used for sports classes and inter-college tennis tournaments.",
                "latitude": 22.29054560040072,
                "longitude": 73.36414959888492,
                "category": "Sports",
                "floor": "Open Ground",
                "timing": "6:00 AM - 8:00 PM",
                "tags": ["tennis", "sports", "court"],
                "highlights": ["Tennis Courts", "Inter-College Tournaments"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Horse Riding Arena",
                "department": "Physical Education",
                "description": "Unique horse riding facility at Parul University. One of few universities in Gujarat offering equestrian training open to all students.",
                "latitude": 22.295830683276108,
                "longitude": 73.36983170334176,
                "category": "Sports",
                "floor": "Open Ground",
                "timing": "6:00 AM - 10:00 AM, 4:00 PM - 7:00 PM",
                "tags": ["horse riding", "equestrian", "sports", "unique"],
                "highlights": ["Horse Riding Training", "Professional Trainers"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Parul Polytechnic Institute",
                "department": "Polytechnic",
                "description": "Offers diploma programs in Mechanical, Civil, Electrical, and Computer Engineering. Practical-focused curriculum with well-equipped workshops.",
                "latitude": 22.291033582289643,
                "longitude": 73.36597616426941,
                "category": "Academic",
                "floor": "Ground + 3 Floors",
                "timing": "8:00 AM - 5:30 PM",
                "tags": ["polytechnic", "diploma", "engineering", "workshop"],
                "highlights": ["Diploma Programs", "Workshops", "Practical Training"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Jawaharlal Nehru Homeopathy College",
                "department": "Homeopathy",
                "description": "Dedicated homeopathy institute offering BHMS degree. Features homeopathic dispensary, pharmacy lab, and OPD clinic open to public for free consultation.",
                "latitude": 22.290587843864177,
                "longitude": 73.36542994115837,
                "category": "Academic",
                "floor": "Ground + 3 Floors",
                "timing": "9:00 AM - 5:00 PM",
                "tags": ["homeopathy", "bhms", "medical", "clinic"],
                "highlights": ["BHMS Program", "Free OPD Clinic", "Pharmacy Lab"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Shastri Bhavan B (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel with comfortable rooms, WiFi, common room, laundry facility, and mess serving food three times a day.",
                "latitude": 22.290945273573055,
                "longitude": 73.36514263250224,
                "category": "Hostel",
                "floor": "Ground + 5 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "accommodation", "mess", "wifi"],
                "highlights": ["WiFi", "Mess Facility", "Common Room"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Shastri Bhavan A (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel block A with single and double occupancy rooms, 24/7 hot water, WiFi, and a well-maintained mess.",
                "latitude": 22.290880821165576,
                "longitude": 73.36485318867072,
                "category": "Hostel",
                "floor": "Ground + 5 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "accommodation", "mess", "wifi"],
                "highlights": ["Single & Double Rooms", "Hot Water 24/7", "WiFi"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Tagore Bhavan A (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel named after Rabindranath Tagore. Offers comfortable stay with mess, recreation room, and indoor sports.",
                "latitude": 22.291926882383315,
                "longitude": 73.36462855367937,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "tagore", "accommodation"],
                "highlights": ["Mess Facility", "Recreation Room", "Indoor Sports"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Tagore Bhavan B (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Tagore B boys hostel with spacious rooms, study areas, mess facility, and common lounge.",
                "latitude": 22.292414936844,
                "longitude": 73.36346214340327,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "tagore", "accommodation"],
                "highlights": ["Spacious Rooms", "Study Areas", "Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Tagore Bhavan C (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Tagore C hostel with modern amenities, WiFi, attached bathrooms, and mess serving breakfast, lunch, and dinner.",
                "latitude": 22.2953309515764,
                "longitude": 73.36063777721137,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "tagore", "attached bathroom"],
                "highlights": ["Attached Bathrooms", "WiFi", "3-Meal Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Dhyan Bhavan (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Peaceful boys hostel ideal for studies. Features meditation room, reading hall, and mess facility.",
                "latitude": 22.29195581408518,
                "longitude": 73.36506073994028,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "dhyan", "peaceful", "meditation"],
                "highlights": ["Meditation Room", "Reading Hall", "Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Azad Bhavan A (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel named after Chandra Shekhar Azad. Modern hostel with WiFi, mess, gym access, and 24/7 security.",
                "latitude": 22.29459885147969,
                "longitude": 73.36233293333463,
                "category": "Hostel",
                "floor": "Ground + 5 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "azad", "gym", "wifi"],
                "highlights": ["WiFi", "Gym Access", "24/7 Security"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Azad Bhavan C (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Azad C block hostel with common room, indoor games, and spacious mess hall.",
                "latitude": 22.295028185219778,
                "longitude": 73.36208885233319,
                "category": "Hostel",
                "floor": "Ground + 5 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "azad", "indoor games"],
                "highlights": ["Common Room", "Indoor Games", "Spacious Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Atal Bhavan B (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel named after Atal Bihari Vajpayee. CCTV security, 24/7 hot water, and mess serving 3 meals daily.",
                "latitude": 22.294904100462873,
                "longitude": 73.35985993665739,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "atal", "cctv"],
                "highlights": ["CCTV Security", "Hot Water 24/7", "3-Meal Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Atal Bhavan A (Boys Hostel)",
                "department": "Student Welfare",
                "description": "Boys hostel with study tables, wardrobe, WiFi, and access to mess and recreational facilities.",
                "latitude": 22.294752716905904,
                "longitude": 73.3593208126872,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "boys", "atal", "study room"],
                "highlights": ["Study Tables", "Wardrobe", "WiFi"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Shakuntala Bhavan (Girls Hostel)",
                "department": "Student Welfare",
                "description": "Secure girls hostel with biometric entry, CCTV surveillance, warden facility, and vegetarian mess.",
                "latitude": 22.29506031841559,
                "longitude": 73.36493276438017,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "girls", "biometric", "secure"],
                "highlights": ["Biometric Entry", "CCTV Secured", "Vegetarian Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Teresa Bhavan D (Girls Hostel)",
                "department": "Student Welfare",
                "description": "Girls hostel named after Mother Teresa. WiFi, mess, recreation room, and 24/7 warden on duty.",
                "latitude": 22.294491754812732,
                "longitude": 73.36785733411749,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "girls", "teresa", "secure"],
                "highlights": ["24/7 Warden", "WiFi", "Mess Facility"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Teresa Block A (Girls Hostel)",
                "department": "Student Welfare",
                "description": "Teresa Block A girls hostel with secure accommodation, all amenities, and strict security protocols.",
                "latitude": 22.29262460373572,
                "longitude": 73.36765534557343,
                "category": "Hostel",
                "floor": "Ground + 4 Floors",
                "timing": "24 Hours",
                "tags": ["hostel", "girls", "teresa", "secure"],
                "highlights": ["Secure Entry", "WiFi", "Mess"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "New Food Court",
                "department": "Student Welfare",
                "description": "Largest food court on campus serving Gujarati thali, South Indian, Chinese, and fast food. Seating for 500+ students.",
                "latitude": 22.289522667130157,
                "longitude": 73.36490737128011,
                "category": "Amenity",
                "floor": "Ground Floor",
                "timing": "7:30 AM - 10:00 PM",
                "tags": ["food", "canteen", "lunch", "dinner", "thali"],
                "highlights": ["500+ Seating", "Multiple Cuisines", "Affordable Prices"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Tea Post",
                "department": "Nearby",
                "description": "Popular Tea Post outlet near campus serving premium tea, coffee, cold beverages, and light snacks.",
                "latitude": 22.289857708631448,
                "longitude": 73.36492614674177,
                "category": "Nearby",
                "floor": "Street Level",
                "timing": "7:00 AM - 11:00 PM",
                "tags": ["tea", "coffee", "beverages", "snacks"],
                "highlights": ["Premium Tea", "Cold Beverages", "Light Snacks"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Admin Block Tea Shop",
                "department": "Amenity",
                "description": "Quick tea and snack shop near the Admin Block. Serves cutting chai, samosas, and biscuits.",
                "latitude": 22.288945028871538,
                "longitude": 73.36332097645331,
                "category": "Amenity",
                "floor": "Ground Floor",
                "timing": "7:00 AM - 6:00 PM",
                "tags": ["tea", "chai", "snacks", "samosa"],
                "highlights": ["Cutting Chai", "Samosas", "Quick Snacks"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Waffle Castle Vadodara",
                "department": "Nearby",
                "description": "Trendy waffle cafe near campus serving Belgian waffles, crepes, ice cream, and shakes.",
                "latitude": 22.288719184695317,
                "longitude": 73.36233928802999,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "11:00 AM - 11:00 PM",
                "tags": ["waffle", "dessert", "cafe", "ice cream"],
                "highlights": ["Belgian Waffles", "Ice Cream", "Shakes"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Mr. Puff",
                "department": "Nearby",
                "description": "Bakery and snack shop near campus serving fresh puffs, sandwiches, pastries, and cold drinks.",
                "latitude": 22.28996757276861,
                "longitude": 73.36439285467797,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "8:00 AM - 9:00 PM",
                "tags": ["puff", "bakery", "snacks", "sandwich"],
                "highlights": ["Fresh Puffs", "Sandwiches", "Pastries"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Super Market",
                "department": "Nearby",
                "description": "Supermarket near campus for hostel students. Stocks daily essentials, groceries, snacks, and mobile recharge.",
                "latitude": 22.289887414866158,
                "longitude": 73.36454280526031,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "8:00 AM - 10:00 PM",
                "tags": ["supermarket", "grocery", "essentials", "hostel"],
                "highlights": ["Daily Essentials", "Groceries", "Mobile Recharge"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Gym",
                "department": "Nearby",
                "description": "Well-equipped gym near campus with modern cardio machines and free weights. Student membership at discounted rates.",
                "latitude": 22.290007001083822,
                "longitude": 73.3649742570982,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "5:30 AM - 10:00 PM",
                "tags": ["gym", "fitness", "workout", "cardio"],
                "highlights": ["Modern Equipment", "Student Discount", "Cardio Machines"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Dominos Pizza",
                "department": "Nearby",
                "description": "Dominos Pizza outlet near campus. Offers pizza, pasta, garlic bread with fast delivery to hostels.",
                "latitude": 22.291212522522102,
                "longitude": 73.36470402745921,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "11:00 AM - 11:30 PM",
                "tags": ["pizza", "dominos", "fast food", "delivery"],
                "highlights": ["Pizza and Pasta", "Hostel Delivery", "Late Night Open"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Wagh Bakri Tea Post",
                "department": "Nearby",
                "description": "Wagh Bakri Tea Post serving premium masala chai, green tea, lemon tea, and cold beverages.",
                "latitude": 22.29123237661672,
                "longitude": 73.36494877900151,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "7:00 AM - 11:00 PM",
                "tags": ["tea", "wagh bakri", "masala chai", "gujarati"],
                "highlights": ["Masala Chai", "Green Tea", "Cold Beverages"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Kathi Junction",
                "department": "Nearby",
                "description": "Kathi rolls, wraps, frankie, and North Indian street food near campus. Quick and affordable.",
                "latitude": 22.29250024558909,
                "longitude": 73.36458821601883,
                "category": "Nearby",
                "floor": "Street Level",
                "timing": "11:00 AM - 11:00 PM",
                "tags": ["kathi roll", "wrap", "frankie", "north indian"],
                "highlights": ["Kathi Rolls", "Wraps and Frankies", "Affordable"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Greenzy",
                "department": "Nearby",
                "description": "Healthy food cafe near campus offering fresh juices, salads, smoothie bowls, and healthy snacks.",
                "latitude": 22.29142596180611,
                "longitude": 73.36373842317548,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "8:00 AM - 9:00 PM",
                "tags": ["healthy", "juice", "salad", "smoothie"],
                "highlights": ["Fresh Juices", "Smoothie Bowls", "Salads"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Capitol Crust",
                "department": "Nearby",
                "description": "Popular restaurant near campus offering Italian, Continental, and Indian food. Great for group dinners.",
                "latitude": 22.293876884568142,
                "longitude": 73.36586411955676,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "12:00 PM - 11:00 PM",
                "tags": ["restaurant", "italian", "continental", "dining"],
                "highlights": ["Multi-Cuisine", "Group Dining", "Celebrations"],
                "created_at": datetime.datetime.utcnow()
            },
            {
                "name": "Utopia Food Court",
                "department": "Nearby",
                "description": "Utopia Food Court near campus offering variety of food options. Popular for lunch and dinner with friends.",
                "latitude": 22.293876674390436,
                "longitude": 73.35885276720826,
                "category": "Nearby",
                "floor": "Ground Floor",
                "timing": "10:00 AM - 11:00 PM",
                "tags": ["food court", "utopia", "variety", "lunch"],
                "highlights": ["Variety of Food", "Comfortable Seating", "Multi-Cuisine"],
                "created_at": datetime.datetime.utcnow()
            },
        ]
        buildings_col.insert_many(buildings)


def get_buildings():
    result = []
    for b in buildings_col.find():
        b["id"] = str(b["_id"])
        del b["_id"]
        if "created_at" in b:
            del b["created_at"]
        result.append(b)
    return result


def get_building(building_id):
    b = buildings_col.find_one({"_id": ObjectId(building_id)})
    if b:
        b["id"] = str(b["_id"])
        del b["_id"]
    return b


@app.route("/")
def index():
    seed_data()
    buildings = get_buildings()
    categories = list(set(b.get("category", "") for b in buildings))
    return render_template("index.html", buildings=buildings, categories=categories)


@app.route("/building/<building_id>")
def building_detail(building_id):
    building = get_building(building_id)
    if not building:
        return redirect(url_for("index"))
    all_buildings = get_buildings()
    related = [b for b in all_buildings if b.get("category") == building.get("category") and b["id"] != building_id][:3]
    return render_template("building_detail.html", building=building, related=related)


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    results = []
    if query:
        results_raw = buildings_col.find({
            "$or": [
                {"name": {"$regex": query, "$options": "i"}},
                {"department": {"$regex": query, "$options": "i"}},
                {"tags": {"$regex": query, "$options": "i"}},
                {"description": {"$regex": query, "$options": "i"}},
            ]
        })
        for b in results_raw:
            b["id"] = str(b["_id"])
            del b["_id"]
            if "created_at" in b:
                del b["created_at"]
            results.append(b)
    return render_template("search.html", query=query, results=results, count=len(results))


@app.route("/api/buildings")
def api_buildings():
    buildings = get_buildings()
    return jsonify(buildings)


@app.route("/manage/buildings")
def admin_buildings():
    if not session.get("admin"):
        return redirect(url_for("login"))
    buildings = get_buildings()
    return render_template("admin_buildings.html", buildings=buildings)


@app.route("/manage/buildings/add", methods=["GET", "POST"])
def admin_add():
    if not session.get("admin"):
        return redirect(url_for("login"))
    if request.method == "POST":
        tags = [t.strip() for t in request.form.get("tags", "").split(",") if t.strip()]
        highlights = [h.strip() for h in request.form.get("highlights", "").split(",") if h.strip()]
        data = {
            "name": request.form.get("name"),
            "department": request.form.get("department"),
            "description": request.form.get("description"),
            "latitude": float(request.form.get("latitude", 22.2900)),
            "longitude": float(request.form.get("longitude", 73.3638)),
            "category": request.form.get("category"),
            "floor": request.form.get("floor"),
            "timing": request.form.get("timing"),
            "tags": tags,
            "highlights": highlights,
            "created_at": datetime.datetime.utcnow()
        }
        buildings_col.insert_one(data)
        flash("Building added successfully!")
        return redirect(url_for("admin_buildings"))
    return render_template("admin_add.html")


@app.route("/manage/buildings/<building_id>/edit", methods=["GET", "POST"])
def admin_edit(building_id):
    if not session.get("admin"):
        return redirect(url_for("login"))
    building = get_building(building_id)
    if not building:
        return redirect(url_for("admin_buildings"))
    if request.method == "POST":
        tags = [t.strip() for t in request.form.get("tags", "").split(",") if t.strip()]
        highlights = [h.strip() for h in request.form.get("highlights", "").split(",") if h.strip()]
        data = {
            "name": request.form.get("name"),
            "department": request.form.get("department"),
            "description": request.form.get("description"),
            "latitude": float(request.form.get("latitude", 22.2900)),
            "longitude": float(request.form.get("longitude", 73.3638)),
            "category": request.form.get("category"),
            "floor": request.form.get("floor"),
            "timing": request.form.get("timing"),
            "tags": tags,
            "highlights": highlights,
        }
        buildings_col.update_one({"_id": ObjectId(building_id)}, {"$set": data})
        flash("Building updated successfully!")
        return redirect(url_for("admin_buildings"))
    building["tags_str"] = ", ".join(building.get("tags", []))
    building["highlights_str"] = ", ".join(building.get("highlights", []))
    return render_template("admin_edit.html", building=building)


@app.route("/manage/buildings/<building_id>/delete", methods=["POST"])
def admin_delete(building_id):
    if not session.get("admin"):
        return redirect(url_for("login"))
    buildings_col.delete_one({"_id": ObjectId(building_id)})
    flash("Building deleted!")
    return redirect(url_for("admin_buildings"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_buildings"))
        else:
            flash("Wrong username or password!")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
