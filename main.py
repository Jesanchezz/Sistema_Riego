from machine import Pin
import dht
import time

led_encendido = Pin(8, Pin.OUT)
led_riego = Pin(9, Pin.OUT)

interruptor = Pin(28, Pin.IN)

sensor_humedad = dht.DHT22(Pin(12))

rele_bomba = Pin(13, Pin.OUT) 


def controlar_encendido_sistema(interruptor, led_encendido):
    time.sleep(0.1)
    if interruptor.value() == 1:    
        print("Se ha encendido el sistema de riego\n")
        led_encendido.on()
        return True
    else:
        print("El sistema de riego está apagado\n")
        led_encendido.off()
        return False


def controlar_medicion_humedad():
    try:
        sensor_humedad.measure()
        resultado_medicion_humedad= sensor_humedad.humidity()
        print("La humedad del suelo es: ",resultado_medicion_humedad)

        if not resultado_medicion_humedad > 40.0:
            led_riego.on()
            rele_bomba.on()

            print("Se ha encendido la bomba\n")
            print("Regando plantas...\n")

            time.sleep(5)

            led_riego.off()
            rele_bomba.off()

            print("Se ha apagado la bomba. Plantas regadas\n")
       
        else:
            print("El suelo tiene un nivel optimo de húmedad. No hace falta regar las plantas\n")
    
    except OSError as e:
        print("Error al leer el sensor:", e)


while True:
    control_encendido= controlar_encendido_sistema(interruptor, led_encendido)

    if control_encendido:
        time.sleep(2)
        controlar_medicion_humedad()
    
    else:
        print("Apagado...")