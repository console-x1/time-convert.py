def vitesse(distance, temps):
    print("La vitesse est de", distance / temps, "km/h")

def vitesseMinute(distance, temps):
    print("La vitesse est de", distance / (temps / 60), "km/min")

def minute(h, m):
    print("La durée en minutes est de", h * 60 + m, "minute(s)")

def calculer_heure_minute(m):
    h = m // 60
    m = m % 60
    print("La durée est de "h, "heure(s) et de ", m, "minute(s)")
