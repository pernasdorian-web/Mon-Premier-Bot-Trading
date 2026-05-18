# Mon premier simulateur de trading
prix_bitcoin = 65000
mon_budget = 1000

print("--- ANALYSE EN COURS ---")
if prix_bitcoin < 70000:
    print("Le prix est bas ! Ordre d'ACHAT automatique déclenché.")
else:
    print("Le prix est trop élevé. On attend.")