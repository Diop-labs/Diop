# TP 1, partie C : moyenne pondérée d'un module (règle du cours : 20 % / 20 % / 60 %).
module = "Programmation Python"
note_cc = 13.5
note_projet = 16
note_examen = 11

moyenne = note_cc * 0.2 + note_projet * 0.2 + note_examen * 0.6

print("Module :", module)
print(f"Moyenne pondérée : {moyenne:.2f} / 20")
if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")
