# Relatório Técnico da Dupla

## 1. Escopo e Objetivos
O objetivo deste projeto foi implementar um sistema de monitoramento ambiental utilizando a placa BitDogLab, com a leitura de temperatura, pressão e umidade via sensor BME280, e a exibição em tempo real dessas informações em um display OLED.

- O escopo do trabalho incluiu:

    Aquisição de dados do sensor BME280 via protocolo I²C;

    Processamento das leituras, incluindo a implementação de média móvel para suavizar variações;

    Exibição contínua dos dados em display OLED;

    Registro das leituras em log para análise posterior.

- Critérios de sucesso:

    Medições consistentes com os dados do datasheet do sensor;

    Atualização fluida do display OLED sem travamentos;

    Captação de dados com mínima perda ou ruído;

    Log de dados legível e utilizável em análises futuras.

---

## 2. Metodologia e Implementação
O sistema foi organizado em dois módulos principais:

1) Aquisição e exibição: leitura do sensor BME280 via I²C, cálculo da média móvel, exibição no OLED e impressão no terminal.

2) Registro de dados: gravação das leituras em log.txt (De forma manual) em formato legível para análise externa.

* Hardware Utilizado

    Placa BitDogLab com MicroPython;

    Sensor BME280 (temperatura, pressão e umidade);

    Display OLED 128x64 via I²C;

    Cabos e conexão física para alimentação e comunicação.

* Software e Bibliotecas

    Linguagem: MicroPython;

    Bibliotecas utilizadas:

    machine e time para manipulação de pinos e temporização;

    bme280 para comunicação com o sensor;

    ssd1306 para controle do display OLED.

* Estratégia de Implementação

    Inicialização dos módulos I²C para sensor e display;

    Rotina de leitura de dados com conversão para valores float;

    Implementação de média móvel com janela N=5 para reduzir flutuações;

    Impressão das leituras no terminal e atualização do display a cada segundo;

    Gravação das leituras no arquivo log.txt em cada execução.

**Sugestão de tópicos a abordar:**
- Diagrama de blocos e descrição funcional dos módulos;  
- Linguagem e ambiente de desenvolvimento utilizados;  
- Configurações específicas da BitDogLab e periféricos;  
- Estratégias de depuração e calibração.

---

## 3. Resultados e Análise
* Durante os testes, observou-se:

    Temperatura: valores entre 26.5°C e 27.0°C, estáveis e consistentes com a temperatura ambiente;

    Pressão: variações pequenas próximas de 945 hPa, compatíveis com leituras locais;

    Umidade: leituras próximas de 0% (possível calibração ou sensor seco).

    A média móvel suavizou pequenas oscilações, resultando em um gráfico de tendência mais estável.

---

## 4. Dificuldades e Soluções
Problema de leitura do arquivo: Inicialmente, tentativas de gravar diretamente em caminhos absolutos no MicroPython resultaram em OSError.
Ruído em leituras rápidas: Leitura direta a cada segundo gerava pequenas variações.
Compatibilidade de portas seriais: A comunicação via USB Serial precisava da identificação correta da porta COM; ajustes realizados para permitir a leitura de dados em um PC externo.

## 5. Conclusões e Trabalhos Futuros
A integração entre BitDogLab, BME280 e OLED foi bem-sucedida, com dados confiáveis e atualização contínua;

O uso de média móvel melhorou a interpretação visual e analítica dos dados;

O log de dados em log.txt permite análise posterior e geração de gráficos no PC.

- Trabalhos futuros:

Integrar múltiplos sensores para monitoramento ambiental completo;

Implementar filtros digitais mais avançados (ex: Kalman) para maior precisão;

Criar interface gráfica para monitoramento em tempo real via PC ou web;

Adaptar código para plataformas C/C++ ou Raspberry Pi Pico SDK.

**Exemplos:**
- Otimizar a estabilidade do sinal por meio de filtragem digital;  
- Adaptar o código para o ambiente C/C++ (Pico SDK);  
- Integrar múltiplos sensores e consolidar dados via comunicação serial.

---

## 6. Referências
Liste as fontes técnicas e documentações consultadas, como datasheets, manuais de aplicação, artigos ou links de bibliotecas utilizadas.  
O formato de citação é livre, desde que contenha autor, título e origem.

