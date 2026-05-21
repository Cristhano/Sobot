from time import sleep
import serial

flag_fw = 0
ativar_sinalizador = 1
count_bl = 0

black = 49
white = 48

# Configura a porta Serial
usb = serial.Serial('/dev/ttyACM0', 57600, timeout=0, dsrdtr=False)
usb.flush()     # Espera a configuração de ados

usb.write(b"LT E1 RD0 GR50 BL0")    # Liga o led Verde 

sleep(2)
usb.write(b"MT0 MC MD1 RI50 AT100 DT100 V3") # Configura os parametro para o modo continuo
sleep(1)
usb.write(b"MT0 ME1")     # tiva motores para o modo continuo
sleep(1)

while ativar_sinalizador == 1:

    usb.write(b"SL")            # Comando para ler o sensor de linha
    sleep(0.1)                  # espera a configuração retornar
    DadosdaLinha = usb.readline()  # ler a configuração
    
    #b'SL1 1 SL2 1 SL3 1\r\n' 

    sensor_esquerdo = DadosdaLinha[4]
    sensor_central = DadosdaLinha[10]
    sensor_direito = DadosdaLinha[16]

    print(f"Left: {sensor_esquerdo} - Central: {sensor_central} - Right: {sensor_direito}")

    if(((sensor_esquerdo != black) and (sensor_central == black) and (sensor_direito != black)) or
     ((sensor_esquerdo == black) and (sensor_central == black) and (sensor_direito == black))):
        if(flag_fw == 0):
            flag_fw = 1
            usb.write(b"LT E1 RD0 GR50 BL0")
            usb.write(b"MT0 MF")    # Moving to forward

    elif((sensor_esquerdo == black) and (sensor_central == black) and (sensor_direito != black)):
        flag_fw = 0
        count_bl = 0
        usb.write(b"LT E1 RD0 GR0 BL50")
        usb.write(b"MT0 ML")        # Vira à Esquerda
        sleep(0.4)
        # usb.write(b"MT0 MF")
        # sleep(0.1)

    elif((sensor_esquerdo == black) and (sensor_central != black) and (sensor_direito != black)):
        flag_fw = 0
        count_bl = 0
        usb.write(b"LT E1 RD0 GR0 BL50")
        usb.write(b"MT0 ML")        # Vira à Esquerda
        sleep(0.7)
        # usb.write(b"MT0 MF")
        # sleep(0.1)

    elif((sensor_esquerdo != black) and (sensor_central == black) and (sensor_direito == black)):
        flag_fw = 0
        count_bl = 0
        usb.write(b"LT E1 RD0 GR15 BL25")
        usb.write(b"MT0 MR")        # Vira à Direita
        sleep(0.4)
        # usb.write(b"MT0 MF")
        # sleep(0.1)

    elif((sensor_esquerdo != black) and (sensor_central != black) and (sensor_direito == black)):
        flag_fw = 0
        count_bl = 0
        usb.write(b"LT E1 RD0 GR15 BL25")
        usb.write(b"MT0 MR")        # Vira à Direita
        sleep(0.7)
        # usb.write(b"MT0 MF")
        # sleep(0.1)
        
    elif((sensor_esquerdo != black) and (sensor_central != black) and (sensor_direito != black)):
        flag_fw = 0
        count_bl += 1
        usb.write(b"LT E1 RD50 GR0 BL0")
        usb.write(b"MT0 MB")        # Retorna o movimento
        sleep(0.5)

        if(count_bl >= 5):
            ativar_sinalizador = 0


usb.write(b"MT0 MP")                # Pausa o movimento
sleep(0.5)
usb.write(b"MT0 ME0")               # Disabilita o modo continuo
#Troca de Leds
usb.write(b"LT E1 RD0 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD50 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD0 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD50 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD0 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD50 GR0 BL0")
sleep(0.5)
usb.write(b"LT E1 RD0 GR0 BL0")
usb.write(b"LT E0")