# data.py - Conference data constants
TRACKS = [
    ("Track 01", "Advanced Computing, Cloud, Edge, IoT and Emerging Technologies", [
        "Distributed and Parallel Computing",
        "Cloud Computing and Virtualization",
        "Edge and Fog Computing",
        "High-Performance Computing",
        "Quantum Computing",
        "Digital Twins",
        "Internet of Things (IoT)",
        "Cyber-Physical Systems",
        "Human-Computer Interaction",
        "Augmented and Virtual Reality (AR/VR)",
        "Robotics and Autonomous Systems"
    ]),
    ("Track 02", "Data Science, Big Data Analytics and Intelligent Applications", [
        "Big Data Analytics",
        "Data Mining and Knowledge Discovery",
        "Predictive and Prescriptive Analytics",
        "Business and Social Analytics",
        "Data Visualization",
        "Time-Series and Spatial Data Analytics",
        "Data Engineering and Data Management",
        "Data-Driven Decision Support Systems",
        "Statistical Learning and Computational Statistics"
    ]),
    ("Track 03", "Artificial Intelligence, Machine Learning and Generative Intelligent Systems", [
        "Artificial Intelligence",
        "Machine Learning and Deep Learning",
        "Generative AI",
        "Large Language Models (LLMs)",
        "Natural Language Processing",
        "Computer Vision",
        "Image Processing",
        "Pattern Recognition",
        "Reinforcement Learning",
        "Explainable and Responsible AI",
        "Agentic AI and Autonomous AI Systems",
        "Multimodal AI"
    ]),
    ("Track 04", "Cybersecurity, Privacy and Trustworthy Computing", [
        "Network Security",
        "Cybersecurity and Cyber Resilience",
        "Cryptography",
        "Digital Forensics",
        "Data Privacy and Protection",
        "Blockchain Technology",
        "Secure AI and Adversarial Machine Learning",
        "IoT, Cloud and Edge Security",
        "Threat Detection and Intrusion Prevention",
        "Zero-Day Attack Detection"
    ]),
    ("Track 05", "Intelligent Technologies for Multidisciplinary Engineering Applications", [
        "Intelligent Wireless Communication for Industrial Applications",
        "5G/6G Communication and Edge Computing",
        "Biomedical Electronics and Wearable Intelligent Devices",
        "Edge AI and Intelligent IoT Devices",
        "Electric Vehicles and Intelligent Battery Management",
        "Smart Energy Management and Demand Response",
        "Smart Grid and Renewable Energy Systems",
        "Robotics, Automation and Intelligent Control Systems",
        "AI Applications in Healthcare and Agriculture",
        "Smart Manufacturing and Industry 4.0"
    ])
]

DATES = [
    ("Call for Papers", "19 April 2027", False, "Official launch of Call for Papers"),
    ("Full Paper Submission", "30 September 2027", True, "Manuscript submission deadline on CMT"),
    ("Review Notification", "15 November 2027", False, "Acceptance / revision notifications sent"),
    ("Early Registration", "20 December 2027", False, "Early-bird author registration deadline"),
    ("Schedule Announcement", "25 January 2028", False, "Technical session presentation schedule"),
    ("Conference Dates", "12–13 February 2028", True, "Conference presentations at SREC Nandyal")
]

FEES_SCHEDULE = [
    {
        "category": "Students (UG / PG / Ph.D. Scholars)",
        "scope": "Indian Authors",
        "currency": "INR (₹)",
        "ieee_cs": "₹9,500",
        "ieee": "₹10,000",
        "non_ieee": "₹11,000",
        "is_foreign": False
    },
    {
        "category": "Academicians / Faculty Members",
        "scope": "Indian Authors",
        "currency": "INR (₹)",
        "ieee_cs": "₹10,500",
        "ieee": "₹11,000",
        "non_ieee": "₹12,000",
        "is_foreign": False
    },
    {
        "category": "Industry Delegates / Listeners",
        "scope": "Indian Delegates",
        "currency": "INR (₹)",
        "ieee_cs": "₹4,500",
        "ieee": "₹5,000",
        "non_ieee": "₹6,000",
        "is_foreign": False
    },
    {
        "category": "Foreign Authors (All Categories: Students / Academicians / Industry)",
        "scope": "Foreign Authors",
        "currency": "USD ($)",
        "ieee_cs": "$140",
        "ieee": "$160",
        "non_ieee": "$180",
        "is_foreign": True
    }
]

TOURISM = [
    {
        "name": "Mahanandi Temple",
        "distance": "18 km from Nandyal (~25 mins)",
        "tag": "Ancient Heritage & Springs",
        "image": "assets/tourism/mahanandi.jpg",
        "desc": "Ancient 7th-century shrine nestled at the scenic foothills of the Nallamala forest. World-renowned for its warm freshwater Pushkarini springs whose crystal-clear mineral waters flow perpetually through the sanctum sanctorum.",
        "map_query": "Mahanandi+Temple+Nandyal"
    },
    {
        "name": "Belum Caves",
        "distance": "65 km from Nandyal (~1.2 hrs)",
        "tag": "Geological Wonder",
        "image": "assets/tourism/belum_caves.jpg",
        "desc": "The second largest natural cave network in the Indian subcontinent, formed over millennia by subterranean water streams. Renowned for illuminated underground galleries, limestone stalactite & stalagmite formations, and cavernous chambers.",
        "map_query": "Belum+Caves+Andhra+Pradesh"
    },
    {
        "name": "Yaganti Temple",
        "distance": "45 km from Nandyal (~50 mins)",
        "tag": "Historical Rock Shrine",
        "image": "assets/tourism/yaganti.jpg",
        "desc": "Remarkable 15th-century Vijayanagara rock-cut temple famous for its perpetually growing monolithic stone Nandi, natural Pushkarini fed by perennial cliff springs, and natural meditation caves including Sage Agastya's Cave.",
        "map_query": "Yaganti+Temple+Banaganapalli"
    },
    {
        "name": "Ahobilam",
        "distance": "65 km from Nandyal (~1.3 hrs)",
        "tag": "Hill Pilgrimage & Eastern Ghats",
        "image": "assets/tourism/ahobilam.jpg",
        "desc": "Legendary hill pilgrimage situated in the lush green Eastern Ghats mountain range. Comprises nine ancient shrines dedicated to Lord Narasimha divided between Lower and Upper Ahobilam amidst waterfalls and rocky mountain trails.",
        "map_query": "Ahobilam+Temple+Nandyal"
    },
    {
        "name": "Srisailam Dam & Temple",
        "distance": "150 km from Nandyal (~3.5 hrs)",
        "tag": "Jyotirlinga & River Gorge",
        "image": "assets/tourism/srisailam.jpg",
        "desc": "One of India's twelve sacred Jyotirlingas and eighteen Maha Shakti Peeths, situated along the scenic Krishna river gorge amidst the dense Nallamala Tiger Reserve and the massive Srisailam Hydroelectric Reservoir.",
        "map_query": "Srisailam+Mallikarjuna+Temple"
    },
    {
        "name": "Rollapadu Wildlife Sanctuary",
        "distance": "45 km from Nandyal (~50 mins)",
        "tag": "Wildlife & Grassland Reserve",
        "image": "assets/tourism/rollapadu.jpg",
        "desc": "Unique semi-arid grassland conservation sanctuary established to preserve the critically endangered Great Indian Bustard. Home to large herds of elegant blackbucks, Indian foxes, jackals, and diverse migratory bird species.",
        "map_query": "Rollapadu+Wildlife+Sanctuary"
    }
]

HOTELS = [
    {
        "name": "Hotel DR Indraaprasthaa",
        "tag": "Business & Executive",
        "tag_color": "#1d4ed8",
        "tag_bg": "#dbeafe",
        "stars": "3-Star Comfort",
        "location": "Padmavathi Nagar, Nandyal (Near Junction Railway Station)",
        "distance": "~11 km to SREC Campus (15–18 mins via NH-40)",
        "desc": "Reputed business-class hotel in Nandyal featuring clean, well-appointed executive and deluxe air-conditioned rooms, an in-house multi-cuisine restaurant, and prompt hospitality. Conveniently located near the railway station and commercial areas.",
        "amenities": ["Executive AC Rooms", "Multi-Cuisine Dining", "Free High-Speed Wi-Fi", "Free Secure Parking", "Conference & Banquet Hall", "24/7 Room Service"],
        "map_query": "Hotel+DR+Indraaprasthaa+Nandyal"
    },
    {
        "name": "Hotel Suraj Grand",
        "tag": "Transit & 3-Star",
        "tag_color": "#b45309",
        "tag_bg": "#fef3c7",
        "stars": "3-Star Hotel",
        "location": "Srinivasa Nagar, Near RTC Bus Stand Road, Nandyal",
        "distance": "~10.5 km to SREC Campus (15 mins via NH-40)",
        "desc": "A well-known 3-star property offering comfortable AC and non-AC lodging with multi-cuisine dining options. Walking distance from the Nandyal RTC Bus Station, making it ideal for road travelers.",
        "amenities": ["Deluxe AC Rooms", "Multi-Cuisine Restaurant", "Near RTC Bus Stand", "Ample Vehicle Parking", "24-Hour Front Desk", "Travel Assistance Desk"],
        "map_query": "Hotel+Suraj+Grand+Nandyal"
    },
    {
        "name": "Hotel Pallas Pride",
        "tag": "Premium & Highly Rated",
        "tag_color": "#047857",
        "tag_bg": "#d1fae5",
        "stars": "Premium Stay",
        "location": "Sanjeeva Nagar, Central Landmark, Nandyal",
        "distance": "~11.5 km to SREC Campus (15–20 mins via NH-40)",
        "desc": "One of Nandyal's top-rated hotels, celebrated for its spacious, sparkling clean rooms and renowned in-house vegetarian and multi-cuisine restaurant. Popular among academic visitors and families.",
        "amenities": ["Spacious AC Suites", "Acclaimed Fine Dining", "Central Location", "Complimentary Wi-Fi", "Valet Parking", "24/7 Concierge"],
        "map_query": "Hotel+Pallas+Pride+Nandyal"
    },
    {
        "name": "Tejaswi Hotel",
        "tag": "Deluxe & Transit Friendly",
        "tag_color": "#4338ca",
        "tag_bg": "#e0e7ff",
        "stars": "Comfort Hotel",
        "location": "Srinivasa Nagar, Main Road, Nandyal",
        "distance": "~10.5 km to SREC Campus (15 mins via NH-40)",
        "desc": "Established hospitality landmark offering reliable economy, deluxe, and suite AC accommodation, an on-site restaurant serving regional and North Indian cuisine, and easy access to transit points.",
        "amenities": ["Air-Conditioned Rooms", "On-Site Restaurant", "24-Hour Front Desk", "Open Terrace", "Prompt Room Service", "Transit Friendly"],
        "map_query": "Tejaswi+Hotel+Nandyal"
    },
    {
        "name": "B9 Grand Hotel (B9GRAND)",
        "tag": "Modern Boutique",
        "tag_color": "#c2410c",
        "tag_bg": "#ffedd5",
        "stars": "Modern Stay",
        "location": "Padmavathi Nagar / Srinivasa Nagar, Nandyal",
        "distance": "~11 km to SREC Campus (15 mins via NH-40)",
        "desc": "Contemporary boutique hotel offering chic, modern interior rooms, elevator service, polite customer support, and close proximity to Nandyal's shopping, food, and commercial districts.",
        "amenities": ["Modern Interior AC Rooms", "Elevator Access", "High-Speed Wi-Fi", "Daily Housekeeping", "Power Backup", "Central Proximity"],
        "map_query": "B9+Grand+Hotel+Nandyal"
    }
]