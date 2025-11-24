import csv
import random
import matplotlib.pyplot as plt
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CSV_PATH = os.path.join(DATA_DIR, "readings.csv")

# --- 1. & 2. Generera och lagra data (med Pris) ---


def generate_fake_data():
    """
    Genererar fake-data för elförbrukning (kWh) OCH elpris (SEK/kWh)
    mellan 06:00 och 22:00.
   
    Simulerar en typisk dag:
    - Förbrukning: Toppar på kvällen (16-21).
    - Pris: Följer ofta förbrukningen (dyrt på morgon/kväll, billigt mitt på dagen).
   
    Returnerar:
        dict: En dictionary med listor för 'hours', 'consumption' och 'price_per_kwh'.
    """
    data = {"hours": [], "consumption": [], "price_per_kwh": []}
   
    for hour in range(6, 23):  # Från 06:00 (6) till 22:00 (22)
        hour_str = f"{hour:02d}:00"
        data["hours"].append(hour_str)
       
        # --- Simulera Förbrukning (kWh) ---
        if 6 <= hour < 9:
            # Morgon (låg/medel)
            consumption = random.uniform(5.0, 15.0)
        elif 9 <= hour < 16:
            # Dagtid (medel)
            consumption = random.uniform(10.0, 20.0)
        elif 16 <= hour < 21:
            # Kväll (peak-timmar)
            consumption = random.uniform(20.0, 35.0)
        else:
            # Sen kväll (avtagande)
            consumption = random.uniform(12.0, 22.0)
        data["consumption"].append(round(consumption, 2))
       
        # --- Simulera Elpris (SEK/kWh) ---
        if 6 <= hour < 9:
            # Morgon-peak pris
            price = random.uniform(1.2, 1.8)
        elif 9 <= hour < 16:
            # Dagtid (ofta billigare pga sol)
            price = random.uniform(0.5, 1.0)
        elif 16 <= hour < 21:
            # Kväll (dyraste timmarna)
            price = random.uniform(2.0, 3.5)
        else:
            # Sen kväll (priset sjunker)
            price = random.uniform(0.8, 1.5)
        data["price_per_kwh"].append(round(price, 2))
           
    print("\n✅ Fake-data (förbrukning och pris) har genererats och lagrats.")
    return data


# --- 3. Skapa diagram (Data + Pris) ---


def plot_data(data_dict):
    """
    Skapar och visar två staplade diagram:
    1. Elförbrukning (kWh)
    2. Elpris (SEK/kWh)
    """
    if not data_dict:
        print("\n❌ Ingen data finns att visa. Generera (1) eller läs in (5) data först.")
        return


    hours = data_dict["hours"]
    consumption = data_dict["consumption"]
    prices = data_dict.get("price_per_kwh", []) # Hämta priser, om de finns


    # Skapa två sub-diagram (2 rader, 1 kolumn)
    # 'sharex=True' gör att båda diagrammen delar samma x-axel (timmar)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
   
    # --- Diagram 1: Förbrukning ---
    ax1.plot(hours, consumption, marker='o', linestyle='-', color='b')
    ax1.set_title("Elförbrukning per timme")
    ax1.set_ylabel("Förbrukning (kWh)")
    ax1.grid(True, linestyle='--', alpha=0.6)
   
    # --- Diagram 2: Pris ---
    if prices:
        ax2.plot(hours, prices, marker='s', linestyle='--', color='r')
        ax2.set_title("Elpris per timme")
        ax2.set_ylabel("Pris (SEK/kWh)")
        ax2.grid(True, linestyle='--', alpha=0.6)
   
    plt.xlabel("Timme på dygnet")
    plt.xticks(rotation=45)
    plt.tight_layout()
   
    print("\nℹ️ Visar diagram... Stäng diagramfönstret för att fortsätta.")
    plt.show()


# --- 4. Spara till CSV ---

def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True) # Skapar data/ folder ifall den inte finns


def save_to_csv(data_dict, filename=None):
    """
    Sparar datan (inkl. pris) från en dictionary till en CSV-fil.
    """
    if not data_dict:
        print("\n❌ Ingen data finns att spara. Generera (1) data först.")
        return

    target = filename if filename else CSV_PATH

    try:

        if target == CSV_PATH:
            ensure_data_dir()


        with open(target, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            # Skriv rubrikraden (nu med 3 kolumner)
            writer.writerow(['hour', 'consumption', 'price_per_kwh'])
           
            # Zippa ihop alla tre listorna
            rows = zip(data_dict["hours"], data_dict["consumption"], data_dict["price_per_kwh"])
            writer.writerows(rows)
           
        print(f"\n✅ Data har sparats till filen '{target}'.")
       
    except IOError as e:
        print(f"\n❌ Ett fel inträffade vid skrivning till fil: {e}")


# --- 5. Läsa från CSV ---


def read_from_csv(filename=None):
    """
    Läser data (inkl. pris) från en CSV-fil och lagrar den i en dictionary.
    """

    target = filename if filename else CSV_PATH
    data = {"hours": [], "consumption": [], "price_per_kwh": []}

    if target == CSV_PATH:
        ensure_data_dir()
   
    try:
        with open(target, 'r', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            header = next(reader) # Hoppa över rubrikraden
           
            for row in reader:
                if len(row) == 3:  # Se till att raden har 3 kolumner
                    data["hours"].append(row[0])
                    data["consumption"].append(float(row[1]))
                    data["price_per_kwh"].append(float(row[2]))
           
        if not data["hours"]:
            print(f"\n❌ Filen '{target}' var tom eller i fel format.")
            return {}
           
        print(f"\n✅ Data (inkl. pris) har lästs in från '{target}'.")
        return data
       
    except FileNotFoundError:
        print(f"\n❌ Filen '{target}' hittades inte.")
        return {}
    except Exception as e:
        print(f"\n❌ Ett fel inträffade vid läsning av fil: {e}")
        return {}


# --- 6. "ML" Optimering (Price-Based Load Shifting) ---


def optimize_consumption_by_price(data_dict):
    """
    Optimerar elförbrukningen baserat på pris.
    Detta är en heuristisk "ML"-algoritm som simulerar "Load Shifting".
   
    Algoritm:
    1. Definierar en andel av förbrukningen som "flexibel" (kan flyttas).
    2. Identifierar dyra timmar (t.ex. över 75:e pris-percentilen).
    3. "Rakar av" den flexibla delen av förbrukningen från dessa dyra timmar.
    4. Samlar ihop den "rakade" energin i en "energibank".
    5. Identifierar billiga timmar (t.ex. under 25:e pris-percentilen).
    6. Fördelar energin från "energibanken" jämnt över de billiga timmarna.
    """
    if not data_dict:
        print("\n❌ Ingen data finns att optimera.")
        return {}, {}
       
    # --- Inställningar för algoritmen ---
    FLEXIBLE_LOAD_PERCENT = 0.30  # 30% av förbrukningen antas vara flyttbar
   
    original_consumption = data_dict["consumption"]
    prices = data_dict["price_per_kwh"]
   
    # Hitta prisgränser
    price_high_threshold = np.percentile(prices, 75) # Dyrt
    price_low_threshold = np.percentile(prices, 25)  # Billigt


    optimized_consumption = list(original_consumption)
    energy_to_relocate = 0
   
    # --- Pass 1: Raka av från dyra timmar ---
    for i in range(len(prices)):
        if prices[i] > price_high_threshold:
            # Beräkna flyttbar energi för denna timme
            movable_energy = optimized_consumption[i] * FLEXIBLE_LOAD_PERCENT
           
            # Minska förbrukningen och lägg energin i "banken"
            optimized_consumption[i] -= movable_energy
            energy_to_relocate += movable_energy
           
    # --- Pass 2: Fyll på i billiga timmar ---
    # Hitta index för alla billiga timmar
    cheap_hours_indices = [i for i, p in enumerate(prices) if p < price_low_threshold]
   
    if cheap_hours_indices:
        # Fördela den sparade energin lika mellan alla billiga timmar
        energy_per_cheap_hour = energy_to_relocate / len(cheap_hours_indices)
       
        for i in cheap_hours_indices:
            optimized_consumption[i] += energy_per_cheap_hour
    else:
        # Om inga timmar var "billiga" (ovanligt), lägg tillbaka energin där den togs
        # (Detta är en förenkling, i praktiken händer inget)
        print("Varning: Inga 'billiga' timmar hittades för omfördelning.")
        pass


    # --- Skapa ny data-dictionary och statistik för rapport ---
    optimized_data = {
        "hours": data_dict["hours"],
        "consumption": optimized_consumption,
        "price_per_kwh": prices  # Priset ändras ej
    }
   
    # Beräkna kostnader
    original_cost_per_hour = [c * p for c, p in zip(original_consumption, prices)]
    optimized_cost_per_hour = [c * p for c, p in zip(optimized_consumption, prices)]
   
    report_stats = {
        "price_high_threshold": price_high_threshold,
        "price_low_threshold": price_low_threshold,
        "energy_relocated": energy_to_relocate,
        "original_total_consumption": sum(original_consumption),
        "optimized_total_consumption": sum(optimized_consumption),
        "total_original_cost": sum(original_cost_per_hour),
        "total_optimized_cost": sum(optimized_cost_per_hour),
        "original_cost_per_hour": original_cost_per_hour,
        "optimized_cost_per_hour": optimized_cost_per_hour
    }
   
    return optimized_data, report_stats


def plot_optimization_vs_price(original_dict, optimized_dict, stats):
    """
    Visar två diagram:
    1. Förbrukning (före/efter) med priset som bakgrund.
    2. Kostnad per timme (före/efter) som ett stapeldiagram.
    """
    if not original_dict or not optimized_dict:
        print("\n❌ Data saknas för att visa optimeringsdiagram.")
        return


    hours = original_dict["hours"]
    prices = original_dict["price_per_kwh"]
   
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12), sharex=True)


    # --- Diagram 1: Förbrukningsflytt ---
    ax1.set_title("Optimerad Förbrukning (Load Shifting)")
    ax1.plot(hours, original_dict["consumption"],
             label='Ursprunglig Förbrukning', marker='o', linestyle='-', color='blue')
    ax1.plot(hours, optimized_dict["consumption"],
             label='Optimerad Förbrukning', marker='x', linestyle='--', color='green')
    ax1.set_ylabel("Förbrukning (kWh)")
    ax1.legend(loc='upper left')
    ax1.grid(True, linestyle='--', alpha=0.5)


    # Skapa en tvilling-y-axel för priset
    ax1_twin = ax1.twinx()
    ax1_twin.fill_between(hours, prices, color='red', alpha=0.2, label='Elpris (SEK/kWh)')
    ax1_twin.set_ylabel("Pris (SEK/kWh)")
    ax1_twin.legend(loc='upper right')


    # --- Diagram 2: Kostnad per timme ---
    ax2.set_title("Kostnad per Timme (Före vs. Efter)")
    x_indices = np.arange(len(hours))
    bar_width = 0.4
   
    ax2.bar(x_indices - bar_width/2, stats["original_cost_per_hour"], bar_width,
            label='Ursprunglig Kostnad', color='red', alpha=0.7)
    ax2.bar(x_indices + bar_width/2, stats["optimized_cost_per_hour"], bar_width,
            label='Optimerad Kostnad', color='green', alpha=0.7)
   
    ax2.set_ylabel("Kostnad (SEK)")
    ax2.set_xlabel("Timme på dygnet")
    ax2.set_xticks(x_indices) # Se till att vi har en tick för varje timme
    ax2.set_xticklabels(hours, rotation=45)
    ax2.legend()
    ax2.grid(True, linestyle='--', alpha=0.5)
   
    plt.tight_layout()
    print("\nℹ️ Visar optimeringsdiagram... Stäng diagramfönstret för att fortsätta.")
    plt.show()


# --- 7. Rapport och Fördelningsdiagram ---


def write_report(stats):
    """
    Formaterar och skriver ut en rapport om den pris-baserade optimeringen.
    """
    if not stats:
        print("\n❌ Ingen statistik att rapportera. Kör optimering (6) först.")
        return


    # Beräkna besparingar
    cost_saving = stats["total_original_cost"] - stats["total_optimized_cost"]
    cost_saving_percent = (cost_saving / stats["total_original_cost"]) * 100
   
    report = f"""
    =================================================
    ==     RAPPORT: PRIS-OPTIMERING (LOAD SHIFTING)    ==
    =================================================
   
    Syfte:
    Optimeringen utfördes med en "Price-Based Load Shifting"-algoritm.
    Målet var att sänka den totala elkostnaden genom att flytta flexibel
    elförbrukning från timmar med högt elpris till timmar med lågt elpris.
   
    Metod:
    1. En 'högpris'-gräns identifierades vid:    {stats["price_high_threshold"]:.2f} SEK/kWh
    2. En 'lågpris'-gräns identifierades vid:     {stats["price_low_threshold"]:.2f} SEK/kWh
    3. Totalt flyttades (simulerades) {stats["energy_relocated"]:.2f} kWh från dyra
       timmar till billiga timmar.
   
    Resultat:
    -------------------------------------------------
    Mätvärde                  | Ursprunglig | Optimerad
    -------------------------------------------------
    Total Förbrukning (kWh):  | {stats["original_total_consumption"]:<11.2f} | {stats["optimized_total_consumption"]:<9.2f}
    Total Kostnad (SEK):      | {stats["total_original_cost"]:<11.2f} | {stats["total_optimized_cost"]:<9.2f}
    -------------------------------------------------
   
    Sammanfattning:
    Genom att intelligent flytta {stats["energy_relocated"]:.2f} kWh energi i tiden,
    minskade den totala kostnaden från {stats["total_original_cost"]:.2f} SEK
    till {stats["total_optimized_cost"]:.2f} SEK.
   
    Detta är en total besparing på: {cost_saving:.2f} SEK ({cost_saving_percent:.1f} %).
   
    Notera: Den totala energiförbrukningen är (nästan) identisk;
    den har endast använts vid smartare (billigare) tidpunkter.
   
    =================================================
    """
    print(report)


def plot_cost_summary(stats):
    """
    Visar ett enkelt fördelnings-/jämförelsediagram för totalkostnaden.
    """
    if not stats:
        print("\n❌ Kan inte visa kostnadsdiagram, ingen data.")
        return
       
    labels = ['Ursprunglig Totalkostnad', 'Optimerad Totalkostnad']
    values = [stats['total_original_cost'], stats['total_optimized_cost']]
    colors = ['red', 'green']
   
    plt.figure(figsize=(8, 6))
    bars = plt.bar(labels, values, color=colors)
    plt.ylabel("Total Kostnad (SEK)")
    plt.title("Jämförelse av Total Elkostnad")
   
    # Lägg till värdet ovanpå varje stapel
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval + 0.01 * yval,
                 f"{yval:.2f} SEK", ha='center', va='bottom')
                 
    print("\nℹ️ Visar fördelningsdiagram för kostnad... Stäng fönstret för att fortsätta.")
    plt.show()


# --- 8. Huvudmeny och programloop ---


def print_menu():
    """Skriver ut huvudmenyn."""
    print("\n--- HUVUDMENY (Eloptimering) ---")
    print("1. Generera ny fake-data (förbrukning + pris)")
    print("2. Visa data (Dictionary-format)")
    print("3. Skapa diagram (förbrukning och pris)")
    print("4. Spara data till CSV-fil")
    print("5. Läs in data från CSV-fil")
    print("6. Optimera förbrukning efter pris & visa diagram")
    print("7. Skriv rapport & visa kostnadsbesparing")
    print("8. Avsluta programmet")
    print("---------------------------------")


def main():
    """Huvudfunktionen som kör programloopen."""
   
    current_data = {}
    optimized_data = {}
    optimization_stats = {}


    while True:
        print_menu()
        choice = input("Ange ditt val (1-8): ")
       
        if choice == '1':
            current_data = generate_fake_data()
            optimized_data = {}
            optimization_stats = {}
       
        elif choice == '2':
            if not current_data:
                print("\n❌ Ingen data finns. Välj 1 eller 5 först.")
            else:
                print("\n--- Aktuell data i Dictionary-format ---")
                print(current_data)
       
        elif choice == '3':
            plot_data(current_data)
           
        elif choice == '4':
            save_to_csv(current_data)
           
        elif choice == '5':
            current_data = read_from_csv()
            optimized_data = {}
            optimization_stats = {}
           
        elif choice == '6':
            if not current_data:
                print("\n❌ Ingen data finns att optimera. Välj 1 eller 5 först.")
            else:
                optimized_data, optimization_stats = optimize_consumption_by_price(current_data)
                plot_optimization_vs_price(current_data, optimized_data, optimization_stats)
                print("\n✅ Pris-optimering slutförd.")
               
        elif choice == '7':
            if not optimization_stats:
                print("\n❌ Ingen optimering har körts. Välj 6 först.")
            else:
                # Skriv rapport OCH visa fördelningsdiagrammet
                write_report(optimization_stats)
                plot_cost_summary(optimization_stats)
               
        elif choice == '8':
            print("\n👋 Avslutar programmet. Hej då!")
            break
           
        else:
            print("\n❌ Ogiltigt val. Vänligen ange en siffra mellan 1 och 8.")


# Kör huvudfunktionen
if __name__ == "__main__":
    main()