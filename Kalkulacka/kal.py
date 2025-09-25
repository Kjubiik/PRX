import random

# O = omítka
# Pt = podlahové topení
#Sz = sanace zdiva
#Oks = oprava krovů a střech

x = 0
mereni = 5000
random_plocha = 0
O_material_na_m = 400
Pt_material_na_m = 450
Sz_material_na_m = 550
Oks_material_na_m = 1500
omitka = False
podlahove_topeni = False
sanace_zdiva = False
krovy_strechy = False

while x == 0:
    prace = input("Jakou práci od nás požadujete:\nOmítku, podlahové topení, sanace zdiva, opravy krovů a střech. (Zadejte O/Pt/Sz/Oks)\n")
    if prace.upper() == "O":
        omitka = True
    elif prace.upper() == "PT":
        podlahove_topeni = True
    elif prace.upper() == "SZ":
        sanace_zdiva = True
    elif prace.upper() == "OKS":
        krovy_strechy = True

    pomo = input("Máte zaměřenou plochu? (Zadejte Y/N)\n")
    if pomo.upper() == "Y":
        plocha = input("Zadejte plochu v METRECH ČTVEREČNÍCH:\n")
        plocha_zmerena = True
    elif pomo.upper() == "N":
        plocha_zmerena = False
        random_plocha = random.randint(0,20000)
    pomo_2 = input("Je práce na firmu nebo pro osobní využití? (Zadejte F/O)\n")
    if pomo_2.upper() == "F":
        dan = False
        x = 1
    elif pomo_2.upper() == "O":
        dan = True
        x = 1

if podlahove_topeni == True:
    if plocha_zmerena == True:
        if dan == True:
            cena = int(plocha) * Pt_material_na_m 
            print(f"Cena projektu:\n{plocha} * {Pt_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = int(plocha) * Pt_material_na_m * 0.89
            print(f"Cena projektu:\n{plocha} * {Pt_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")
    elif plocha_zmerena == False:
        if dan == True:
            cena = mereni + random_plocha * Pt_material_na_m 
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Pt_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = mereni + random_plocha * Pt_material_na_m * 0.89
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Pt_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")

if omitka == True:
    if plocha_zmerena == True:
        if dan == True:
            cena = int(plocha) * O_material_na_m 
            print(f"Cena projektu:\n{plocha} * {O_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = int(plocha) * O_material_na_m * 0.89
            print(f"Cena projektu:\n{plocha} * {O_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")
    elif plocha_zmerena == False:
        if dan == True:
            cena = mereni + random_plocha * O_material_na_m  
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Pt_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = mereni + random_plocha * Pt_material_na_m * 0.89
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {O_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")

if sanace_zdiva == True:
    if plocha_zmerena == True:
        if dan == True:
            cena = int(plocha) * Sz_material_na_m 
            print(f"Cena projektu:\n{plocha} * {Sz_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = int(plocha) * Sz_material_na_m * 0.89
            print(f"Cena projektu:\n{plocha} * {Sz_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")
    elif plocha_zmerena == False:
        if dan == True:
            cena = mereni + random_plocha * Sz_material_na_m  
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Pt_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = mereni + random_plocha * Pt_material_na_m * 0.89
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Sz_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")
if krovy_strechy == True:
    if plocha_zmerena == True:
        if dan == True:
            cena = int(plocha) * Oks_material_na_m 
            print(f"Cena projektu:\n{plocha} * {Oks_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = int(plocha) * Oks_material_na_m * 0.89
            print(f"Cena projektu:\n{plocha} * {Oks_material_na_m} * 0.89 = \033[1m{cena}Kč\033[0m.")
    elif plocha_zmerena == False:
        if dan == True:
            cena = mereni + random_plocha * Oks_material_na_m 
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Pt_material_na_m} = \033[1m{cena}Kč\033[0m.")
        elif dan == False:
            cena = mereni + random_plocha * Pt_material_na_m * 0.89
            print(f"Cena projektu:\n{mereni} + {random_plocha} * {Oks_material_na_m} * 0.89 = \033[1m{cena}Kčpt\033[0m.")