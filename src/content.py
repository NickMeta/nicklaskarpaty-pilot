"""Allt innehåll på sajten. Texter, filmer, loggor och kontaktuppgifter ändras här, inte i HTML-filerna."""

SITE = "https://www.nicklaskarpaty.com"
NAME = "Nicklas Karpaty"
NAME_FULL = "Nicklas Karpaty, FSF"
LOCATION = "Stockholm & Gothenburg, working internationally"
EMAIL = "info@nicklaskarpaty.com"
PHONE = "+46 703 61 20 49"
TEL = "+46703612049"

SOCIAL = [
    ("IMDb", "https://www.imdb.com/name/nm1597947/"),
    ("Vimeo", "https://vimeo.com/nicklaskarpaty"),
    ("LinkedIn", "https://www.linkedin.com/in/nkarpaty/"),
    ("Instagram", "https://www.instagram.com/nicklaskarpaty_dp"),
    ("Facebook", "https://www.facebook.com/cinematographer.nk"),
]

SHOWREEL = {"p": "bunny", "id": "9f414360-d257-4ccb-8c5b-b00e6a469b9d", "t": "Showreel", "s": NAME_FULL}


def wix(media_id, w=1280, h=None):
    """Bild från Wix. Byts mot originalfiler i media/ inför lansering."""
    if h:
        return f"https://static.wixstatic.com/media/{media_id}/v1/fill/w_{w},h_{h},al_c,q_85,enc_auto/file.jpg"
    return f"https://static.wixstatic.com/media/{media_id}/v1/fit/w_{w},h_{w},q_85,enc_auto/file.jpg"


def vimeo_img(h):
    return "https://i.vimeocdn.com/video/" + h


def yt_img(i):
    return f"https://i.ytimg.com/vi/{i}/maxresdefault.jpg"


# Filmerna är samma Vimeo- och YouTube-länkar som på Wix-sidan.
# Filmerna ligger i Nicklas Bunny Stream-bibliotek "Portfolios" (836696).
# Varje rad: titel, undertitel, video-ID och miniatyrbildens filnamn i Bunny.
BUNNY_LIB = "836696"
BUNNY_CDN = "https://vz-4fa8cbe4-d2f.b-cdn.net"


def bunny(t, s, vid, thumb):
    return {"t": t, "s": s, "p": "bunny", "id": vid, "img": f"{BUNNY_CDN}/{vid}/{thumb}"}


FILMS = {
    "drama": [
        dict(bunny("Showreel", "Nicklas Karpaty, FSF", "9f414360-d257-4ccb-8c5b-b00e6a469b9d", "thumbnail_32b6c667.jpg"), img="media/img/showreel-thumb.jpg", r169=True),
        bunny("Black Lake S2", "Drama series", "3959d7c4-799f-4751-9787-095d3dad7bc4", "thumbnail_28ffb43c.jpg"),
        bunny("Golden Disc", "Short film", "2158aa50-16e4-491c-8f6d-24a3eb4915ef", "thumbnail_bd796f7b.jpg"),
        bunny("Call of Cthulhu: Studier av mörket", "Trailer", "e18f68b3-7b8a-4789-a82a-7f26ff55d21b", "thumbnail_e9318c67.jpg"),
        {"t": "SVT Molanders", "s": "Intro scene", "p": "vimeo", "id": "251651412", "img": vimeo_img("678164383-f007c2d7f6376d7f7d7e7061a2ba3783233a787367a7419a9358dec904ae6c57-d")},
        bunny("Belief", "Short film", "2fd106fc-ccee-4396-948d-f8681f27d9ca", "thumbnail_b911b44a.jpg"),
        bunny("The Silence", "Short film", "c442d8c0-9c10-4874-aa84-ca89f96f1b09", "thumbnail_1d546b7a.jpg"),
        bunny("Silence", "Short film", "801952a7-aba0-4af7-9190-09d104053434", "thumbnail.jpg"),
        bunny("Ibrahim's Journey", "Short film", "a973ddcd-94a5-47ab-a4b7-24ff1bbf7169", "thumbnail_921386c7.jpg"),
        {"t": "Fallet Hagamannen", "s": "Drama documentary, trailer", "p": "youtube", "id": "94LsxfBBANs", "img": "media/img/yt/94LsxfBBANs.jpg"},
    ],
    "doc": [
        dict(bunny("Bangla Dreams", "Feature documentary", "04c57ec4-3823-4386-b726-d87cea76df1b", "thumbnail.jpg"), img="media/img/bangla-dreams.jpg"),
        {"t": "The Queen and I", "s": "Feature documentary, trailer", "p": "youtube", "id": "BLQ9DbhnIRQ", "img": "media/img/yt/BLQ9DbhnIRQ.jpg"},
        {"t": "Never Give Up Son", "s": "Documentary, trailer", "p": "youtube", "id": "LIP5n66ZJHk", "img": "media/img/yt/LIP5n66ZJHk.jpg"},
        {"t": "The Man Behind the Throne", "s": "Feature documentary, trailer", "p": "youtube", "id": "oE5xa_0Wr7E", "img": "media/img/yt/oE5xa_0Wr7E.jpg"},
    ],
    "bdoc": [
        bunny("Polestar, Pushing the prototype", "Brand documentary", "a1b63789-c6df-4512-aba1-f31a23a16787", "thumbnail_f5adbc2c.jpg"),
        bunny("Château Smith Haut Lafitte, Care", "Brand documentary", "c91b1826-e239-47a8-8d21-006c969cb9ee", "thumbnail_543b52b1.jpg"),
        bunny("IKEA, Bring Your Own Chair", "Behind the scenes", "dfd3af7f-1326-4682-9450-1825fd01bcbb", "thumbnail_feaa453c.jpg"),
        bunny("Reach for Change, Tanzania", "Impact story", "a90d32fe-fa88-4df0-b334-9f3af80fde78", "thumbnail_0d88ce80.jpg"),
        bunny("Reach for Change, Rwanda", "Impact story", "e2596132-af21-41e1-9ed0-84a44530575f", "thumbnail_cb22c0c0.jpg"),
        bunny("Reach for Change", "Campaign film", "70da7c62-993e-4292-802f-4eafaa7d0c4d", "thumbnail_f9ac4740.jpg"),
        bunny("Nordic InfuCare, New Initiative", "Customer story", "5d810594-f94c-4ed7-ae59-ad5d12bb26d6", "thumbnail_e225c99c.jpg"),
        bunny("IKEA, Indoor playground", "Brand documentary", "ffc7af87-bd3a-4a1b-a1c5-a483f1bf753e", "thumbnail_90064a71.jpg"),
        bunny("IKEA, Sustainable", "Brand documentary", "e9be0d41-149a-444f-9950-119cb15f6db3", "thumbnail_d70dcd84.jpg"),
        bunny("IKEA, Painting", "Brand documentary", "5d818973-e0b4-4a94-bb44-373ea0a2af8a", "thumbnail_9a0c4ad1.jpg"),
    ],
    "branded": [
        bunny("Volvo, In good hands", "Campaign film", "49d01c30-a9c9-4c1c-9b89-f6589e7b9e84", "thumbnail_0d0be466.jpg"),
        bunny("Zeekr 007", "Design film", "5244615d-e840-4937-b6d8-53db5a6e3875", "thumbnail_8fee1829.jpg"),
        bunny("IKEA, Cots", "Commercial", "fae2e739-9382-495b-9579-cc2dbc164fa5", "thumbnail_de07843f.jpg"),
        bunny("LO", "Campaign film", "164a9fbc-1192-4264-9fde-ec93232419ca", "thumbnail_481b5f8b.jpg"),
        {"t": "Polestar, Do you really know everything about tyres?", "s": "From Concept to Car, ep. 14", "p": "youtube", "id": "DNIW8MwjedE", "img": "media/img/yt/DNIW8MwjedE.jpg"},
        {"t": "Polestar Precept", "s": "From Concept to Car, ep. 3", "p": "youtube", "id": "GmVsIdWZknA", "img": "media/img/yt/GmVsIdWZknA.jpg"},
        bunny("Fashion film, Glommen", "Fashion", "417c2f5a-4836-47f8-b3ed-0e972fa715dd", "thumbnail_f09a79b9.jpg"),
        bunny("La Manufacture de Rubans", "Fashion", "ad9dde1c-e022-4a45-a100-68f49986133c", "thumbnail_36e1f101.jpg"),
        bunny("La Manufacture de Rubans II", "Fashion", "0037d814-c86a-40d0-a073-76de9e102d20", "thumbnail_c6103c5b.jpg"),
        bunny("La Manufacture de Rubans III", "Fashion", "97c8c093-7c8d-4534-a328-754d75e96e02", "thumbnail_f4e37348.jpg"),
        {"t": "Polestar Precept", "s": "From Concept to Car, ep. 1", "p": "youtube", "id": "Q-glCeAX-4s", "img": "media/img/yt/Q-glCeAX-4s.jpg"},
        {"t": "Polestar Precept", "s": "From Concept to Car, ep. 6", "p": "youtube", "id": "cMAUwUPtQkg", "img": "media/img/yt/cMAUwUPtQkg.jpg"},
        {"t": "Polestar Precept", "s": "From Concept to Car, ep. 10", "p": "youtube", "id": "CpEOXyUXjfM", "img": "media/img/yt/CpEOXyUXjfM.jpg"},
        bunny("IKEA, One Home Two Lives", "Commercial", "559269a1-8672-4e00-8c9b-2434d1cd0927", "thumbnail.jpg"),
        bunny("IKEA, Synchronized", "Commercial", "037ced71-f01d-4797-a29a-9032414b0f81", "thumbnail_184de739.jpg"),
        bunny("IKEA, Super-8", "Commercial", "e567d9bb-6663-4b31-96d9-7e8c9a7d65c5", "thumbnail_ee6c11fe.jpg"),
        bunny("IKEA, Your Kitchen Island", "Commercial", "678cc2e3-5341-436a-9335-c6cfaebf82c9", "thumbnail_74c28620.jpg"),
        bunny("IKEA, Sofas", "Commercial", "9daaebbe-16d9-4f84-a505-a7162b37fb85", "thumbnail_b72692ba.jpg"),
        bunny("IKEA, Easy in Easy out", "Commercial", "4f272a87-9173-4967-8466-5ccc2ecdc41a", "thumbnail_43c429c3.jpg"),
        bunny("IKEA, Bedrooms", "Commercial", "2d23c8b2-b7c4-4129-9f06-67788cee2e53", "thumbnail_feba941e.jpg"),
        bunny("IKEA, Bed Linens", "Commercial", "c3ce3571-f74f-4f49-8611-70096eac5dff", "thumbnail_32be9d1c.jpg"),
        bunny("IKEA, Dining Table", "Commercial", "9b22cc36-6f34-4834-a001-d1d8a8a04785", "thumbnail_7aeea031.jpg"),
        bunny("IKEA, Clothes Swap", "Commercial", "ecb482ce-982b-4342-bdc3-d219dcd27629", "thumbnail_6f081f75.jpg"),
        bunny("IKEA, Cultivating Creativity", "Brand film", "f113aea5-9c87-49a1-93b3-cfc863bbf414", "thumbnail_d7b1ea20.jpg"),
        bunny("Ascom, Tammy's Story", "Brand film", "97c53c64-0ea6-4061-a385-a7b2aef3b405", "thumbnail_20db5c22.jpg"),
        bunny("Ascom, Care Communications", "Brand film", "65157305-d32f-46f4-af3a-28f39682a724", "thumbnail_4d06bfb5.jpg"),
        bunny("Sunt Arbetsliv, Prehabguiden", "Information film", "9783ec71-84f4-4e28-9836-1d6580322ee3", "thumbnail_0dd3fbc2.jpg"),
        bunny("Recharge, The Cottage", "Commercial", "ce3d793a-bda3-407e-acf7-25b566f51ca3", "thumbnail_5143b92e.jpg"),
        bunny("Recharge, At Sea", "Commercial", "bbcfcf1f-63de-42c1-b7d0-2d601770f611", "thumbnail_0ea3ba14.jpg"),
        bunny("JM, Nykär", "Commercial", "fd3f11f4-3bf8-47d5-a468-9dea5d531a2e", "thumbnail_e62c1fc9.jpg"),
        bunny("Pinchos", "Brand film", "ddb4244d-38e1-43f5-96c1-6f9f7dba64b1", "thumbnail_a0b7d552.jpg"),
        bunny("Fina Bönan", "Commercial", "c7db182f-abf7-4b7e-8685-f108d89df717", "thumbnail_cad3ec6d.jpg"),
        bunny("Napoleon Majoran", "Music video", "7f5cc2b8-926a-45bc-8a4e-b8269d4a6310", "thumbnail_e5c1740b.jpg"),
        bunny("ICA, Less is more", "Social, vertical, incl. BTS", "3ae96f48-c52c-4647-81fe-c96758115db1", "thumbnail_a9040769.jpg"),
        bunny("ICA, Less is more II", "Social, vertical", "dad914e2-5459-46da-9f6b-e0ebf0b3d9d9", "thumbnail_4643d5b4.jpg"),
        bunny("ICA, Less is more III", "Social, vertical", "b97aca4a-a1a8-45f1-a50f-8b5cf7d702c4", "thumbnail_db02c3e7.jpg"),
        bunny("ICA, Maxi", "Social, vertical", "92a16a94-b76d-4198-8c3c-df92e3854233", "thumbnail_8a900c4c.jpg"),
        bunny("ICA, Maxi II", "Social, vertical", "9877986d-2f64-4000-ab5c-a5adfb15733e", "thumbnail_f7fa87c5.jpg"),
        {"t": "Spotify, Across screens", "s": "Customer story, Android Developers", "p": "youtube", "id": "9_vbo6BZ0VU", "img": "media/img/yt/9_vbo6BZ0VU.jpg", "cat": "b2b"},
        {"t": "Spotify on Wear OS", "s": "Customer story, Android Developers", "p": "youtube", "id": "URx8_ZRR7ls", "img": "media/img/yt/URx8_ZRR7ls.jpg", "cat": "b2b"},
        {"t": "UNIQLO, LifeWear for Tokyo", "s": "Brand film", "p": "youtube", "id": "boXXfnJQSbg", "img": "media/img/yt/boXXfnJQSbg.jpg", "cat": "b2b"},
        {"t": "ScandiNova and CERN", "s": "Customer story", "p": "youtube", "id": "B_JgFQIzM8w", "img": "media/img/yt/B_JgFQIzM8w.jpg", "cat": "b2b"},
        {"t": "Idrottsbrevet, Linnéa Claeson", "s": "Campaign film", "p": "youtube", "id": "Bj-eYhQQ9NI", "img": "media/img/yt/Bj-eYhQQ9NI.jpg", "cat": "b2b"},
        {"t": "Idrottsbrevet, Different perspectives", "s": "Campaign film", "p": "youtube", "id": "1jz9x8Z31_I", "img": "media/img/yt/1jz9x8Z31_I.jpg", "cat": "b2b"},
        {"t": "Uppsala, Tourism", "s": "Place branding", "p": "youtube", "id": "ojyesPuqPIQ", "img": "media/img/yt/ojyesPuqPIQ.jpg", "cat": "brand"},
        {"t": "Uppsala, Live & Work", "s": "Place branding", "p": "youtube", "id": "VEdIdBGDLG0", "img": "media/img/yt/VEdIdBGDLG0.jpg", "cat": "brand"},
        {"t": "Mat.se, Anywhere", "s": "Commercial", "p": "youtube", "id": "_Bx2L2DiFa8", "img": "media/img/yt/_Bx2L2DiFa8.jpg", "cat": "brand"},
        {"t": "Mat.se, Anytime", "s": "Commercial", "p": "youtube", "id": "zuCkFLXDc4Y", "img": "media/img/yt/zuCkFLXDc4Y.jpg", "cat": "brand"},
        {"t": "Mat.se, Shop anywhere", "s": "Commercial", "p": "youtube", "id": "ONPifxMTL-s", "img": "media/img/yt/ONPifxMTL-s.jpg", "cat": "brand"},
        {"t": "LG, Best experienced in the dark", "s": "Commercial", "p": "youtube", "id": "ANjeNOyIH6A", "img": "media/img/yt/ANjeNOyIH6A.jpg", "cat": "brand"},
        {"t": "IKEA, Soft toys", "s": "Commercial", "p": "youtube", "id": "l2l1fUxHTx0", "img": "media/img/yt/l2l1fUxHTx0.jpg", "cat": "brand"},
        {"t": "IKEA Catalogue 2016", "s": "Commercial", "p": "youtube", "id": "V2KkGtP8PM8", "img": "media/img/yt/V2KkGtP8PM8.jpg", "cat": "lifestyle"},
        {"t": "IKEA, Do it your way", "s": "Commercial", "p": "youtube", "id": "qZ7OvIUiEBU", "img": "media/img/yt/qZ7OvIUiEBU.jpg", "cat": "lifestyle"},
        {"t": "AJ Produkter, 40 years", "s": "Commercial", "p": "youtube", "id": "VC0nW4ISrNQ", "img": "media/img/yt/VC0nW4ISrNQ.jpg", "cat": "lifestyle"},
        {"t": "AJ Produkter, Information overload", "s": "Commercial", "p": "youtube", "id": "znSscvtz-ZA", "img": "media/img/yt/znSscvtz-ZA.jpg", "cat": "lifestyle"},
        {"t": "Speedy Casino", "s": "TVC", "p": "youtube", "id": "ILgqP-ep7sE", "img": "media/img/yt/ILgqP-ep7sE.jpg"},
    ],
}
# Antal filmer per genre på startsidan. Documentary visar två av varje del.
HOME_COUNT = {"drama": 6, "branded": 6}

# Branded delas i kategorier. Nyckel = filmens id, värde = kategori.
BRANDED_PARTS = [
    ("brand", "Brand Communication", "Campaigns, design films and commercials for brands."),
    ("lifestyle", "Fashion & Lifestyle", "Fashion films and lifestyle commercials, from home to wardrobe."),
    ("b2b", "Customer Stories & B2B", "Product, healthcare and workplace films for companies and their customers."),
    ("social", "Social Media", "Vertical and short-form content made for feeds."),
    ("music", "Music Video", "Music videos."),
]


def branded_cat(f):
    if f.get("cat"):
        return f["cat"]
    t = f["t"]
    if t.startswith("ICA"):
        return "social"
    if t.startswith("Napoleon"):
        return "music"
    if t.startswith(("IKEA", "Fashion film", "La Manufacture")):
        return "lifestyle"
    if t.startswith(("Ascom", "Sunt Arbetsliv")):
        return "b2b"
    return "brand"


DOC_PARTS = [
    ("doc", "Documentary Films", "Feature, broadcast and independent documentary."),
    ("bdoc", "Branded Documentary", "Real people and real stories for brands and organisations. Interviews, customer cases, B2B and observational films."),
]

GENRES = [
    {"key": "drama", "name": "Drama & Fiction", "href": "/drama-cinematography",
     "blurb": "Series, features and festival shorts. Light and lens chosen for the character, not for the frame on its own."},
    {"key": "doc", "name": "Documentary", "href": "/documentary-cinematography",
     "blurb": "Observational work where nothing happens twice. Being ready matters more than being in control."},
    {"key": "branded", "name": "Branded & Fashion", "href": "/branded-cinematography",
     "blurb": "Campaigns and brand films for agencies and brands, from Nordic design to international reach."},
    {"key": "vp", "name": "Virtual Production", "href": "/virtualproduction-cinematography",
     "blurb": "LED volume and in-camera VFX. I tested a volume to answer one question for producers: when is it worth it?"},
]

VP_POST = {
    "slug": "virtual-production-led-volume-cinematographer",
    "title": "What I Learned Testing an LED Volume as a Cinematographer",
    "img": "media/img/vp-led-volume-hero.jpg",
}

# Citaten är hämtade från Wix-startsidan. Där står namnet före citatet
# (bekräftat av att Karin Sylwans LinkedIn-länk sitter på "highly skilled"-citatet,
# och att dramasidan tillskriver "never just decorative" David Stavenow).
QUOTES = [
    ("Nicklas is a source of reassurance for a director, while also possessing an open, experimental, and creative eye.", "Peter Lindmark", "Film Director, Writer"),
    ("His technical decisions are never just decorative. They serve emotion, purpose and story. As a storyteller, Nicklas is quite simply my preferred creative partner.", "David Stavenow", "Film Director, Writer"),
    ("A highly skilled Director of Photography. Very professional and a pleasure to work with. He always has the best interest of the production in mind without compromising quality.", "Karin Sylwan", "Project Manager"),
    ("I can always rely on his flexibility, sense of style, and skill as a cinematographer. A clear recommendation when a director has yet to choose a Director of Photography.", "Setareh Lundgren", "Film Producer"),
]

# Loggor länkas från Wikimedia Commons i piloten. Inför lansering: egna kopior i media/logos/.
WM = "https://upload.wikimedia.org/wikipedia/"
# Startsidan: bara de största namnen. Officiella loggor (Wikimedia Commons), gjorda vita, i media/logos/top/.
CLIENTS = [(n, "media/logos/top/" + f + ".png") for n, f in [
    ("SVT", "svt"), ("BBC", "bbc"), ("FOX", "fox"), ("Google", "google"),
    ("Spotify", "spotify"), ("Klarna", "klarna"),
    ("Polestar", "polestar"), ("Volvo", "volvo"), ("Zeekr", "zeekr"), ("H&M", "hm"), ("Uniqlo", "uniqlo"), ("IKEA", "ikea"),
]]

# Hela kundlistan från Wix-sidan, till branded-sidan. Utklippta ur skärmdumpen, byts mot riktiga loggfiler.
ALL_CLIENTS = [(n, "media/logos/" + f + ".png") for n, f in [
    ("Google", "google"), ("Liseberg", "liseberg"), ("Polestar", "polestar"), ("Ascom", "ascom"),
    ("IKEA", "ikea"), ("Pinchos", "pinchos"), ("Spotify", "spotify"), ("BBC", "bbc"),
    ("ICA", "ica"), ("AstraZeneca", "astrazeneca"), ("Zeekr", "zeekr"), ("Lynk & Co", "lynk-co"),
    ("Android", "android"), ("JM", "jm"), ("Mat.se", "mat-se"), ("Einride", "einride"),
    ("H&M", "hm"), ("Uniqlo", "uniqlo"), ("Apoteket", "apoteket"), ("Klarna", "klarna"),
    ("AJ", "aj"), ("Reach for Change", "reach-for-change"), ("Schweppes", "schweppes"), ("Stena Line", "stena-line"),
]]
# Kamerasystem längst ned. Typ: "mono" görs vit, "badge" visas i gråskala med sina detaljer.
GEAR = [
    ("ARRI", "media/logos/arri.png", 30, "mono"),
    ("Panavision", "media/logos/panavision.png", 40, "mono"),
    ("Sony CineAlta", WM + "commons/e/e4/Sony_CineAlta_logo_V3.png", 64, "mono"),
    ("RED Digital Cinema", "media/logos/red-badge.png", 66, "badge"),
    ("Canon Cinema EOS", "media/logos/canon-cinema-eos.png", 46, "mono"),
]

# FAQ från /projects på Wix-sidan (flyttas till /cinematography-process). Texten är oförändrad.
FAQ = [
    ("What is the role of a Director of Photography (DoP) in pre-production?", "In pre-production, a DoP collaborates with the director to analyze the script, break down visual storytelling elements, and plan the visual look of the film."),
    ("How does script analysis contribute to visual storytelling?", "Script analysis helps translate written words into visual concepts, determining camera angles, lighting, and composition for each scene."),
    ("Why is collaboration with the art director crucial in pre-production?", "Collaborating with the art director ensures sets, props, and set decoration align with the visual narrative, enhancing the overall storytelling."),
    ("What is the significance of location recce in the pre-production phase?", "Location recce involves identifying ideal settings that align with the director's vision, contributing to the visual cohesion of the film."),
    ("How do test shoots and technical reconnaissance contribute to pre-production?", "Test shoots and technical reconnaissance fine-tune camera and lighting techniques, ensuring every detail aligns with the script's visual requirements."),
    ("What value does a DoP bring to a film production?", "A skilled DoP adds value by bringing the project vision to life with technical expertise, reducing risk, and ensuring a smooth production process."),
    ("How does a DoP collaborate with the camera crew during pre-production?", "A DoP collaborates closely with the camera crew, discussing specific needs such as camera equipment and grip for unique setups."),
    ("What key responsibilities does a DoP handle on set during production?", "On set, a DoP oversees lighting, camera work, and ensures the director's vision is translated into visuals that convey the story's emotions and themes."),
    ("How can a DoP prevent expensive mistakes during production?", "With years of experience, a DoP can spot and address potential issues early, saving time, money, and ensuring a smoother production process."),
    ("What role does a DoP play in post-production?", "In post-production, a DoP contributes to the color grading process, shaping the film's visual narrative through fine-tuning colors, moods, and atmospheres."),
    ("How does a DoP collaborate with visual effects (SFX) teams in post-production?", "A DoP collaborates with SFX teams to enhance scenes or add surreal elements, extending their influence into the realm of visual effects."),
    ("How does a DoP collaborate with the entire team during production?", "A DoP is not just the visionary behind the lens but also the immediate point of contact for the entire team, ensuring effective communication and seamless collaboration."),
]

# Omdirigeringar (301) från gamla Wix-adresser. Fylls på när platshållarinlägget får ny adress.
REDIRECTS = [
    ("/projects", "/cinematography-process"),
    ("/copy-of-terms-and-conditions", "/privacypolicy"),
]
