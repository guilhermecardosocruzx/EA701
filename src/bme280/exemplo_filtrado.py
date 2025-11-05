from machine import Pin, I2C
from time import sleep
from bme280 import BME280
import ssd1306

N = 5  # tamanho da janela da média móvel

# Listas para armazenar as últimas N leituras
temperaturas = []
pressoes = []
umidades = []

# --- Inicialização I2C ---
i2c = I2C(0, sda=Pin(0), scl=Pin(1))
i2c1 = I2C(1, sda=Pin(2), scl=Pin(3))

# --- Inicializa o sensor BME280 ---
sensor = BME280(i2c=i2c, address=0x76)

# --- Inicializa OLED ---
oled_width = 128
oled_height = 64
oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c1)

# --- Função para ler sensor ---
def ler_sensor():
    t_str, p_str, h_str = sensor.values  # retorna strings do sensor
    temperatura = float(t_str.replace("C", ""))
    pressao = float(p_str.replace("hPa", ""))
    umidade = float(h_str.replace("%", ""))
    return temperatura, pressao, umidade

# --- Função média móvel ---
def media_movel(lista, nova_amostra):
    lista.append(nova_amostra)
    if len(lista) > N:
        lista.pop(0)  # remove o dado mais antigo para manter o tamanho N
    return sum(lista) / len(lista)

# --- Loop principal ---
while True:
    temperatura, pressao, umidade = ler_sensor()

    # Atualiza as listas e calcula médias móveis
    temp_media = media_movel(temperaturas, temperatura)
    pressao_media = media_movel(pressoes, pressao)
    umidade_media = media_movel(umidades, umidade)

    # Exibir no terminal
    print(f"Temp média móvel: {temp_media:.2f}°C | Pressão média móvel: {pressao_media:.2f} hPa | Umidade média móvel: {umidade_media:.2f}%")

    # Atualizar display com médias móveis
    oled.fill(0)
    oled.text(f"Temp: {temp_media:.1f}C", 0, 0)
    oled.text(f"Press: {pressao_media:.1f}hPa", 0, 16)
    oled.text(f"Umid: {umidade_media:.1f}%", 0, 32)
    oled.show()

    sleep(1)
