# 50 verified world-news stories for Sunday 29 November 2026.
# Sources: BBC, Reuters, AP, AFP, Al Jazeera, CNBC, Yonhap, NBC, OneFootball,
# and same-day news digests (One Turn, Ungated, The Daily Spark), all checked
# 29 Nov 2026. Only events that happened or were first reported on 29 Nov 2026
# (in any time zone) are listed; the Kunar school blast (28 Nov) is NOT reused.
# Finance figures are the Friday 27 Nov market closes (markets shut at weekend).

MASTHEAD_DAY = "SUNDAY"
MASTHEAD_DATE = "29 NOVEMBER 2026"

# --- 3 photorealistic leads -------------------------------------------------
# Each: id, headline, dek, region, lat, lon (map pin), source
LEADS = [
    {
        "id": "lead1",
        "headline": "SPAIN VOTES IN SNAP POLL AS RIGHT EYES POWER",
        "dek": "Polls tip the People's Party first, needing far-right Vox to govern",
        "region": "Madrid, Spain",
        "lat": 40.42, "lon": -3.70,
        "source": "Reuters / AP",
    },
    {
        "id": "lead2",
        "headline": "TANKER BURNS AFTER MINE STRIKE IN HORMUZ",
        "dek": "Iran says a tanker hit a mine and caught fire; UK agency reports several vessels attacked",
        "region": "Strait of Hormuz",
        "lat": 26.50, "lon": 56.50,
        "source": "Reuters / UKMTO",
    },
    {
        "id": "lead3",
        "headline": "TAIWAN COUNTS FINAL LOCAL VOTES AS CHINA WATCHES",
        "dek": "Taipei calls for dialogue with Beijing without preconditions after the vote",
        "region": "Taipei, Taiwan",
        "lat": 25.03, "lon": 121.57,
        "source": "AP / CNA",
    },
]

# --- 10 IN BRIEF ------------------------------------------------------------
BRIEF = [
    ("PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
     "Islamabad deploys soldiers to guard Saudi sites as Houthi attacks grow"),
    ("DUTERTE TO FACE ICC TRIAL ON MONDAY",
     "Ex-Philippine president, 81, charged over his drug war"),
    ("ZELENSKYY WARNS OF MAJOR STRIKE ON POWER GRID",
     "Russia readies a new mass attack on energy sites, Kyiv says"),
    ("MYANMAR JETS KILL DOZENS AT WEDDING AND SCHOOL",
     "Strikes hit a wedding, a school and a camp for the displaced"),
    ("NETANYAHU OFFERS TO SHARE PREMIERSHIP",
     "Caretaker PM says Eisenkot can lead a unity government first"),
    ("US REPELS DRONE INCURSION AT BRITISH AIR BASE",
     "American forces down drones over a UK base, officials say"),
    ("HACKERS BREACH US AIR FORCE CLOUD PLATFORM",
     "Cloud One, the service's main cloud system, is hit"),
    ("SAUDI DEFENCES DOWN HOUTHI MISSILES OVER RIYADH",
     "Coalition intercepts missiles and destroys a launch site"),
    ("COURT REJECTS BID TO HALT SEA LION OIL PROJECT",
     "Tribunal votes 18-3 against Argentina over Falklands drilling"),
    ("ANTHROPIC VALUED AT $1TN IN IPO",
     "AI firm's listing prices it among the world's most valuable"),
]

# --- 10 IN PICTURES (5 overlap with BRIEF, 5 are new) -----------------------
# id, headline, region, lat, lon
PICTURES = [
    {"id": "small4", "headline": "PAKISTAN TROOPS LEAVE FOR SAUDI ARABIA",
     "region": "Riyadh", "lat": 24.71, "lon": 46.68},
    {"id": "small5", "headline": "DUTERTE FACES JUDGES AT THE HAGUE",
     "region": "The Hague", "lat": 52.07, "lon": 4.30},
    {"id": "small6", "headline": "KYIV BRACES AS GRID ATTACK LOOMS",
     "region": "Kyiv", "lat": 50.45, "lon": 30.52},
    {"id": "small7", "headline": "RESCUE AFTER MYANMAR AIR STRIKE",
     "region": "Myanmar", "lat": 21.98, "lon": 96.08},
    {"id": "small8", "headline": "UNITY TALKS OPEN IN JERUSALEM",
     "region": "Jerusalem", "lat": 31.77, "lon": 35.21},
    {"id": "small9", "headline": "COALITION LANDSLIDE ENDS 12 YEARS OF LABOR IN VICTORIA",
     "region": "Melbourne", "lat": -37.81, "lon": 144.96},
    {"id": "small10", "headline": "EL NINO FLOODS SWAMP PERU AND ECUADOR",
     "region": "Piura, Peru", "lat": -5.19, "lon": -80.63},
    {"id": "small11", "headline": "QUAKE SHAKES LOS ANGELES",
     "region": "Los Angeles", "lat": 34.05, "lon": -118.24},
    {"id": "small12", "headline": "UGANDA STARTS FIRST MRNA EBOLA VACCINE TRIAL",
     "region": "Kampala", "lat": 0.35, "lon": 32.58},
    {"id": "small13", "headline": "DERBY DRAMA AS EVERTON HOLD LIVERPOOL 1-1",
     "region": "Liverpool", "lat": 53.41, "lon": -2.99},
]

# --- 32 THE REST OF THE DAY (headline only) ---------------------------------
GRID = [
    "SWISS VOTE ON EASING ARMS EXPORT RULES",
    "EIGHT EUROPEAN STATES URGE PALESTINIAN VOTE",
    "IRAQ JAILS SEVEN FRENCH IS MEMBERS FOR LIFE",
    "HONDURAS BUS CRASH KILLS AT LEAST NINE",
    "SHIPS COLLIDE OFF INCHEON; RESCUE UNDER WAY",
    "HONG KONG CHECKS BUILDINGS AFTER TUEN MUN FIRE",
    "UN WARNS HUNGER TO WORSEN IN 16 HOTSPOTS",
    "NASA LAUNCHES OHALO III CROP RIG TO THE ISS",
    "HOLIDAY ONLINE SALES REACH $82.5BN",
    "BLACK FRIDAY ONLINE SALES HIT RECORD $13.1BN",
    "ECUADOR LOCAL VOTES DISRUPTED BY FLOODS",
    "KUELAP SITE UNDER 90-DAY EMERGENCY",
    "SOMALIA: MSF LOGS DIARRHOEA SURGE IN MUDUG",
    "THAILAND FLOODS AFFECT 6.8M PEOPLE",
    "INDONESIA LOGS 2,489 DISASTERS IN 2026",
    "WEST JAVA MINE FLOOD: 16 BODIES RECOVERED",
    "SOMALI AMERICAN DRIVER DIES IN MINNEAPOLIS",
    "VIENNA MEN RALLY AGAINST VIOLENCE",
    "PARAGUAY EX-MINISTER HELD IN UENO BANK FALLOUT",
    "RUSSIA CLAIMS 1,246 UKRAINIAN DRONES DOWNED",
    "UKRAINE SANCTIONS 148 IN DEFENCE SECTOR",
    "KUSHNER BACKLASH OVER PUTIN PRAISE",
    "PIZZA HUT CO-FOUNDER DAN CARNEY DIES",
    "SETTLERS ATTACK SPANISH JOURNALIST",
    "ISRAEL KILLS TWO MSF DOCTORS IN GAZA",
    "MSF SUSPENDS GAZA CITY CLINIC SERVICES",
    "TURKIYE FM URGES MUSLIM STATES TO LEAD",
    "NORTH KOREANS 'JAILED FOR CHRISTIAN FAITH'",
    "TBILISI MARKS TWO YEARS OF PRO-EU RALLIES",
    "PERU EXTENDS RED ALERT FOR PIURA AND TUMBES",
    "ECUADOR COUNTS 118,183 HIT BY SEVERE WEATHER",
    "SPAIN BEAT BRITAIN 2-0 TO REACH DAVIS CUP FINAL",
]

# --- Finance band (Friday 27 Nov closes; markets shut at the weekend) -------
FINANCE = [
    ("S&P 500", "+1.60%"),
    ("NASDAQ", "+2.31%"),
    ("BRENT CRUDE", "$90.84  -3.98%"),
    ("GOLD", "$3,668.50  +3.75%"),
    ("BLACK FRIDAY ONLINE", "$13.1BN"),
    ("ANTHROPIC IPO", "$1TN"),
]

# Map pins: the 13 pictured stories, numbered 1-13 in picture order.
def map_pins():
    pins = []
    for i, lead in enumerate(LEADS, start=1):
        pins.append((i, lead["lat"], lead["lon"], lead["region"]))
    for j, pic in enumerate(PICTURES, start=4):
        pins.append((j, pic["lat"], pic["lon"], pic["region"]))
    return pins

def story_count():
    # 3 leads + 10 brief + 10 pictures + 32 grid, minus 5 brief/picture overlaps
    return 3 + 10 + 10 + 32 - 5
