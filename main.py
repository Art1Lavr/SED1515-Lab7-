from machine import Pin, PWM
from traducteur_servo import traduit
import time



shoulder = PWM(Pin(0))  # servo épaule
shoulder.freq(50)

elbow = PWM(Pin(1))     # servo coude
elbow.freq(50)

wrist = PWM(Pin(2))     # servo poignet (stylo)
wrist.freq(50)



# FONCTIONS DE MOUVEMENT

def move_shoulder(angle):
    shoulder.duty_u16(traduit(angle))
    time.sleep(0.03)

def move_elbow(angle):
    elbow.duty_u16(traduit(angle))
    time.sleep(0.03)

def pen_up():
    wrist.duty_u16(traduit(0))   # stylo en haut
    time.sleep(0.1)

def pen_down():
    wrist.duty_u16(traduit(30))  # stylo en bas (30° = safe)
    time.sleep(0.1)

def disable_servos():
    shoulder.deinit()
    elbow.deinit()
    wrist.deinit()


# PARSEUR G-CODE

def parse_gcode_line(line):
    line = line.strip()

    if line.startswith("G1"):
        parts = line.split()
        S = None
        E = None

        for p in parts:
            if p.startswith("S"):
                S = float(p[1:])
            if p.startswith("E"):
                E = float(p[1:])

        return ("G1", S, E)

    elif line.startswith("M3"):
        return ("M3", None, None)

    elif line.startswith("M5"):
        return ("M5", None, None)

    elif line.startswith("M18"):
        return ("M18", None, None)

    else:
        return ("UNKNOWN", None, None)
    



# INTERPRÉTATION DES COMMANDES

def execute_command(cmd, S, E):
    if cmd == "G1":
        if S is not None:
            move_shoulder(S)
        if E is not None:
            move_elbow(E)

    elif cmd == "M3":
        pen_down()

    elif cmd == "M5":
        pen_up()

    elif cmd == "M18":
        disable_servos()



# LECTURE ET EXÉCUTION DU FICHIER G-CODE

def run_gcode(filename):
    print("Exécution du fichier :", filename)
    with open(filename, "r") as f:
        for line in f:
            cmd, S, E = parse_gcode_line(line)
            execute_command(cmd, S, E)



# MAIN

def main():
    pen_up()
    time.sleep(1)

    # Choisir le fichier
    # run_gcode("line.gcode  / square.gcode  / circle.gcode  /  circle_and_square.gcode")
    run_gcode("circle_and_square.gcode")

    pen_up()
    disable_servos()

main()
