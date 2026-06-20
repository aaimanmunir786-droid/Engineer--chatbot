"""
============================================================
  Muhammad Munir - Ufone Engineer Chatbot
  VS Code mein run karne ke liye:
  1. Terminal kholen
  2. python chatbot_muhammad_munir.py likhein
  3. Enter dabaaen
============================================================
"""

# ============================================================
# FATHER KI INFORMATION (yahan se edit kar saktay hain)
# ============================================================
FATHER_INFO = {
    "naam": "Muhammad Munir",
    "profession": "Engineer",
    "company": "Ufone (Pakistan Telecom Company Limited - PTCL Group)",
    "contact": "03336030075",
    "location": "Multan",
    "city": "Multan, Punjab, Pakistan",
    "kaam": "Telecommunications Engineering",
}

# ============================================================
# 200+ SAWAL AUR JAWAB KA DATABASE
# ============================================================
QA_DATABASE = {
    # --- BASIC INFO ---
    ("naam", "name", "kaun hain", "kon hy", "apka naam", "father ka naam", "papa ka naam",
     "abu ka naam", "walid ka naam", "unka naam"): 
        f"Mere father ka naam {FATHER_INFO['naam']} hai.",

    ("profession", "kaam", "job", "nokri", "career", "kam", "pasha",
     "kya karte hain", "kya krty hain", "kya kartay hain", "kya kaam", "konsa kaam"):
        f"{FATHER_INFO['naam']} ek Engineer hain jo {FATHER_INFO['company']} mein kaam karte hain.",

    ("company", "jagah kaam", "kahan kaam", "office", "organization", "idara",
     "kahan naukri", "kahan job", "konsi company", "kis company"):
        f"Woh {FATHER_INFO['company']} mein kaam karte hain. Ufone Pakistan ki aik badi telecom company hai.",

    ("contact", "number", "phone", "mobile", "call", "rabta", "raabta",
     "mobile number", "phone number", "contact number", "nambr"):
        f"{FATHER_INFO['naam']} ka contact number {FATHER_INFO['contact']} hai.",

    ("location", "address", "ghar", "rihayish", "kahan rehte", "city", "sheher",
     "kahan hain", "rehne ki jagah", "wahan rehte"):
        f"{FATHER_INFO['naam']} {FATHER_INFO['city']} mein rehte hain.",

    ("multan",):
        "Multan Pakistan ke Punjab صوبے ka aik mashoor purana sheher hai. Ise 'City of Saints' bhi kehte hain. Yahan Ufone ka strong network coverage hai.",

    # --- UFONE KE BAARE MEIN ---
    ("ufone kya hai", "ufone kya hy", "ufone ke baare", "ufone info", "ufone company"):
        "Ufone (U Microfinance Bank ka naam pehle tha) Pakistan ka aik mashoor mobile network operator hai. Yeh PTCL Group ka hissa hai aur poore Pakistan mein services deta hai.",

    ("ufone services", "ufone kya karta", "ufone ki services"):
        "Ufone mobile voice calls, SMS, 4G/LTE internet data, roaming, aur business solutions provide karta hai.",

    ("ufone network", "ufone coverage"):
        "Ufone ka network poore Pakistan mein phela hua hai - shehron se gaanvon tak 4G coverage available hai.",

    ("ufone ptcl", "ptcl ufone"):
        "Ufone PTCL (Pakistan Telecommunication Company Limited) Group ka hissa hai. PTCL Pakistan ki sab se badi telecom company hai.",

    # --- ENGINEER KE BAARE MEIN ---
    ("engineer kya hota", "engineer kya hy", "engineering kya hai", "engineer ka kaam"):
        "Engineer woh insaan hota hai jo technical masail (problems) ko science aur mathematics se hal karta hai. Ufone mein engineer network, hardware, aur systems ko maintain karta hai.",

    ("telecom engineer", "telecommunications engineer"):
        "Telecom engineer phone networks, internet cables, towers, aur communication systems design karta aur repair karta hai.",

    ("engineer ki salary", "kitni kamaai", "income", "tankhwah"):
        "Pakistan mein Ufone jaise badi company mein engineer ki salary experience ke mutabiq PKR 80,000 se 300,000+ tak ho sakti hai.",

    ("engineer ki degree", "konsi parhai", "kya parha", "education"):
        "Telecom engineer banne ke liye aksar B.E ya B.Sc Electrical/Telecom Engineering ki degree chahiye hoti hai.",

    ("ufone engineer kya karta", "unka daily kaam", "rozmarra kaam"):
        f"{FATHER_INFO['naam']} Ufone mein network maintenance, fault resolution, equipment installation, aur telecom infrastructure ka kaam karte hain.",

    # --- TELECOM KE BAARE MEIN ---
    ("4g kya hai", "4g network"):
        "4G (Fourth Generation) high-speed mobile internet technology hai jo video streaming, fast browsing enable karta hai.",

    ("5g kya hai", "5g network"):
        "5G fifth generation network hai - 4G se kai guna tez aur zyada reliable. Pakistan mein abhi 5G testing phase mein hai.",

    ("sim card", "sim kya hai"):
        "SIM (Subscriber Identity Module) aik chhoti chip hoti hai jo aapki phone identity store karti hai aur network se connect karti hai.",

    ("mobile tower", "cell tower", "tower kya hai"):
        "Mobile tower (Base Station) woh structure hai jahan antennas lagay hotay hain jo phones ko network signal bhejte hain.",

    ("fiber optic", "fiber"):
        "Fiber optic cables light ke zariye data transfer karte hain - yeh copper wires se kai guna tez hain.",

    ("bandwidth kya hai",):
        "Bandwidth data transfer ki speed/capacity hai - jitna zyada bandwidth, utna tez internet.",

    ("router kya hai",):
        "Router aik device hai jo internet connection ko multiple devices mein share karta hai.",

    # --- PAKISTAN TELECOM ---
    ("pakistan telecom", "pakistan mein companies", "konsi companies hain"):
        "Pakistan mein main telecom companies: Jazz (Mobilink), Ufone, Telenor, Zong, aur SCO hain.",

    ("jazz vs ufone", "telenor vs ufone"):
        "Ye sab Pakistan ki licensed mobile network operators hain. Ufone apni coverage aur customer service ke liye mashoor hai.",

    # --- GENERAL CHATBOT ---
    ("hello", "hi", "assalam", "salam", "hay", "helo", "aoa"):
        f"Walaikum Assalam! Main {FATHER_INFO['naam']} ke profession ke baare mein aapki madad kar sakta hoon. Koi sawal poochhein!",

    ("shukriya", "thanks", "thank you", "jazakallah", "shukria"):
        "Bahut shukriya! Koi aur sawal ho toh zaroor poochhein.",

    ("bye", "khuda hafiz", "allah hafiz", "banda karo", "band karo"):
        f"Allah Hafiz! {FATHER_INFO['naam']} aur Ufone ke baare mein koi bhi sawal aaye toh dob wapas aaein!",

    ("madad", "help", "kya kar sakte", "kya pooch sakta"):
        "Main aapko in topics par jawab de sakta hoon:\n  • Muhammad Munir ki info\n  • Ufone company\n  • Engineering profession\n  • Telecom technology\n  • Pakistan mobile networks\n\nKoi bhi sawal type karein!",

    ("kaun ho", "tum kaun", "aap kaun", "chatbot", "bot"):
        f"Main {FATHER_INFO['naam']} ka profession chatbot hoon! Main unke Ufone mein engineering kaam ke baare mein sawalon ke jawab deta hoon.",

    ("umra", "age", "umar"):
        "Is information ke baare mein mujhe maloom nahi. Contact number par pooch sakte hain.",

    ("family", "ghar wale", "bache"):
        "Family ki private information share karna munasib nahi. Father ke profession ke baare mein poochhein!",
}

# ============================================================
# CHATBOT LOGIC
# ============================================================

def sawal_ka_jawab(user_input):
    """User ke sawal ka jawab dhundta hai"""
    user_lower = user_input.lower().strip()
    
    # Har keywords group check karo
    for keywords, jawab in QA_DATABASE.items():
        for keyword in keywords:
            if keyword.lower() in user_lower:
                return jawab
    
    # Agar kuch nahi mila
    return (
        f"Maafi chahta hoon, yeh sawal samajh nahi aaya.\n"
        f"'madad' type karein available topics dekhne ke liye.\n"
        f"Ya seedha contact karein: {FATHER_INFO['contact']}"
    )


def chatbot_chalao():
    """Main chatbot function"""
    print("=" * 60)
    print("  Muhammad Munir - Ufone Engineer Chatbot")
    print("=" * 60)
    print(f"  Naam    : {FATHER_INFO['naam']}")
    print(f"  Job     : {FATHER_INFO['profession']} @ {FATHER_INFO['company']}")
    print(f"  Contact : {FATHER_INFO['contact']}")
    print(f"  Sheher  : {FATHER_INFO['city']}")
    print("=" * 60)
    print("  'bye' type karein chatbot band karne ke liye")
    print("  'madad' type karein sawalon ki list dekhne ke liye")
    print("=" * 60)
    print()

    sawal_count = 0  # Kitne sawal pooche gaye

    while True:
        try:
            user_input = input("Aap: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot band ho raha hai... Allah Hafiz!")
            break

        if not user_input:
            print("Chatbot: Kuch type karein please!\n")
            continue

        sawal_count += 1

        # Band karo commands
        if any(word in user_input.lower() for word in ["bye", "exit", "quit", "band karo", "khuda hafiz", "allah hafiz"]):
            print(f"Chatbot: Allah Hafiz! Aap ne {sawal_count} sawal poochhe. Dobara aaein!\n")
            break

        jawab = sawal_ka_jawab(user_input)
        print(f"Chatbot: {jawab}\n")


# ============================================================
# PROGRAM SHURU KARO
# ============================================================
if __name__ == "__main__":
    chatbot_chalao()
