# <BME280> — Sensores na BitDogLab

**Dupla:**Guilherme Cardoso Cruz (250959 / g2550959@dac.unicamp.br),Gabriel Barreira Cuba (206407 / g206407@dac.unicamp.br)  
**Turma:** EA701A — 2025S2  
**Repositório:** (URL deste repo)](https://github.com/guilhermecardosocruzx/EA701/)

## 1. Descrição do sensor
- Fabricante / modelo: Bosch Sensortec — BME280
- Princípio de funcionamento: Sensor barométrico digital - Mede pressão atmosférica, temperatura e umidade relativa utilizando elementos sensores internos:
    Um sensor de pressão piezorresistivo MEMS;
    Um sensor de temperatura com resistor de silício;
    Um sensor de umidade capacitivo de filme de polímero.
    Os sinais são convertidos internamente para valores digitais via ADC de 20 bits e disponibilizados via barramento I²C ou SPI.

- Tensão/consumo típicos:  Tensão de alimentação (VDD): 1.71 V a 3.6 V
                           Tensão da interface lógica (VDDIO): 1.2 V a 3.6 V
- Faixa de medição / resolução: Temperatura: -40 °C a +85 °C
                                Pressão: 300 hPa a 1100 hPa
                                Umidade: 0 % a 100 % RH
- Datasheet (URL):  https://cdn-shop.adafruit.com/datasheets/BST-BME280_DS001-10.pdf

## 2. Conexões de hardware
- Tabela indicando as conexões entre BitDogLab e sensor:

Função no SensorBME280	     Pino no Sensor	   Conexão na BitDogLab V7	    GPIO correspondente
VCC (VDD)	                       1	               3V3		                     -
GND	                               2	               GND		                     -
SDA                                3	        SDA do barramento I²C0             GPIO0	
SCL	                               4	        SCL do barramento I²C0	           GPIO1	
CSB / CS	                       5	               3V3	                         —	
SDO / ADR	                       6	           GND (ou 3V3)                      —




- Observações (resistores, alimentação externa, níveis lógicos):
    Tensão: O sensor deve ser alimentado com 3.3 V, igual à Pico.
    Pull-ups: Normalmente o módulo BME280 já traz resistores de 4,7 kΩ em SDA e SCL, é possivel ligar direto.
    Endereço I²C: 0x76 → se o pino SDO/ADR está em GND
                  0x77 → se está em 3V3
    Localização na BitDogLab: I²C0: GPIO0 → SDA
                                    GPIO1 → SCL
                                    3V3
                                    GND



## 3. Dependências
- MicroPython/C versão: 1.22.1
- Bibliotecas utilizadas: machine → para GPIO, I²C e controle de hardware
                          time → para delays
                          bme280.py → driver do sensor 
- Como instalar (passo a passo):
    * Salve o arquivo que você mostrou como bme280.py na raiz do armazenamento da BitDogLab
    * Conectar o Sensor na porta direita da BitDogLab
    * Inserir o uf2 do MicroPython na placa
## 4. Como executar
```bash
# MicroPython (Thonny): copiar src/main.py para a placa e rodar
```

## 5. Exemplos de uso
- `src/main.py` — leitura bruta  
- `src/exemplo_filtrado.py` — leitura com média móvel  
- `test/teste.py` — código de teste com gráfico

## 6. Resultados e validação
![Gráfico de Temperatura](image.png)


## 7. Licença
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


---

> **Checklist de entrega**
> - [ ] README preenchido  
> - [ ] Foto/diagrama em `docs/`  
> - [ ] Código comentado em `src/`  
> - [ ] Testes em `test/` com instruções  
> - [ ] `relatorio.md` com lições aprendidas

## 📁 7. Estrutura do Repositório

O projeto segue o padrão definido pela disciplina EA801 — Sistemas Embarcados, 
visando padronizar as entregas e facilitar o reuso dos códigos e documentação.

Todos os arquivos de código devem estar em src/.
Diagramas, fotos, gráficos e documentos vão em docs/.
Scripts ou logs de teste ficam em test/.
O relatório técnico (relatorio.md) documenta todo o processo de engenharia.

Mantenha os nomes dos arquivos em minúsculas, sem acentos ou espaços, usando _ ou -.

```text
template_sensor/
├── README.md          → Descrição completa do projeto (sensor, ligações, execução e checklist)
├── relatorio.md       → Relatório técnico da dupla (resultados, análise e conclusões)
├── LICENSE            → Licença MIT de uso e distribuição
├── .gitignore         → Regras para ignorar arquivos temporários e binários
│
├── docs/              → Documentação e mídias
│   ├── ligacao.jpg    → Diagrama ou foto da ligação na BitDogLab
│   ├── esquema.pdf    → Esquemático opcional
│   └── outros arquivos de apoio
│
├── src/               → Códigos-fonte principais
│   ├── main.py        → Código principal (MicroPython)
│   ├── main.c         → Versão alternativa (C / Pico SDK)
│   ├── exemplos/      → Códigos ilustrativos adicionais
│   └── bibliotecas/   → Drivers, módulos auxiliares
│
└── test/              → Testes e validações
    ├── test_basico.py → Teste de leitura e resposta do sensor
    ├── test_ruido.py  → Avaliação de ruído ou estabilidade
    └── logs/          → Registros experimentais, dados e gráficos

```
