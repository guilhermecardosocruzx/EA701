from machine import Pin, I2C
from time import sleep
from bme280 import BME280
import ssd1306

FILENAME = "log.txt"

# --- Inicialização I2C ---
i2c = I2C(0, sda=Pin(0), scl=Pin(1))
i2c1 = I2C(1,sda=Pin(2), scl=Pin(3))
# --- Inicializa o sensor BME280 ---
sensor = BME280(i2c=i2c, address=0x76)

# --- Inicializa OLED ---
oled_width = 128
oled_height = 64
oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c1)

# --- Rotina de leitura do sensor ---
def ler_sensor():
    t_str, p_str, h_str = sensor.values  # retorna strings do sensor
    temperatura = float(t_str.replace("C", ""))
    pressao = float(p_str.replace("hPa", ""))
    umidade = float(h_str.replace("%", ""))
    return temperatura, pressao, umidade


# --- Loop principal ---
while(True):
    temperatura, pressao, umidade = ler_sensor()

    # Exibir no terminal
    print(f"Temp: {temperatura:.2f}°C | Press: {pressao:.2f} hPa | Umid: {umidade:.2f}%")
    # Atualizar display
    oled.fill(0)
    oled.text(f"Temp: {temperatura:.1f}C", 0, 0)
    oled.text(f"Press: {pressao:.1f}hPa", 0, 16)
    oled.text(f"Umid: {umidade:.1f}%", 0, 32)
    oled.show()
    sleep(1)
