import json, datetime

# Raw rows from the Knesset MK lobby API + OData (18 Dec 2026):
# [MkId, name_he, name_en, factionId, genderId(1=m,2=f), birthYear, dob_text, firstMK, firstGov, govRoleTypes]
RAW = [
[1136,"כמיל אבו רוקן","Camil Abu Roken",1118,1,1958,"September 13, 1958",2026,"","10"],
[953,"אמיר אוחנה","Amir Ohana",1113,1,1976,"March 15, 1976",2015,2019,""],
[1138,"טל אוחנה חכמון","Tal Ohana Hakmon",1118,2,1984,"March 17, 1984","","",""],
[970,"ינון אזולאי","Yinon Azoulay",1116,1,1979,"July 10, 1979",2018,"",""],
[1092,"גדי איזנקוט","Gadi Eisenkot",1118,1,1960,"May 19, 1960",2022,2023,"1/7"],
[1139,"תאיר איפרגן","Tair Ifergan",1118,2,1979,"October 5, 1979",2026,2026,"7"],
[1140,"איתמר איתם","Itamar Eitam",1114,1,1981,"March 18, 1981",2026,"",""],
[1141,"איברהים אל טורי","Ibrahim Altori",1123,1,1982,"November 11, 1982",2026,"",""],
[1093,"ואליד אלהואשלה","Waleed Alhwashla",1123,1,1981,"October 11, 1981",2022,"",""],
[1096,"עמיחי אליהו","Amichay Eliyahu",1121,1,1979,"April 24, 1979",2022,2022,""],
[1143,"חסן אלנסאסרה","Hasan Elnasassra",1115,1,1960,"November 29, 1960",2026,"",""],
[912,"דוד אמסלם","David Amsalem",1113,1,1960,"August 11, 1960",2015,2019,""],
[861,"יעקב אשר","Yaakov Asher",1117,1,1965,"July 2, 1965",2013,"","10"],
[1039,"אוריאל בוסו","Uriel Busso",1116,1,1973,"September 13, 1973",2020,2023,""],
[1055,"חיים ביטון","Haim Biton",1116,1,1978,"January 17, 1978",2021,2022,""],
[914,"דוד ביטן","David Bitan",1113,1,1960,"April 8, 1960",2015,"",""],
[1095,"בועז ביסמוט","Boaz Bismuth",1113,1,1964,"November 25, 1964",2022,"",""],
[1144,"דבורה בכר","Dvora Bachar",1118,2,1982,"April 1, 1982","","","10"],
[1049,"ולדימיר בליאק","Vladimir Beliak",1111,1,1973,"August 16, 1973",2021,"",""],
[915,"מירב בן ארי","Merav Ben Ari",1111,2,1975,"November 13, 1975",2015,2026,"7"],
[1022,"רם בן ברק","Ram Ben Barak",1111,1,1958,"April 1, 1958",2019,"",""],
[1056,"איתמר בן גביר","Itamar Ben Gvir",1121,1,1976,"May 6, 1976",2021,2022,""],
[906,"יואב בן צור","Yoav Ben Tzur",1116,1,1958,"June 11, 1958",2014,2022,""],
[1145,"רפאל בן שטרית","Refael Ben Shitrit",1119,1,1966,"January 2, 1966",2026,"",""],
[864,"נפתלי בנט","Naftali Bennett",1111,1,1972,"March 25, 1972",2013,2013,""],
[1146,"יעקב ברדוגו","Jacob Bardugo",1113,1,1965,"March 23, 1965",2026,"",""],
[1188,"רון ברקאי","Ron Barkai",1118,1,1979,"August 31, 1979",2026,"",""],
[974,"ניר ברקת","Nir Barkat",1113,1,1959,"October 19, 1959",2019,2022,""],
[1186,"סומייה בשיר","Somaya Bashir",1112,2,1974,"June 23, 1974",2026,"",""],
[919,"יוסף ג'בארין","Yousef Jabareen",1115,1,1972,"February 23, 1972",2015,"",""],
[1147,"טליק גואילי","Talik Guili",1113,2,1970,"May 14, 1970",2026,"",""],
[1098,"טלי גוטליב","Tally Gotliv",1121,2,1975,"November 3, 1975",2022,"",""],
[33,"אלי גולדשמידט","Elie Goldschmidt",1113,1,1953,"October 17, 1953",1992,"",""],
[1027,"יאיר גולן","Yair Golan",1112,1,1962,"May 14, 1962",2019,2026,"5/7"],
[1149,"פאתן גטאס","Faten Ghattas",1115,1,1960,"June 2, 1960",2026,"",""],
[981,"איתן גינזבורג","Eitan Ginzburg",1111,1,1977,"January 25, 1977",2019,2021,"7"],
[723,"גילה גמליאל","Gila Gamliel",1113,2,1974,"February 24, 1974",2003,2015,""],
[1150,"אושרת גני גונן","Oshrat Gani Gonen",1118,2,1971,"January 20, 1971",2026,2026,"7"],
[1151,"חנמאל דורפמן","Chanamel Dorfman",1121,1,1995,"January 7, 1995",2026,"",""],
[1152,"אחמד דראושה","Ahmad Darawsha",1115,1,1989,"June 5, 1989",2026,"",""],
[1154,"ענבר הרוש גיטי","Inbar Harush Gity",1118,2,1982,"July 9, 1982",2026,"",""],
[1155,"יהודה וויספיש","Yehuda Weisfish",1117,1,1985,"November 6, 1985",2026,"",""],
[1102,"יצחק שמעון וסרלאוף","Yitzhak Shimon Wasserlauf",1121,1,1992,"August 14, 1992",2022,2022,""],
[1156,"נהאיה ושאחי","Nihaya Wishahy",1115,2,1975,"October 20, 1975",2026,"",""],
[1190,"ניסן זאבי","Nisan Zeevi",1111,1,None,"",2026,"",""],
[922,"מכלוף מיקי זוהר","Miki Zohar",1113,1,1980,"March 28, 1980",2015,2022,""],
[1157,"האיתם זחאלקה","Haytham Zahalka",1115,1,1987,"March 29, 1987",2026,"",""],
[1158,"ישראל זרי","Israel Zari",1118,1,1990,"July 23, 1990",2026,"",""],
[1184,"ניר חג'בי","Nir Hagbi",1118,1,1974,"September 1, 1974",2026,"",""],
[1103,"יאסר חוג'יראת","Yasir Hujeirat",1123,1,1965,"December 19, 1965",2022,"",""],
[1032,"אימאן ח'טיב יאסין","Iman Khatib Yassin",1123,2,1964,"October 23, 1964",2020,"",""],
[1026,"ווליד טאהא","Waleed Taha",1123,1,1968,"September 7, 1968",2019,"",""],
[1159,"יפה טבג'ה","Yaffa Tebeje",1118,2,1989,"August 25, 1989",2026,"",""],
[208,"אחמד טיבי","Ahmad Tibi",1115,1,1958,"December 19, 1958",1999,"",""],
[1043,"יוסף טייב","Yosef Taieb",1116,1,1981,"February 15, 1981",2020,"",""],
[996,"יעקב טסלר","Yaakov Tesler",1117,1,1973,"June 27, 1973",2019,"",""],
[1161,"ענבר יחזקאלי","Inbar Yehezkeli",1118,2,1977,"June 26, 1977",2026,"",""],
[928,"אלי כהן","Eli Cohen",1113,1,1972,"October 3, 1972",2015,2017,""],
[1104,"אלמוג כהן","Almog Cohen",1113,1,1988,"January 12, 1988",2022,"",""],
[1162,"יורם כהן","Yoram Cohen",1118,1,1960,"October 15, 1960",2026,2026,"5"],
[1006,"מירב כהן","Meirav Cohen",1111,2,1983,"August 26, 1983",2019,2020,""],
[1030,"מתן כהנא","Matan Kahana",1118,1,1972,"July 29, 1972",2019,2021,""],
[1013,"עופר כסיף","Ofer Cassif",1115,1,1964,"December 25, 1964",2019,"",""],
[976,"אופיר כץ","Ofir Katz",1113,1,1980,"May 19, 1980",2019,"",""],
[212,"חיים כץ","Haim Katz",1113,1,1947,"December 21, 1947",1999,2015,""],
[69,"ישראל כץ","Israel Katz",1113,1,1955,"September 21, 1955",1998,2003,""],
[1163,"מהא כרכבי סבאח","Maha Karkabi Sabbah",1115,2,1971,"January 8, 1971",2026,"",""],
[826,"יריב לוין","Yariv Levin",1113,1,1969,"June 22, 1969",2009,2015,""],
[214,"אביגדור ליברמן","Avigdor Liberman",1119,1,1958,"June 5, 1958",1999,2001,"4/7"],
[1164,"טליה לנקרי","Talya Lankry",1119,2,1970,"June 10, 1970",2026,"",""],
[1081,"גבי לסקי","Gaby Lasky",1112,2,1967,"March 18, 1967",2021,"",""],
[1165,"אלישע מדן","Elisha Medan",1113,1,1979,"May 28, 1979",2026,"",""],
[1166,"צבי מור","Tzvi Mor",1114,1,1976,"September 15, 1976",2026,"",""],
[956,"יוליה מלינובסקי","Yulia Malinovsky",1119,2,1975,"September 5, 1975",2016,"",""],
[957,"מיכאל מלכיאלי","Michael Malkieli",1116,1,1982,"October 7, 1982",2016,2022,""],
[1167,"עבד אלכרים מסרי","Abdalkrem Masre",1123,1,1962,"October 21, 1962",2026,"",""],
[1168,"שאול מרידור","Shaul Meridor",1118,1,1976,"June 17, 1976",2026,2026,"7"],
[1153,"מיכל נגרי","Michal Negri",1111,2,1966,"July 29, 1966",2026,"",""],
[1169,"ברוריה נעים ארמן","Bruria Naim Erman",1111,2,1972,"September 22, 1972",2026,"","13"],
[90,"בנימין נתניהו","Benjamin Netanyahu",1113,1,1949,"October 21, 1949",1988,1996,""],
[995,"יואב סגלוביץ'","Yoav Segalovitz",1123,1,1959,"April 23, 1959",2019,"",""],
[994,"יבגני סובה","Evgeny Sova",1119,1,1980,"August 29, 1980",2019,"",""],
[1108,"לימור סון הר מלך","Limor Son Har-Melech",1121,2,1979,"July 30, 1979",2022,"",""],
[1189,"אמיר סטרוגו","Amir Strugo",1111,1,None,"",2026,"",""],
[884,"אורית מלכה סטרוק","Orit Strock",1114,2,1960,"March 15, 1960",2013,2022,""],
[936,"בצלאל סמוטריץ'","Bezalel Smotrich",1114,1,1980,"February 27, 1980",2015,2019,""],
[1109,"משה סעדה","Moshe Saada",1113,1,1972,"September 14, 1972",2022,"",""],
[725,"גדעון סער","Gideon Sa'ar",1113,1,1966,"December 9, 1966",2003,2009,""],
[1007,"מנסור עבאס","Mansour Abbas",1123,1,1974,"April 22, 1974",2019,"",""],
[1170,"בכר עואודה","Bakr Awawda",1115,1,1967,"June 11, 1967",2026,"",""],
[964,"יוסף עטאונה","Yousef Atawna",1115,1,1966,"October 26, 1966",2017,"",""],
[992,"חוה אתי עטייה","Etty Atia",1113,2,1960,"February 12, 1960",2019,"",""],
[837,"חמד עמאר","Hamad Amar",1119,1,1964,"November 5, 1964",2009,2021,"10"],
[941,"רועי פולקמן","Roy Folkman",1118,1,1975,"August 5, 1975",2015,"",""],
[1172,"דוד פטר","David Peter",1113,1,1987,"May 7, 1987",2026,"",""],
[885,"משה זלמן פייגלין","Moshe Feiglin",1124,1,1962,"July 31, 1962",2013,"",""],
[1001,"יצחק פינדרוס","Yitzhak Pindrus",1117,1,1971,"July 20, 1971",2019,"",""],
[1173,"יאיא (יאיר) פינק","Yaya (Yair) Fink",1112,1,1984,"June 14, 1984",2026,"",""],
[103,"מאיר פרוש","Meir Porush",1117,1,1955,"June 11, 1955",1996,2023,""],
[1174,"אליסף פרץ","Elyasaf Peretz",1118,1,1986,"December 27, 1986",2026,"",""],
[978,"אורית פרקש הכהן","Orit Farkash Hacohen",1118,2,1970,"December 29, 1970",2019,2020,"7"],
[945,"יואב קיש","Yoav Kisch",1113,1,1968,"December 6, 1968",2015,2022,""],
[1114,"יצחק קרויזר","Yitzhak Kroizer",1121,1,1985,"September 7, 1985",2023,"",""],
[1011,"שלמה קרעי","Shlomo Karhi",1113,1,1982,"April 6, 1982",2019,2022,""],
[831,"מירי רגב","Miri Regev",1113,2,1965,"May 26, 1965",2009,2015,""],
[1185,"משה רדמן","Moshe Radman",1112,1,1984,"October 6, 1984",2026,"",""],
[895,"מיכל רוזין","Michal Rozin",1112,2,1969,"June 25, 1969",2013,"",""],
[1175,"משה רוזנטל","Moshe Rozental",1117,1,1975,"April 7, 1975",2026,"","12"],
[1067,"שמחה רוטמן","Simcha Rothman",1114,1,1980,"August 13, 1980",2021,"",""],
[1176,"עמרי רונן","Omri Ronen",1112,1,1992,"May 24, 1992",2026,"",""],
[1177,"אלקס ריף","Alex Rif",1118,2,1986,"February 8, 1986",2026,"",""],
[1178,"אליקים שטארק","Elyakim Stark",1117,1,1991,"May 27, 1991",2026,"",""],
[899,"אלעזר שטרן","Elazar Stern",1118,1,1956,"August 25, 1956",2013,2021,"7"],
[1070,"עמיחי שיקלי","Amichai Chikli",1113,1,1981,"September 12, 1981",2021,2022,""],
[1112,"נאור שירי","Naor Shiri",1111,1,1985,"May 1, 1985",2022,"",""],
[1179,"יונתן שלו","Jonathan Shalev",1111,1,2002,"October 13, 2002",2026,"",""],
[1180,"שירה שפירא","Shira Shapiro",1118,2,1975,"May 26, 1975",2026,2026,"7"],
[1187,"נמרוד שפר","Nimrod Sheffer",1112,1,1961,"March 16, 1961",2026,"","10"],
[1181,"שרון שרעבי","Sharon Sharabi",1119,1,1975,"April 12, 1975",2026,"",""],
[1182,"ארז תדמור","Erez Tadmor",1113,1,1980,"August 14, 1980",2026,"",""],
# Ministers who are not MKs (party = faction whose seat they gave up, Knesset replacements list;
# Kushnir: Yisrael Beytenu per press reports)
[878,"יאיר לפיד","Yair Lapid",1111,1,1963,"November 5, 1963",2013,2013,"min"],
[951,"עודד פורר","Oded Forer",1119,1,1977,"May 30, 1977",2015,2021,"min"],
[1024,"אלכס קושניר","Alex Kushnir",1119,1,1978,"November 2, 1978",2019,2026,"min"],
[1066,"גלעד קריב","Gilad Kariv",1112,1,1973,"November 30, 1973",2021,2026,"min"],
[1068,"אפרת רייטן מרום","Efrat Rayten Marom",1112,2,1972,"May 15, 1972",2021,2026,"min"],
[1082,"נעמה לזימי","Naama Lazimi",1112,2,1986,"January 11, 1986",2021,2026,"min"],
[1099,"יצחק גולדקנופ","Yitzhak Goldknopf",1117,1,1950,"October 30, 1950",2022,2022,"min"],
[1137,"לירן אבישר בן חורין","Liran Avisar Ben Horin",1111,2,1976,"August 30, 1976",2026,2026,"min"],
[1142,"עדי אלטשולר","Adi Altschuler",1118,2,1986,"November 23, 1986",2026,2026,"min"],
[1160,"קרן טרנר","Keren Terner",1111,2,1979,"May 3, 1979",2026,2026,"min"],
[1183,"נעם תיבון","Noam Tibon",1111,1,1962,"March 4, 1962",2026,2026,"min"],
]

PARTIES = {
  1113: {"he": "הליכוד", "en": "Likud", "color": "#1f56c4"},
  1118: {"he": "ישר!", "en": "Yashar!", "color": "#0b8f86"},
  1111: {"he": "ביחד", "en": "Be'Yahad", "color": "#2b3a8f"},
  1115: {"he": "הרשימה המשותפת", "en": "Joint List", "color": "#2f8f3a"},
  1112: {"he": "הדמוקרטים", "en": "The Democrats", "color": "#d6262f"},
  1123: {"he": "רע\"מ", "en": "Ra'am", "color": "#1d6b3c"},
  1119: {"he": "ישראל ביתנו", "en": "Yisrael Beytenu", "color": "#1b8fd1"},
  1121: {"he": "עוצמה יהודית", "en": "Otzma Yehudit", "color": "#e0671b"},
  1117: {"he": "יהדות התורה", "en": "United Torah Judaism", "color": "#3a3f4b"},
  1116: {"he": "ש\"ס", "en": "Shas", "color": "#14284b"},
  1114: {"he": "הציונות הדתית", "en": "Religious Zionism", "color": "#a35a12"},
  1124: {"he": "זהות", "en": "Zehut", "color": "#7a3fb8"},
}

MINISTER_MKS = {1092, 214, 1162, 1027, 978, 981, 1139, 899, 1168, 1180, 1150, 915}

DRUZE = {1136, 837}
ARAB_MUSLIM = {1141, 1093, 1103, 1032, 1026, 1167, 1007, 1143, 919, 1152, 1156, 1157, 208, 1170, 964, 1186}
ARAB_CHRISTIAN = {1149, 1163}
HAREDI_PARTIES = {1116, 1117}
RELIGIOUS = {1096, 1056, 1151, 1102, 1108, 1114, 1140, 1166, 884, 936, 1067, 885,
             864, 1162, 1030, 899, 1109, 1011, 1095, 1104, 1070,
             1066}  # Gilad Kariv: religious (confirmed by the editor, TODO.md)

# Fields Claude was not sure about: shown as "to check" in the admin panel
CHECK = {
  1095: ["rel"], 1104: ["rel"], 1070: ["rel"], 1146: ["rel"], 1147: ["rel"], 1165: ["rel"],
  1172: ["rel"], 1182: ["rel"], 1138: ["rel"], 1139: ["rel"], 1144: ["rel"], 1188: ["rel"],
  1154: ["rel"], 1158: ["rel"], 1184: ["rel"], 1159: ["rel"], 1161: ["rel"], 1168: ["rel"],
  1174: ["rel"], 1180: ["rel"], 1153: ["rel"], 1169: ["rel"], 1189: ["rel", "dob"], 1190: ["dob"],
  1179: ["rel"], 1145: ["rel"], 1181: ["rel"], 1149: ["rel"], 1163: ["rel"],
  1170: ["rel"], 1137: ["party"],
}

def dob_iso(t):
    if not t: return ""
    return datetime.datetime.strptime(t, "%B %d, %Y").strftime("%Y-%m-%d")

people = []
for mk, he, en, fid, g, by, dob, fmk, fgov, roles in RAW:
    if mk in DRUZE: eth, rel = "druze", "druze"
    elif mk in ARAB_MUSLIM: eth, rel = "arab", "muslim"
    elif mk in ARAB_CHRISTIAN: eth, rel = "arab", "christian"
    else:
        eth = "jewish"
        rel = "haredi" if fid in HAREDI_PARTIES else ("religious" if mk in RELIGIOUS else "secular")
    if roles == "min": pos = "min"
    elif mk in MINISTER_MKS: pos = "both"
    else: pos = "mk"
    since = fmk if fmk != "" else (fgov if fgov != "" else 2026)
    p = {"id": mk, "he": he, "en": en, "party": fid, "g": "m" if g == 1 else "f",
         "dob": dob_iso(dob), "since": since, "pos": pos, "eth": eth, "rel": rel}
    if mk in CHECK: p["check"] = CHECK[mk]
    people.append(p)

assert len(people) == 131, len(people)
assert len({p["id"] for p in people}) == 131
from collections import Counter
print(Counter(p["party"] for p in people if p["pos"] != "min"))
print(Counter(p["pos"] for p in people), Counter(p["rel"] for p in people), Counter(p["eth"] for p in people))

out = {"asOf": "2026-12-18", "source": "Knesset website (MK lobby + open data), 18 Dec 2026",
       "parties": {str(k): v for k, v in PARTIES.items()}, "people": people}
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from kd_data import write_data
write_data(out, os.path.join(here, ".."))
print("ok")
