from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ================= FULL DATASET ================= #
data = {

    
  "pronouns": {
    "i": "म्हैं",
    "you": "थै",
    "he": "ओ",
    "she": "ओ",
    "we": "आपा",
    "they": "ओ",
    "me": "म्हैं ने",
    "him": "उने",
    "her": "उने",
    "us": "आपा ने",
    "them": "उना ने",
    "my": "म्हारो",
    "your": "थारो",
    "his": "उनरो",
    "our": "आपरो",
    "their": "उनरो"
  },

  "question_words": {
    "what": "के",
    "where": "कठै",
    "why": "क्यूं",
    "when": "कद",
    "who": "कुण",
    "how": "कै",
    "which": "कौनसो",
    "whose": "कुण रो",
    "whom": "कुण ने",
    "how much": "कितनो",
    "how many": "कितना"
  },

  "helping_verbs": {
    "am": "हूं",
    "is": "है",
    "are": "हो",
    "was": "हतो",
    "were": "हता",
    "be": "होवो",
    "been": "हेलो",
    "being": "होतो",
    "have": "है",
    "has": "है",
    "had": "हतो",
    "do": "करो",
    "does": "करै",
    "did": "कियो",
    "will": "करसी",
    "shall": "करसू",
    "can": "सकूं",
    "could": "सकतो",
    "may": "हो सके",
    "might": "हो सकतो",
    "must": "जरूरी है"
  },

  "negation": {
    "not": "नी",
    "no": "कोनी",
    "never": "कदे नी",
    "nothing": "काई नी",
    "nowhere": "कहीं नी",
    "none": "कोई नी",
    "don't": "नी",
    "doesn't": "नी",
    "didn't": "नी",
    "won't": "नी करसी",
    "can't": "नी सकै"
  },

  "continuous": {
    "going": "जा रिया",
    "doing": "कर रिया",
    "eating": "खा रिया",
    "drinking": "पी रिया",
    "coming": "आ रिया",
    "running": "दौड़ रिया",
    "walking": "चाल रिया",
    "sleeping": "सो रिया",
    "writing": "लिख रिया",
    "reading": "पढ़ रिया",
    "playing": "खेल रिया",
    "working": "काम कर रिया",
    "talking": "बोल रिया",
    "watching": "देख रिया",
    "listening": "सुण रिया"
  },

  "verbs": {
    "go": "जावां",
    "come": "आवां",
    "eat": "खावां",
    "drink": "पीवां",
    "do": "करां",
    "say": "कहां",
    "see": "देखां",
    "sleep": "सोवां",
    "run": "दौड़ां",
    "walk": "चालां",
    "write": "लिखां",
    "read": "पढ़ां",
    "play": "खेलां",
    "work": "काम करां",
    "talk": "बोलां",
    "listen": "सुणां",
    "make": "बनावां",
    "take": "लेवां",
    "give": "देवां",
    "bring": "ल्यावां",
    "buy": "खरीदां",
    "sell": "बेचां",
    "open": "खोलां",
    "close": "बंद करां",
    "learn": "सीखां",
    "teach": "सिखावां",
    "love": "प्यार करां",
    "hate": "नफरत करां",
    "find": "ढूंढां",
    "keep": "रखां",
    "start": "शुरू करां",
    "stop": "रोकां",
    "wait": "रुकां",
    "help": "मदद करां",
    "call": "बुलावां",
    "send": "भेजां",
    "receive": "लेवां",
    "think": "सोचां",
    "know": "जानां",
    "understand": "समझां",
    "standing": "खड़्या",
    "want": "चावूं"
  },

  "common": {
    "school": "स्कूल",
    "college": "कॉलेज",
    "home": "घर",
    "market": "बाजार",
    "road": "रास्तो",
    "food": "खाना",
    "water": "पाणी",
    "milk": "दूध",
    "tea": "चाय",
    "time": "टाइम",
    "day": "दिन",
    "night": "रात",
    "morning": "सवेर",
    "evening": "शाम",
    "friend": "दोस्त",
    "family": "परिवार",
    "mother": "माय",
    "father": "बाप",
    "brother": "वीरा",
    "sister": "बहन",
    "boy": "छोरो",
    "girl": "छोरी",
    "man": "मानस",
    "woman": "लुगाई",
    "work": "काम",
    "money": "पैसा",
    "shop": "दुकान",
    "car": "गाड़ी",
    "bike": "बाइक",
    "phone": "फोन",
    "book": "किताब",
    "pen": "पेन",
    "table": "टेबल",
    "chair": "कुर्सी",
    "room": "कमरो",
    "city": "शहर",
    "village": "गांव",
    "sun": "सूरज",
    "moon": "चांदो",
    "tree": "रूंख",
    "river": "नदी"
  },

    "adjectives": {
  "good": "बधिया",
  "bad": "खराब",
  "big": "मोट्टो",
  "small": "नानो",
  "long": "लंबो",
  "short": "छोटो",
  "fast": "तेज",
  "slow": "धीमो",
  "hot": "गरम",
  "cold": "थंडो",
  "new": "नयो",
  "old": "पुराणो",
  "young": "जवान",
  "beautiful": "सुंदर",
  "ugly": "भद्दो",
  "happy": "खुश",
  "sad": "उदास",
  "strong": "मजबूत",
  "weak": "कमजोर",
  "rich": "अमीर",
  "poor": "गरीब",
  "clean": "साफ",
  "dirty": "गंदो",
  "easy": "आसान",
  "difficult": "मुस्किल",
  "full": "पूरो",
  "empty": "खाली",
  "early": "जल्दी",
  "late": "देर",
  "correct": "सही",
  "wrong": "गलत",
  "inside": "मांय",
  "pretty": "सुंदर",
  "next": "अगला"

    },

    "adverbs": {
  "quickly": "जल्दी",
  "slowly": "धीमे",
  "carefully": "सावधानी सूं",
  "easily": "आसानी सूं",
  "well": "बढ़िया सूं",
  "badly": "खराब रीते",
  "always": "हमेशा",
  "never": "कदे नी",
  "sometimes": "कद-कदी",
  "often": "अक्सर",
  "now": "अब",
  "then": "तब",
  "today": "आज",
  "yesterday": "गयलो काल",
  "tomorrow": "काल",
  "here": "इंया",
  "there": "उंया",
  "everywhere": "हर जगा",
  "inside": "अंदर",
  "outside": "बाहर",
  "very": "घणो",
  "too": "घणो जादा",
  "enough": "पूरो",
  "almost": "लगभग",
  "again": "फेर",
  "already": "पहले सूं",
  "soon": "जल्दी",
  "late": "देर सूं",
  "inside": "मांय",
  "there": "वठै",
  "so": "घणो"

    },

   "prepositions": {
  "in": "मां",
  "on": "पर",
  "at": "पे",
  "under": "नीचे",
  "above": "ऊपर",
  "behind": "पाछे",
  "in front of": "आगै",
  "near": "पास",
  "far": "दूर",
  "with": "साथ",
  "without": "बिना",
  "for": "खातर",
  "to": "ने",
  "from": "थी",
  "between": "बीच",
  "among": "मां",
  "inside": "अंदर",
  "outside": "बाहर",
  "around": "चारो तरफ",
  "through": "मां सूं",
  "about": "बारे में"

    },
    "nouns": {

  "people": {
    "man": "मानस",
    "woman": "लुगाई",
    "boy": "छोरो",
    "girl": "छोरी",
    "child": "बाळक",
    "person": "मानस",
    "friend": "दोस्त",
    "teacher": "मास्टर",
    "student": "विद्यार्थी",
    "doctor": "डॉक्टर",
    "farmer": "किसान",
    "worker": "मजदूर",
    "king": "राजा",
    "queen": "रानी"
  },

  "family": {
    "mother": "माय",
    "father": "बाप",
    "brother": "वीरा",
    "sister": "बहन",
    "son": "छोरो",
    "daughter": "छोरी",
    "uncle": "काका",
    "aunt": "काकी",
    "grandfather": "दादा",
    "grandmother": "दादी",
    "husband": "लुगो",
    "wife": "लुगाई"
  },

  "places": {
    "home": "घर",
    "school": "स्कूल",
    "college": "कॉलेज",
    "market": "बाजार",
    "village": "गांव",
    "city": "शहर",
    "road": "रास्तो",
    "room": "कमरो",
    "shop": "दुकान",
    "office": "ऑफिस",
    "hospital": "अस्पताल",
    "temple": "मंदिर",
    "farm": "खेत"
  },

  "objects": {
    "book": "किताब",
    "pen": "पेन",
    "table": "टेबल",
    "chair": "कुर्सी",
    "phone": "फोन",
    "bag": "बैग",
    "door": "दरवाजो",
    "window": "खिड़की",
    "car": "गाड़ी",
    "bike": "बाइक",
    "key": "चाबी",
    "clock": "घड़ी"
  },

  "food": {
    "food": "खाना",
    "water": "पाणी",
    "milk": "दूध",
    "tea": "चाय",
    "bread": "रोटी",
    "rice": "चावल",
    "vegetable": "सब्जी",
    "fruit": "फल",
    "apple": "सेब",
    "banana": "केलो",
    "sugar": "चीनी",
    "salt": "नमक"
  },

  "nature": {
    "sun": "सूरज",
    "moon": "चांदो",
    "star": "तारो",
    "sky": "आभ",
    "earth": "धरती",
    "river": "नदी",
    "mountain": "पहाड़",
    "tree": "रूंख",
    "flower": "फूल",
    "rain": "बारिश",
    "wind": "हवा",
    "fire": "आग"
  },

  "time": {
    "time": "टाइम",
    "day": "दिन",
    "night": "रात",
    "morning": "सवेर",
    "evening": "शाम",
    "year": "साल",
    "month": "महीनो",
    "week": "हफ्तो",
    "hour": "घंटो",
    "minute": "मिनट"
  },

  "abstract": {
    "love": "प्यार",
    "hate": "नफरत",
    "happiness": "खुशी",
    "sadness": "दुख",
    "truth": "सच",
    "lie": "झूठ",
    "work": "काम",
    "money": "पैसा",
    "power": "ताकत",
    "knowledge": "ज्ञान",
    "idea": "विचार",
    "problem": "समस्या"
   },

    "demonstratives": {
        "this": "यो",
        "that": "वो",
        "these": "यां",
        "those": "वां"
        }, 

},
  "multi_words": {

    "pretty": {
        "adjective": "सुंदर",
        "adverb": "घणो",
        "modifier": "काफी"
    },

    "all dressed up": {
        "adjective": "पूरा सज्यो धज्यो"
    },


    "very": {
        "adverb": "घणो",
        "modifier": "बहुत"
    },

    "too": {
        "adverb": "घणो जादा",
        "modifier": "ज्यादा"
    },

    "so": {
        "adverb": "इतनो",
        "modifier": "इतना"
    },

    "just": {
        "time": "अभी",
        "only": "ही",
        "exact": "बिलकुल"
    },
    "multi_words": {
        "next time": {"adverb": "आगली बार"},
        "see you": {"verb": "मिलां"}
    },

    "right": {
        "direction": "दाहिने",
        "correct": "सही",
        "time": "अभी"
    },

    "fast": {
        "adjective": "तेज",
        "adverb": "जल्दी"
    },

    "hard": {
        "adjective": "कठिन",
        "adverb": "मेहनत सूं"
    },

    "late": {
        "adjective": "देर",
        "adverb": "देर सूं"
    },

    "early": {
        "adjective": "जल्दी",
        "adverb": "जल्दी"
    },

    "still": {
        "continuation": "अभी भी",
        "motionless": "चुप"
    },

    "even": {
        "emphasis": "भी",
        "comparison": "भी"
    },

    "only": {
        "restriction": "ही",
        "quantity": "सिर्फ"
    },

    "back": {
        "direction": "पाछे",
        "return": "वापस"
    },

    "well": {
        "adverb": "बढ़िया सूं",
        "interjection": "अच्छो"
    },

    "like": {
        "verb": "पसंद करां",
        "comparison": "जैसो"
    },

    "light": {
        "weight": "हल्को",
        "brightness": "रोशनी"
    },

    "close": {
        "distance": "पास",
        "verb": "बंद करां"
    },

    "open": {
        "state": "खुल्लो",
        "verb": "खोलां"
    },

    "clear": {
        "adjective": "साफ",
        "understand": "समझ में"
    },

    "free": {
        "no_cost": "मुफ्त",
        "available": "खाली"
    },

    "run": {
        "verb": "दौड़ां",
        "operate": "चलां"
    },

    "get": {
        "receive": "मिलां",
        "become": "हो जावां"
    },

    "make": {
        "create": "बनावां",
        "cause": "करवां"
    },

    "take": {
        "grab": "लेवां",
        "time": "लगां"
    },

    "set": {
        "place": "रखां",
        "prepare": "तैयार करां"
    },

    "turn": {
        "rotate": "घुमावां",
        "become": "हो जावां"
    },

    "work": {
        "job": "काम",
        "function": "चलै"
    },

    "play": {
        "game": "खेलां",
        "music": "बजावां"
    },

    "check": {
        "verify": "जांच करां",
        "tick": "निशान करां"
    },

    "break": {
        "destroy": "तोड़ां",
        "pause": "आराम"
    },

    "hold": {
        "grip": "पकड़ां",
        "wait": "रुकां"
    },

    "miss": {
        "fail": "चूक जावां",
        "feel": "याद करां"
    },

    "pass": {
        "go": "जावां",
        "success": "पास होवो"
    },

    "move": {
        "shift": "हिलां",
        "emotion": "प्रभावित करां"
    },

    "stand": {
        "position": "खड़ो रहो",
        "tolerate": "सहन करां"
    },

    "fall": {
        "drop": "गिरां",
        "season": "पतझड़"
    },

    "watch": {
        "see": "देखां",
        "time": "घड़ी"
    },

    "mind": {
        "brain": "दिमाग",
        "care": "परवाह करां"
    },

    "multi_words": {
        "this is": {"helper": "यो है"},
        "that is": {"helper": "वो है"}
    },

    "point": {
        "indicate": "इशारो करां",
        "idea": "मुद्दो"
    },

    "intensifiers": {
    "very": "घणो",
    "too": "घणो जादा",
    "so": "इतनो"
},

    "change": {
        "alter": "बदलां",
        "money": "छुट्टा"
    }
}
}


def detect_tense(words):

    if "will" in words:
        return "future"

    if any(w.endswith("ed") for w in words):
        return "past"

    if any(w.endswith("ing") for w in words):
        return "continuous"

    return "present"

def detect_gender(words):
    if "she" in words or "her" in words or "girl" in words:
        return "female"
    return "male"



     
# ================= TRANSLATION ENGINE ================= #
def translate_sentence(sentence):

    try:
        words = sentence.lower().split()

        subject = []
        question = []
        obj = []
        verb = []
        helper = []
        neg = []
        adverb = []
        adjective = []
        demonstratives= []
        multi_words = data.get("multi_words", {})
        final_verb = []
        final_helper = []


        tense = detect_tense(words)
        gender = detect_gender(words)

        # ✅ SINGLE LOOP
        i = 0
        while i < len(words):
            word = words[i]

            # 🔥 HANDLE PAST FORM (-ed)
            base_word = word
            if word.endswith("ed"):
                base_word = word[:-2]

            # 🔥 MULTI WORD HANDLING
            # 🔥 MULTI WORD HANDLING (SAFE)
            matched = False

            # 🔥 THREE WORD
            if i < len(words) - 2:
                three_word = word + " " + words[i+1] + " " + words[i+2]

                if three_word in multi_words:
                    meanings = multi_words[three_word]

                    if "verb" in meanings:
                        verb.append(meanings["verb"])
                    elif "adjective" in meanings:
                        adjective.append(meanings["adjective"])
                    elif "adverb" in meanings:
                        adverb.append(meanings["adverb"])
                    else:
                        obj.append(list(meanings.values())[0])

                    i += 3
                    matched = True

            # 🔥 TWO WORD
            if not matched and i < len(words) - 1:
                two_word = word + " " + words[i+1]

                if two_word in multi_words:
                    meanings = multi_words[two_word]

                    if "verb" in meanings:
                        verb.append(meanings["verb"])
                    elif "adjective" in meanings:
                        adjective.append(meanings["adjective"])
                    elif "adverb" in meanings:
                        adverb.append(meanings["adverb"])
                    else:
                        obj.append(list(meanings.values())[0])

                    i += 2
                    matched = True

            if matched:
                continue     
            # 🔥 NORMAL WORD HANDLING
            if word in data.get("pronouns", {}):
                subject.append(data["pronouns"][word])

            elif word in data.get("question_words", {}):
                question.append(data["question_words"][word])

            elif base_word in data.get("continuous", {}):   # ✅ changed
                verb.append(data["continuous"][base_word])

            elif base_word in data.get("verbs", {}):        # ✅ changed
                verb.append(data["verbs"][base_word])

            elif word in data.get("helping_verbs", {}):
                helper.append(data["helping_verbs"][word])

            elif word in data.get("negation", {}):
                neg.append(data["negation"][word])

            elif word in data.get("adverbs", {}):
                adverb.append(data["adverbs"][word])

            elif word in data.get("adjectives", {}):
                adjective.append(data["adjectives"][word])

            elif word in data.get("prepositions", {}):
                obj.append(data["prepositions"][word])

            elif word in data.get("demonstratives", {}):
                obj.append(data["demonstratives"][word])    

            elif word in data.get("common", {}):
                obj.append(data["common"][word])

            else:
                found = False
                for category in data.values():
                    if isinstance(category, dict) and word in category:
                        obj.append(category[word])
                        found = True
                        break

                if not found:
                    obj.append(word)

            i += 1

        # 🔥 APPLY GRAMMAR
        for v in verb:
            if tense == "continuous":
                if gender == "female":
                    final_verb.append(v.replace("रिया", "रई"))
                else:
                    final_verb.append(v)

            elif tense == "past":
                final_verb.append(v + " गयो")

            elif tense == "future":
                final_verb.append(v + " जासी")

            else:
                final_verb.append(v)

        for h in helper:
            if tense == "past":
                final_helper.append("हतो")
            elif tense == "future":
                final_helper.append("हसी")
            else:
                final_helper.append(h)

        # 🔥 STRUCTURE
        is_question = len(question) > 0

        # 🔥 correct ordering
        core_obj = obj

        # 🔥 FIXED ORDER
        # adverb comes BEFORE adjective
        description = adverb + adjective

        verb_phrase = final_verb + neg + final_helper

        if is_question:
            final = subject + question + core_obj + description + verb_phrase
        else:
            final = subject + core_obj + description + verb_phrase

        return " ".join(final) if final else "[empty]"
    except Exception as e:
        print("🔥 ERROR INSIDE translate_sentence:", e)
        return ""
    
def smart_translate(text):
    try:
        # 🔥 Split sentences (handles comma + full stop)
        sentences = text.replace(",", ".").split(".")
        results = []

        for s in sentences:
            s = s.strip()

            if s:
                res = translate_sentence(s)

                # ✅ safe check (avoid empty output)
                if res and res.strip():
                    results.append(res)
                else:
                    results.append("[no translation]")

        # 🔥 join all translated sentences
        return " , ".join(results)

    except Exception as e:
        print("❌ ERROR in smart_translate:", e)
        return "[error]"

@app.route('/')
def home():
    return render_template('index.html')
   
@app.route('/translate', methods=['POST'])
def translate():
    try:
        print("🔥 API HIT")

        data_in = request.get_json()

        # ✅ safety check (avoids crash)
        if not data_in or "text" not in data_in:
            return jsonify({"result": "No input provided"})

        text = data_in.get("text", "").strip()

        if not text:
            return jsonify({"result": "Empty input"})

        # ✅ main translation call
        result = smart_translate(text)

        # ✅ final response
        return jsonify({"result": result})

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"result": "ERROR: " + str(e)})    
# ✅ RUN AT LAST
if __name__ == '__main__':
    app.run(debug=True)

