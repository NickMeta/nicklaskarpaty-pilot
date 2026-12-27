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


# Ordning och urval enligt Nicklas filmbeslut 2026-12-17.
FILMS = {'drama': [{'t': 'Showreel',
            's': 'Nicklas Karpaty, FSF',
            'p': 'bunny',
            'id': '9f414360-d257-4ccb-8c5b-b00e6a469b9d',
            'img': 'media/img/showreel-thumb.jpg',
            'r169': True},
           {'t': 'Call of Cthulhu: Studier av mörket',
            's': 'Trailer',
            'p': 'bunny',
            'id': 'e18f68b3-7b8a-4789-a82a-7f26ff55d21b',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/e18f68b3-7b8a-4789-a82a-7f26ff55d21b/thumbnail_e9318c67.jpg'},
           {'t': 'Black Lake S2',
            's': 'Drama series',
            'p': 'bunny',
            'id': '3959d7c4-799f-4751-9787-095d3dad7bc4',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/3959d7c4-799f-4751-9787-095d3dad7bc4/thumbnail_28ffb43c.jpg'},
           {'t': 'Slave Queen', 's': 'Pilot outtakes', 'p': 'bunny', 'id': '79859cd3-3428-4cd9-b945-b8a9baad4bb9', 'img': 'media/img/slave-queen.jpg'},
           {'t': 'Golden Disc',
            's': 'Short film',
            'p': 'bunny',
            'id': '2158aa50-16e4-491c-8f6d-24a3eb4915ef',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/2158aa50-16e4-491c-8f6d-24a3eb4915ef/thumbnail_bd796f7b.jpg'},
           {'t': "Ibrahim's Journey",
            's': 'Short film',
            'p': 'bunny',
            'id': 'a973ddcd-94a5-47ab-a4b7-24ff1bbf7169',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/a973ddcd-94a5-47ab-a4b7-24ff1bbf7169/thumbnail_921386c7.jpg'},
           {'t': 'Belief',
            's': 'Short film',
            'p': 'bunny',
            'id': '2fd106fc-ccee-4396-948d-f8681f27d9ca',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/2fd106fc-ccee-4396-948d-f8681f27d9ca/thumbnail_b911b44a.jpg'},
           {'t': 'SVT Molanders',
            's': 'Intro scene',
            'p': 'vimeo',
            'id': '251651412',
            'img': 'https://i.vimeocdn.com/video/678164383-f007c2d7f6376d7f7d7e7061a2ba3783233a787367a7419a9358dec904ae6c57-d'},
           {'t': 'The Silence',
            's': 'Short film',
            'p': 'bunny',
            'id': 'c442d8c0-9c10-4874-aa84-ca89f96f1b09',
            'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/c442d8c0-9c10-4874-aa84-ca89f96f1b09/thumbnail_1d546b7a.jpg'},
           {'t': 'Fallet Hagamannen', 's': 'Drama documentary, trailer', 'p': 'youtube', 'id': '94LsxfBBANs', 'img': 'media/img/yt/94LsxfBBANs.jpg'}],
 'doc': [{'t': 'Bangla Dreams', 's': 'Feature documentary', 'p': 'bunny', 'id': '04c57ec4-3823-4386-b726-d87cea76df1b', 'img': 'media/img/bangla-dreams.jpg'},
         {'t': 'Never Give Up Son', 's': 'Documentary, trailer', 'p': 'youtube', 'id': 'LIP5n66ZJHk', 'img': 'media/img/yt/LIP5n66ZJHk.jpg'},
         {'t': 'The Man Behind the Throne', 's': 'Feature documentary, trailer', 'p': 'youtube', 'id': 'oE5xa_0Wr7E', 'img': 'media/img/yt/oE5xa_0Wr7E.jpg'},
         {'t': 'The Queen and I', 's': 'Feature documentary, trailer', 'p': 'youtube', 'id': 'BLQ9DbhnIRQ', 'img': 'media/img/yt/BLQ9DbhnIRQ.jpg'}],
 'bdoc': [{'t': 'Polestar, Pushing the prototype',
           's': 'Brand documentary',
           'p': 'bunny',
           'id': 'a1b63789-c6df-4512-aba1-f31a23a16787',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/a1b63789-c6df-4512-aba1-f31a23a16787/thumbnail_f5adbc2c.jpg'},
          {'t': 'Nordic InfuCare, New Initiative',
           's': 'Customer story',
           'p': 'bunny',
           'id': '5d810594-f94c-4ed7-ae59-ad5d12bb26d6',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/5d810594-f94c-4ed7-ae59-ad5d12bb26d6/thumbnail_e225c99c.jpg'},
          {'t': 'IKEA, Indoor playground',
           's': 'Brand documentary',
           'p': 'bunny',
           'id': 'ffc7af87-bd3a-4a1b-a1c5-a483f1bf753e',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/ffc7af87-bd3a-4a1b-a1c5-a483f1bf753e/thumbnail_90064a71.jpg'},
          {'t': 'Reach for Change, Tanzania',
           's': 'Impact story',
           'p': 'bunny',
           'id': 'a90d32fe-fa88-4df0-b334-9f3af80fde78',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/a90d32fe-fa88-4df0-b334-9f3af80fde78/thumbnail_0d88ce80.jpg'},
          {'t': 'Château Smith Haut Lafitte, Care',
           's': 'Brand documentary',
           'p': 'bunny',
           'id': 'c91b1826-e239-47a8-8d21-006c969cb9ee',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/c91b1826-e239-47a8-8d21-006c969cb9ee/thumbnail_543b52b1.jpg'},
          {'t': 'IKEA, Bring Your Own Chair',
           's': 'Behind the scenes',
           'p': 'bunny',
           'id': 'dfd3af7f-1326-4682-9450-1825fd01bcbb',
           'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/dfd3af7f-1326-4682-9450-1825fd01bcbb/thumbnail_feaa453c.jpg'},
          {'t': 'Intel Hero - Eskil',
           's': 'Customer story, Intel',
           'p': 'vimeo',
           'id': '680069071',
           'img': 'https://i.vimeocdn.com/video/1378464681-aeb4d75e9d636beebd5e1ad103603bfcac75d646fa63317ef0ebce3a23b00293-d_1280x720'},
          {'t': 'Google Play Award - Stuart',
           's': 'Customer story, Google Play',
           'p': 'vimeo',
           'id': '1035564320',
           'img': 'https://i.vimeocdn.com/video/1957102719-b92f095c3b11555487a863fbd181cf458da5b9ca7a7ffd347206054bc17f800a-d_1280x720'}],
 'branded': [{'t': 'Volvo, In good hands',
              's': 'Campaign film',
              'p': 'bunny',
              'id': '49d01c30-a9c9-4c1c-9b89-f6589e7b9e84',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/49d01c30-a9c9-4c1c-9b89-f6589e7b9e84/thumbnail_0d0be466.jpg',
              'cat': 'brand'},
             {'t': 'Pinchos',
              's': 'Brand film',
              'p': 'bunny',
              'id': 'ddb4244d-38e1-43f5-96c1-6f9f7dba64b1',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/ddb4244d-38e1-43f5-96c1-6f9f7dba64b1/thumbnail_a0b7d552.jpg',
              'cat': 'brand'},
             {'t': 'Zeekr 007',
              's': 'Design film',
              'p': 'bunny',
              'id': '5244615d-e840-4937-b6d8-53db5a6e3875',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/5244615d-e840-4937-b6d8-53db5a6e3875/thumbnail_8fee1829.jpg',
              'cat': 'brand'},
             {'t': 'Polestar Precept',
              's': 'From Concept to Car, ep. 3',
              'p': 'youtube',
              'id': 'GmVsIdWZknA',
              'img': 'media/img/yt/GmVsIdWZknA.jpg',
              'cat': 'brand'},
             {'t': 'LO',
              's': 'Campaign film',
              'p': 'bunny',
              'id': '164a9fbc-1192-4264-9fde-ec93232419ca',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/164a9fbc-1192-4264-9fde-ec93232419ca/thumbnail_481b5f8b.jpg',
              'cat': 'brand'},
             {'t': 'Recharge, At Sea',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'bbcfcf1f-63de-42c1-b7d0-2d601770f611',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/bbcfcf1f-63de-42c1-b7d0-2d601770f611/thumbnail_0ea3ba14.jpg',
              'cat': 'brand'},
             {'t': 'JM, Nykär',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'fd3f11f4-3bf8-47d5-a468-9dea5d531a2e',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/fd3f11f4-3bf8-47d5-a468-9dea5d531a2e/thumbnail_e62c1fc9.jpg',
              'cat': 'brand'},
             {'t': 'Polestar Precept',
              's': 'From Concept to Car, ep. 6',
              'p': 'youtube',
              'id': 'cMAUwUPtQkg',
              'img': 'media/img/yt/cMAUwUPtQkg.jpg',
              'cat': 'brand'},
             {'t': 'Polestar Precept',
              's': 'From Concept to Car, ep. 10',
              'p': 'youtube',
              'id': 'CpEOXyUXjfM',
              'img': 'media/img/yt/CpEOXyUXjfM.jpg',
              'cat': 'brand'},
             {'t': 'Recharge, The Cottage',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'ce3d793a-bda3-407e-acf7-25b566f51ca3',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/ce3d793a-bda3-407e-acf7-25b566f51ca3/thumbnail_5143b92e.jpg',
              'cat': 'brand'},
             {'t': 'Uppsala, Tourism', 's': 'Place branding', 'p': 'youtube', 'id': 'ojyesPuqPIQ', 'img': 'media/img/yt/ojyesPuqPIQ.jpg', 'cat': 'brand'},
             {'t': 'Mat.se, Anywhere', 's': 'Commercial', 'p': 'youtube', 'id': '_Bx2L2DiFa8', 'img': 'media/img/yt/mat-se-anywhere.jpg', 'cat': 'brand'},
             {'t': 'LG, Best experienced in the dark',
              's': 'Commercial',
              'p': 'youtube',
              'id': 'ANjeNOyIH6A',
              'img': 'media/img/yt/ANjeNOyIH6A.jpg',
              'cat': 'brand'},
             {'t': 'IKEA, Soft toys', 's': 'Commercial', 'p': 'youtube', 'id': 'l2l1fUxHTx0', 'img': 'media/img/yt/l2l1fUxHTx0.jpg', 'cat': 'brand'},
             {'t': 'La Manufacture de Rubans III',
              's': 'Fashion',
              'p': 'bunny',
              'id': '97c8c093-7c8d-4534-a328-754d75e96e02',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/97c8c093-7c8d-4534-a328-754d75e96e02/thumbnail_07e5c3cf.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Cots',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'fae2e739-9382-495b-9579-cc2dbc164fa5',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/fae2e739-9382-495b-9579-cc2dbc164fa5/thumbnail_de07843f.jpg',
              'cat': 'lifestyle'},
             {'t': 'Fashion film, Glommen',
              's': 'Fashion',
              'p': 'bunny',
              'id': '417c2f5a-4836-47f8-b3ed-0e972fa715dd',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/417c2f5a-4836-47f8-b3ed-0e972fa715dd/thumbnail_f09a79b9.jpg',
              'cat': 'lifestyle'},
             {'t': 'La Manufacture de Rubans',
              's': 'Fashion',
              'p': 'bunny',
              'id': 'ad9dde1c-e022-4a45-a100-68f49986133c',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/ad9dde1c-e022-4a45-a100-68f49986133c/thumbnail_36e1f101.jpg',
              'cat': 'lifestyle'},
             {'t': 'La Manufacture de Rubans II',
              's': 'Fashion',
              'p': 'bunny',
              'id': '0037d814-c86a-40d0-a073-76de9e102d20',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/0037d814-c86a-40d0-a073-76de9e102d20/thumbnail_c6103c5b.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Synchronized',
              's': 'Commercial',
              'p': 'bunny',
              'id': '037ced71-f01d-4797-a29a-9032414b0f81',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/037ced71-f01d-4797-a29a-9032414b0f81/thumbnail_184de739.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Super-8',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'e567d9bb-6663-4b31-96d9-7e8c9a7d65c5',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/e567d9bb-6663-4b31-96d9-7e8c9a7d65c5/thumbnail_ee6c11fe.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Sofas',
              's': 'Commercial',
              'p': 'bunny',
              'id': '9daaebbe-16d9-4f84-a505-a7162b37fb85',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/9daaebbe-16d9-4f84-a505-a7162b37fb85/thumbnail_b72692ba.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Bedrooms',
              's': 'Commercial',
              'p': 'bunny',
              'id': '2d23c8b2-b7c4-4129-9f06-67788cee2e53',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/2d23c8b2-b7c4-4129-9f06-67788cee2e53/thumbnail_feba941e.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA, Bed Linens',
              's': 'Commercial',
              'p': 'bunny',
              'id': 'c3ce3571-f74f-4f49-8611-70096eac5dff',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/c3ce3571-f74f-4f49-8611-70096eac5dff/thumbnail_32be9d1c.jpg',
              'cat': 'lifestyle'},
             {'t': 'AJ Produkter, 40 years', 's': 'Commercial', 'p': 'youtube', 'id': 'VC0nW4ISrNQ', 'img': 'media/img/yt/VC0nW4ISrNQ.jpg', 'cat': 'lifestyle'},
             {'t': 'IKEA, Cultivating Creativity',
              's': 'Brand film',
              'p': 'bunny',
              'id': 'f113aea5-9c87-49a1-93b3-cfc863bbf414',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/f113aea5-9c87-49a1-93b3-cfc863bbf414/thumbnail_d7b1ea20.jpg',
              'cat': 'lifestyle'},
             {'t': 'IKEA Catalogue 2016', 's': 'Commercial', 'p': 'youtube', 'id': 'V2KkGtP8PM8', 'img': 'media/img/yt/V2KkGtP8PM8.jpg', 'cat': 'lifestyle'},
             {'t': 'IKEA, Do it your way', 's': 'Commercial', 'p': 'youtube', 'id': 'qZ7OvIUiEBU', 'img': 'media/img/yt/qZ7OvIUiEBU.jpg', 'cat': 'lifestyle'},
             {'t': 'AJ Produkter, Information overload',
              's': 'Commercial',
              'p': 'youtube',
              'id': 'znSscvtz-ZA',
              'img': 'media/img/yt/znSscvtz-ZA.jpg',
              'cat': 'lifestyle'},
             {'t': "Ascom, Tammy's Story",
              's': 'Brand film',
              'p': 'bunny',
              'id': '97c53c64-0ea6-4061-a385-a7b2aef3b405',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/97c53c64-0ea6-4061-a385-a7b2aef3b405/thumbnail_20db5c22.jpg',
              'cat': 'b2b'},
             {'t': 'Intel Hero - Eskil',
              's': 'Customer story, Intel',
              'p': 'vimeo',
              'id': '680069071',
              'img': 'https://i.vimeocdn.com/video/1378464681-aeb4d75e9d636beebd5e1ad103603bfcac75d646fa63317ef0ebce3a23b00293-d_1280x720',
              'cat': 'b2b'},
             {'t': 'Google Play Award - Stuart',
              's': 'Customer story, Google Play',
              'p': 'vimeo',
              'id': '1035564320',
              'img': 'https://i.vimeocdn.com/video/1957102719-b92f095c3b11555487a863fbd181cf458da5b9ca7a7ffd347206054bc17f800a-d_1280x720',
              'cat': 'b2b'},
             {'t': 'Sunt Arbetsliv, Prehabguiden',
              's': 'Information film',
              'p': 'bunny',
              'id': '9783ec71-84f4-4e28-9836-1d6580322ee3',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/9783ec71-84f4-4e28-9836-1d6580322ee3/thumbnail_0dd3fbc2.jpg',
              'cat': 'b2b'},
             {'t': 'Spotify, Across screens',
              's': 'Customer story, Android Developers',
              'p': 'youtube',
              'id': '9_vbo6BZ0VU',
              'img': 'media/img/yt/9_vbo6BZ0VU.jpg',
              'cat': 'b2b'},
             {'t': 'Spotify on Wear OS',
              's': 'Customer story, Android Developers',
              'p': 'youtube',
              'id': 'URx8_ZRR7ls',
              'img': 'media/img/yt/URx8_ZRR7ls.jpg',
              'cat': 'b2b'},
             {'t': 'Ascom, Care Communications',
              's': 'Brand film',
              'p': 'bunny',
              'id': '65157305-d32f-46f4-af3a-28f39682a724',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/65157305-d32f-46f4-af3a-28f39682a724/thumbnail_4d06bfb5.jpg',
              'cat': 'b2b'},
             {'t': 'UNIQLO, LifeWear for Tokyo', 's': 'Brand film', 'p': 'youtube', 'id': 'boXXfnJQSbg', 'img': 'media/img/yt/boXXfnJQSbg.jpg', 'cat': 'b2b'},
             {'t': 'ScandiNova and CERN', 's': 'Customer story', 'p': 'youtube', 'id': 'B_JgFQIzM8w', 'img': 'media/img/yt/B_JgFQIzM8w.jpg', 'cat': 'b2b'},
             {'t': 'Idrottsbrevet, Linnéa Claeson',
              's': 'Campaign film',
              'p': 'youtube',
              'id': 'Bj-eYhQQ9NI',
              'img': 'media/img/yt/Bj-eYhQQ9NI.jpg',
              'cat': 'b2b'},
             {'t': 'Idrottsbrevet, Different perspectives',
              's': 'Campaign film',
              'p': 'youtube',
              'id': '1jz9x8Z31_I',
              'img': 'media/img/yt/1jz9x8Z31_I.jpg',
              'cat': 'b2b'},
             {'t': 'ICA, Less is more',
              's': 'Social, vertical, incl. BTS',
              'p': 'bunny',
              'id': '3ae96f48-c52c-4647-81fe-c96758115db1',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/3ae96f48-c52c-4647-81fe-c96758115db1/thumbnail_3.jpg',
              'r916': True,
              'cat': 'social'},
             {'t': 'ICA, Less is more II',
              's': 'Social, vertical',
              'p': 'bunny',
              'id': 'dad914e2-5459-46da-9f6b-e0ebf0b3d9d9',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/dad914e2-5459-46da-9f6b-e0ebf0b3d9d9/thumbnail_1.jpg',
              'r916': True,
              'cat': 'social'},
             {'t': 'ICA, Less is more III',
              's': 'Social, vertical',
              'p': 'bunny',
              'id': 'b97aca4a-a1a8-45f1-a50f-8b5cf7d702c4',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/b97aca4a-a1a8-45f1-a50f-8b5cf7d702c4/thumbnail_3.jpg',
              'r916': True,
              'cat': 'social'},
             {'t': 'ICA, Maxi',
              's': 'Social, vertical',
              'p': 'bunny',
              'id': '92a16a94-b76d-4198-8c3c-df92e3854233',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/92a16a94-b76d-4198-8c3c-df92e3854233/thumbnail_2.jpg',
              'r916': True,
              'cat': 'social'},
             {'t': 'ICA, Maxi II',
              's': 'Social, vertical',
              'p': 'bunny',
              'id': '9877986d-2f64-4000-ab5c-a5adfb15733e',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/9877986d-2f64-4000-ab5c-a5adfb15733e/thumbnail_2.jpg',
              'r916': True,
              'cat': 'social'},
             {'t': 'Napoleon Majoran',
              's': 'Music video',
              'p': 'bunny',
              'id': '7f5cc2b8-926a-45bc-8a4e-b8269d4a6310',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/7f5cc2b8-926a-45bc-8a4e-b8269d4a6310/thumbnail_e5c1740b.jpg',
              'cat': 'music'},
             {'t': 'ICA, Maxi III',
              's': 'Social, vertical',
              'p': 'bunny',
              'id': 'e0a1655c-81a1-4c84-93d8-e9b3c14a3f38',
              'img': 'https://vz-4fa8cbe4-d2f.b-cdn.net/e0a1655c-81a1-4c84-93d8-e9b3c14a3f38/thumbnail_1.jpg',
              'r916': True,
              'cat': 'social'}]}
# Filmer utan video-ID (väntar på uppladdning) visas inte än.
for _k in FILMS:
    FILMS[_k] = [f for f in FILMS[_k] if f.get('id')]

# Antal filmer per genre på startsidan. Documentary visar två av varje del.
HOME_COUNT = {"drama": 6, "branded": 6}

# Branded delas i kategorier. Nyckel = filmens id, värde = kategori.
BRANDED_PARTS = [
    ("brand", "Brand Communication", "Campaigns, commercials and design films where every frame has to feel like the brand. I build the look around its identity and the story it wants to tell, from the hero film to the cutdowns."),
    ("lifestyle", "Fashion & Lifestyle", "Stories about how a garment, a room or a way of living feels. I know how to hold the brand's visual language while delivering for campaign, e-commerce and social in the same production."),
    ("b2b", "Customer Stories & B2B", "Films that make a product or a service understandable through the people who use it. I work discreetly in offices, factories and clinical settings and keep the image true to the company behind it."),
    ("social", "Social Media", "Short stories built to catch attention in the first seconds, often without sound. I frame for 9:16, 4:5 and 1:1 from the start, so the brand looks right on every platform."),
    ("music", "Music Video", "Visual storytelling led by the music, the artist and the rhythm of the edit. A format with room to push light, lens and movement further while staying true to the artist's identity."),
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
    ("doc", "Documentary Films", "Feature, broadcast and independent documentaries, where the story unfolds in front of the camera and rarely happens twice. I work close to people, often with a small crew, and shoot with the edit in mind."),
    ("bdoc", "Branded Documentary", "Real people telling a story that also belongs to a brand or an organisation. I combine a documentary eye with brand awareness, across interviews, customer cases, B2B and observational films."),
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
    ("IKEA", "ikea"), ("Pinchos", "pinchos"), ("Spotify", "spotify"), ("Ardian", "ardian"),
    ("ICA", "ica"), ("AstraZeneca", "astrazeneca"), ("Zeekr", "zeekr"), ("Lynk & Co", "lynk-co"),
    ("Android", "android"), ("JM", "jm"), ("Mat.se", "mat-se"), ("Einride", "einride"),
    ("H&M", "hm"), ("Uniqlo", "uniqlo"), ("Apoteket", "apoteket"), ("Klarna", "klarna"),
    ("AJ", "aj"), ("Intel", "intel"), ("Schweppes", "schweppes"), ("Stena Line", "stena-line"),
]]
# Kamerasystem längst ned. Typ: "mono" görs vit, "badge" visas i gråskala med sina detaljer.
GEAR = [
    ("ARRI", "media/logos/arri.png", 30, "mono"),
    ("Panavision", "media/logos/panavision.png", 40, "mono"),
    ("Sony CineAlta", WM + "commons/e/e4/Sony_CineAlta_logo_V3.png", 64, "mono"),
    ("RED Digital Cinema", "media/logos/red-badge.png", 66, "badge"),
    ("Canon Cinema EOS", "media/logos/canon-cinema-eos.png", 46, "mono"),
]

# FAQ på /cinematography-process. Omskriven 2026-12-17 i jag-form.
FAQ = [
    ("How do you start on a new project?", "With the script or the brief, and a conversation with the director. I want to know what the story is really about before I talk about cameras or lenses. Once we agree on that, most of the visual decisions start to follow."),
    ("Do you have a particular style?", "I don't bring a fixed look from job to job. A gritty series, an intimate documentary and a campaign for a car need different answers. What stays the same is that light, lens and movement have to serve the story."),
    ("How do you prepare for a shoot?", "I want the big decisions made in prep, where they are cheap. That means recces, tests where they are needed and often AI-driven previsualisation, so the director, the producer and I can look at the same images and agree before the shooting day."),
    ("What are you like to work with on set?", "Calm, clear and prepared. I run camera, grip and light so that the director can stay with the performance. I'm happy to try things, and I'll say early if an idea is going to cost more time than it gives."),
    ("How do you work with producers and budgets?", "I treat the budget as part of the creative brief. I'll tell you where I think the money will show on screen and where we can save, and I plan the days so that we get what the film needs without surprises."),
    ("Are you involved in the grade?", "Yes. The look is decided before we shoot, and I work with a professional colourist to develop a LUT that fits the film. I follow it through to the grade, so that the finished image is the one we planned."),
]

# Omdirigeringar (301) från gamla Wix-adresser. Fylls på när platshållarinlägget får ny adress.
REDIRECTS = [
    ("/projects", "/cinematography-process"),
    ("/copy-of-terms-and-conditions", "/privacypolicy"),
    ("/termsandconditions", "/privacypolicy#terms"),
    ("/ai-branding-visuals", "/content-ai"),
    # Fanns som omdirigeringar i Wix (hämtade 2026-12-27)
    ("/content", "/cinematography-process"),
    ("/projects-8", "/content-ai"),
    ("/copy-of-downloads", "/privacypolicy#terms"),
    # Borttagen Wix-sida som fortfarande visas i Google
    ("/instagram", "/"),
]

# Gamla svenska Wix-adresser (404 på Wix i dag, men 44 klick från Google på /sv senaste 16 månaderna).
# 302 = tillfälligt, eftersom en svensk version kommer. Ta bort raderna när /sv/ byggs.
REDIRECTS_SV = [
    ("/sv", "/"),
    ("/sv/projects", "/cinematography-process"),
    ("/sv/content", "/cinematography-process"),
    ("/sv/instagram", "/"),
    ("/sv/termsandconditions", "/privacypolicy#terms"),
    ("/sv/ai-branding-visuals", "/content-ai"),
    ("/sv/*", "/:splat"),
]
