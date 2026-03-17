import os, sys, time

# ألوان القوة الرقمية
G = '\033[1;32m'; R = '\033[1;31m'; W = '\033[1;37m'
C = '\033[1;36m'; Y = '\033[1;33m'; P = '\033[1;35m'

def menu():
    os.system('clear')
    print(f"{G}╔══════════════════════════════════════════════════════╗")
    print(f"║   {W}RENOX ULTIMATE DASHBOARD v15.0 - THE ARSENAL     {G}║")
    print(f"║   {Y}CEO: OMAR SABRY {W}| {C}RAM: 16GB {G}● SYSTEM: ONLINE    {G}║")
    print(f"╚══════════════════════════════════════════════════════╝{W}")
    print(f"{C}[1]  📡 Nmap          {W}(فحص الشبكات والثغرات المفتوحة)")
    print(f"{C}[2]  💉 Sqlmap        {W}(اختراق قواعد البيانات والمواقع)")
    print(f"{C}[3]  💣 TBomb         {W}(تشريد الرسائل والمكالمات القوي)")
    print(f"{C}[4]  💀 DeadFish      {W}(أداة التصيد وسحب الحسابات)")
    print(f"{C}[5]  🪰 DarkFly       {W}(تثبيت +500 أداة بضغطة واحدة)")
    print(f"{C}[6]  🎭 Metasploit    {W}(التحكم الكامل وصناعة الـ APK)")
    print(f"{C}[7]  ⚡ RenoX Runner   {W}(تشغيل أي كود برمجته بمتعة)")
    print(f"{R}[0]  ShutDown System")
    
    choice = input(f"\n{G}RenoX-OS > {W}")
    execute(choice)

def execute(opt):
    # محرك التثبيت والتشغيل الذكي
    tools = {
        '1': ["nmap", "pkg install nmap -y", "nmap"],
        '2': ["sqlmap", "git clone --depth 1 https://github.com/sqlmapproject/sqlmap.git sqlmap", "python3 sqlmap/sqlmap.py"],
        '3': ["TBomb", "git clone https://github.com/TheSpeedX/TBomb.git", "cd TBomb && ./TBomb.sh"],
        '4': ["DeadFish", "git clone https://github.com/D4RK-07/DeadFish.git", "cd DeadFish && python3 deadfish.py"],
        '5': ["DarkFly", "git clone https://github.com/Ranginang67/DarkFly-Tool.git", "cd DarkFly-Tool && python2 install.py && DarkFly"]
    }

    if opt in tools:
        name, install, run = tools[opt]
        if not os.path.exists(name) and "git" in install:
            print(f"{Y}[*] جاري استدعاء {name} من السيرفرات...")
            os.system(install)
        elif "pkg" in install:
            os.system(install)
        
        print(f"{G}[✔] تشغيل {name} الآن...")
        time.sleep(1)
        os.system(run)
    
    elif opt == '7':
        run_my_code()
    elif opt == '0':
        sys.exit()

def run_my_code():
    print(f"{P}--- [ RenoX Code Runner ] ---{W}")
    file_path = input("اكتب اسم الملف اللي عايز تشغله (مثلاً: script.py): ")
    if os.path.exists(file_path):
        if file_path.endswith('.py'):
            os.system(f"python3 {file_path}")
        elif file_path.endswith('.sh'):
            os.system(f"bash {file_path}")
    else:
        print(f"{R}[!] الملف مش موجود يا CEO!")
    input("\nEnter to return...")

if __name__ == "__main__":
    while True:
        menu()

