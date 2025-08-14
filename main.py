import tkinter as tk
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import re

# "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\selenium\chrome-profile"

# Globális változok
driver = None
window = tk.Tk()
barlang_var = tk.BooleanVar()
story_var = tk.BooleanVar()
temeto_var = tk.BooleanVar()

gold_value = None
ap_value = None
fragments_value = None
actionpoint_value = None
life_value = None
level_value = None
battlevalue_value = None

ero_value = None
vedekezes_value = None
ugyesseg_value = None
kitartas_value = None
szemelyiseg_value = None
exp_value = None


def start_bot():
    global driver
    try:
        url = url_entry.get()  
        if not url:
            log_text.insert(tk.END, "Hiba: Adj meg egy URL-t!\n")
            return

        # Selenium csatlakozik a már futó Chrome-hoz
        chrome_options = Options()
        chrome_options.debugger_address = "localhost:9222"

        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)  

        log_text.insert(tk.END, f"A bot elindult.\n")

        schedule_refresh() #refresh meghivasa
        
    except Exception as e:
        log_text.insert(tk.END, f"Hiba: {e}\n")

def schedule_refresh():
    global driver 
    
    if driver:
        driver.refresh()
        log_text.insert(tk.END, "Oldal frissítve!\n")
        
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, "html.parser")
        
        gold_div = soup.find("div", class_="gold")
        if not gold_div:
            log_text.insert(tk.END, "Hiba: Nem található a 'gold' div az oldalon!\n")
            return
        
        # *** Kiolvasasok: ***
        # Ertekek:
        gold_text = gold_div.get_text(" ", strip=True).split(" ")[0]  
        ap_text = gold_div.get_text(" ", strip=True).split(" ")[1]
        fragments_text = gold_div.get_text(" ", strip=True).split(" ")[2]
        actionpoint_text = gold_div.get_text(" ", strip=True).split(" ")[3]
        life_text = gold_div.get_text(" ", strip=True).split(" ")[4]
        level_text = gold_div.get_text(" ", strip=True).split(" ")[5]
        battlevalue_text = gold_div.get_text(" ", strip=True).split(" ")[6]
        
        ero_sor = soup.find("td", string="Erő:")
        vedekezes_sor = soup.find("td", string="Védekezés:")
        ugyesseg_sor = soup.find("td", string="Ügyesség:")
        kitartas_sor = soup.find("td", string="Kitartás:")
        szemelyiseg_sor = soup.find("td", string="Személyiség:")
        exp_sor = soup.find("td", string="Tapasztalat:")
        
        # GUI refresh:
        if ero_sor:
            ero_ertek = ero_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            ero_value.config(text=ero_ertek)

        if vedekezes_sor:
            vedekezes_ertek = vedekezes_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            vedekezes_value.config(text=vedekezes_ertek)

        if ugyesseg_sor:
            ugyesseg_ertek = ugyesseg_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            ugyesseg_value.config(text=ugyesseg_ertek)

        if kitartas_sor:
            kitartas_ertek = kitartas_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            kitartas_value.config(text=kitartas_ertek)

        if szemelyiseg_sor:
            szemelyiseg_ertek = szemelyiseg_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            szemelyiseg_value.config(text=szemelyiseg_ertek)

        if exp_sor:
            exp_ertek = exp_sor.find_next_sibling("td").find("span", class_="fontsmall").text.strip("()")
            exp_value.config(text=exp_ertek)
        
        gold_value.config(text=gold_text)
        ap_value.config(text=ap_text)
        fragments_value.config(text=fragments_text)
        actionpoint_value.config(text=actionpoint_text)
        life_value.config(text=life_text)
        level_value.config(text=level_text)
        battlevalue_value.config(text=battlevalue_text)
     
        # Ha be van pipálva a Barlang, akkor vizsgáljuk meg a feltételeket:
        if barlang_var.get():
            
            #Először távolítsuk el a nem törhető szóközöket (pl. &nbsp;) 
            actionpoint_text = re.sub(r'\xa0', ' ', actionpoint_text)  
            life_text = re.sub(r'\xa0', ' ', life_text)  

            # Szétválasztjuk az Action Points és Life értékeit
            try:
                actionpoint_left, actionpoint_max = map(int, actionpoint_text.split(" / "))  
                life_left, life_max = map(lambda x: float(x.replace(',', '')), life_text.split(" / "))  
                
                #log_text.insert(tk.END, f"Action Points: {actionpoint_left}\n")
                #log_text.insert(tk.END, f"Life: {life_left}\n")

            except ValueError:
                log_text.insert(tk.END, "Hiba: Nem sikerült kinyerni az Action Point vagy Life értékeket!\n")
                return
            
            if actionpoint_left > 0 and life_left > 10.000:
                log_text.insert(tk.END, "Barlangozas...\n")
                time.sleep(2)
                city_link = driver.find_element(By.LINK_TEXT, "Város")
                city_link.click()
                time.sleep(2)
                barlang_link = driver.find_element(By.XPATH, "//a[@href='/city/grotte']")
                barlang_link.click()
                time.sleep(2)
                nehéz_gomb = driver.find_element(By.XPATH, "//input[@name='difficulty' and @value='Nehéz']")
                nehéz_gomb.click()
                time.sleep(2)
                nyertes = driver.find_element(By.XPATH, "//h3[contains(text(),'Nyertes:')]").text
                log_text.insert(tk.END, f"{nyertes}\n")
                time.sleep(2)
                attekintes_link = driver.find_element(By.XPATH, "//a[@href='https://s48-hu.bitefight.gameforge.com:443/profile/index']")
                attekintes_link.click()
            else:
                log_text.insert(tk.END, "Nincs eleg HP-d vagy action pontod.\n")
        else:
            log_text.insert(tk.END, "Barlang nincs bepipálva\n")
    
    
    
    
    # Újra beállítjuk a következő frissítést 30 másodperc múlva
    window.after(30000, schedule_refresh)


def stop_bot():
    window.destroy() 


# GUI létrehozása
def create_gui():
    global url_entry, log_text, gold_value, ap_value, fragments_value, actionpoint_value, life_value, level_value, battlevalue_value, ero_value, vedekezes_value, ugyesseg_value, kitartas_value, szemelyiseg_value, exp_value
    
    window.geometry("800x600")
    window.title("BiteFight BOT")
    
    url_label = tk.Label(window, text="url")
    url_label.pack()
    url_entry = tk.Entry(window, width=50)
    url_entry.pack()
    
    #----------------------------------- elso frame -----------------------------------
    main_frame = tk.Frame(window)
    main_frame.pack(pady=5)

    # bal oszlop
    left_frame = tk.Frame(main_frame)
    left_frame.pack(side="left", padx=20)

    gold_label = tk.Label(left_frame, text="Gold:")
    gold_label.grid(row=1, column=0, sticky="w")
    gold_value = tk.Label(left_frame, text="0")
    gold_value.grid(row=1, column=1, sticky="w")

    ap_label = tk.Label(left_frame, text="Hellstones:")
    ap_label.grid(row=2, column=0, sticky="w")
    ap_value = tk.Label(left_frame, text="0")
    ap_value.grid(row=2, column=1, sticky="w")
    
    fragments_label = tk.Label(left_frame, text="Fragments:")
    fragments_label.grid(row=3, column=0, sticky="w")
    fragments_value = tk.Label(left_frame, text="0")
    fragments_value.grid(row=3, column=1, sticky="w")
    
    actionpoint_label = tk.Label(left_frame, text="Action points:")
    actionpoint_label.grid(row=4, column=0, sticky="w")
    actionpoint_value = tk.Label(left_frame, text="0")
    actionpoint_value.grid(row=4, column=1, sticky="w")
    
    life_label = tk.Label(left_frame, text="Life:")
    life_label.grid(row=5, column=0, sticky="w")
    life_value = tk.Label(left_frame, text="0")
    life_value.grid(row=5, column=1, sticky="w")

    level_label = tk.Label(left_frame, text="Level:")
    level_label.grid(row=6, column=0, sticky="w")
    level_value = tk.Label(left_frame, text="0")
    level_value.grid(row=6, column=1, sticky="w")
    
    battlevalue_label = tk.Label(left_frame, text="Battle value:")
    battlevalue_label.grid(row=7, column=0, sticky="w")
    battlevalue_value = tk.Label(left_frame, text="0")
    battlevalue_value.grid(row=7, column=1, sticky="w")

    # kozepso oszlop
    middle_frame = tk.Frame(main_frame)
    middle_frame.pack(side="left", padx=20)
    
    ero_label = tk.Label(middle_frame, text="Erő:")
    ero_label.grid(row=1, column=0, sticky="w")
    ero_value = tk.Label(middle_frame, text="0")
    ero_value.grid(row=1, column=1, sticky="w")
    
    vedekezes_label = tk.Label(middle_frame, text="Védekezés:")
    vedekezes_label.grid(row=2, column=0, sticky="w")
    vedekezes_value = tk.Label(middle_frame, text="0")
    vedekezes_value.grid(row=2, column=1, sticky="w")
    
    ugyesseg_label = tk.Label(middle_frame, text="Ügyesség:")
    ugyesseg_label.grid(row=3, column=0, sticky="w")
    ugyesseg_value = tk.Label(middle_frame, text="0")
    ugyesseg_value.grid(row=3, column=1, sticky="w")
    
    kitartas_label = tk.Label(middle_frame, text="Kitartás:")
    kitartas_label.grid(row=4, column=0, sticky="w")
    kitartas_value = tk.Label(middle_frame, text="0")
    kitartas_value.grid(row=4, column=1, sticky="w")
    
    szemelyiseg_label = tk.Label(middle_frame, text="Személyiség:")
    szemelyiseg_label.grid(row=5, column=0, sticky="w")
    szemelyiseg_value = tk.Label(middle_frame, text="0")
    szemelyiseg_value.grid(row=5, column=1, sticky="w")
    
    exp_label = tk.Label(middle_frame, text="Tapasztalat:")
    exp_label.grid(row=6, column=0, sticky="w")
    exp_value = tk.Label(middle_frame, text="0")
    exp_value.grid(row=6, column=1, sticky="w")
    
    # jobb olszlop
    right_frame = tk.Frame(main_frame)
    right_frame.pack(side="right", padx=20)

    story_checkbox = tk.Checkbutton(right_frame, text="Story", variable=story_var)
    story_checkbox.pack(pady=5, anchor="w")

    barlang_checkbox = tk.Checkbutton(right_frame, text="Barlang", variable=barlang_var)
    barlang_checkbox.pack(pady=5, anchor="w")
    
    temeto_checkbox = tk.Checkbutton(right_frame, text="Temeto", variable=temeto_var)
    temeto_checkbox.pack(pady=5, anchor="w")
    
    # ----------------------------------- masodik frame -----------------------------------
    bottom_main_frame = tk.Frame(window)
    bottom_main_frame.pack(pady=10)

    bottom_left_frame = tk.Frame(bottom_main_frame)
    bottom_left_frame.pack(side="left", padx=20)

    bottom_middle_frame = tk.Frame(bottom_main_frame)
    bottom_middle_frame.pack(side="left", padx=20)

    bottom_right_frame = tk.Frame(bottom_main_frame)
    bottom_right_frame.pack(side="right", padx=20)

    # bal oszlop
    extra_label_1 = tk.Label(bottom_left_frame, text="Extra 1:")
    extra_label_1.grid(row=0, column=0, sticky="w")
    extra_value_1 = tk.Label(bottom_left_frame, text="0")
    extra_value_1.grid(row=0, column=1, sticky="w")

    # also oszlop
    extra_label_2 = tk.Label(bottom_middle_frame, text="Extra 2:")
    extra_label_2.grid(row=0, column=0, sticky="w")
    extra_value_2 = tk.Label(bottom_middle_frame, text="0")
    extra_value_2.grid(row=0, column=1, sticky="w")

    # jobb olszlop
    extra_label_3 = tk.Label(bottom_right_frame, text="Extra 3:")
    extra_label_3.grid(row=0, column=0, sticky="w")
    extra_value_3 = tk.Label(bottom_right_frame, text="0")
    extra_value_3.grid(row=0, column=1, sticky="w")

    # ----------------------------------- Also frame gombok es log -----------------------------------
    log_frame = tk.Frame(window)
    log_frame.pack(side="bottom", fill="both", padx=10, pady=5)

    # Start gomb
    start_button = tk.Button(log_frame, text="Start", font=("Arial", 12, "bold"), command=start_bot)
    start_button.pack(pady=5)
    
    stop_button = tk.Button(log_frame, text="Stop", font=("Arial", 12, "bold"), command=stop_bot)
    stop_button.pack(pady=5)

    # Log szekció
    log_label = tk.Label(log_frame, text="Log:", font=("Arial", 12, "bold"))
    log_label.pack()

    log_text = tk.Text(log_frame, height=10, wrap="word", state="normal")
    log_text.pack(fill="both", expand=True)

    window.mainloop()

create_gui()