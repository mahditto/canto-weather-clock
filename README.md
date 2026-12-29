# canto-weather-clock
Some stupid weather clock announcer on ESP32 with speaker and 3 buttons

The voicelines are generated via Azure Speech on free tier.
The text for the generated voice lines are formatted in lines.csv and are created via Claude. Choices generated voice clips were verified by a speaker I know personally.
![Wiring diagram](wiring.svg)

```mermaid
flowchart LR
    USB[USB-C charger] --> ESP[ESP32-WROOM-32E]
    ESP -- "5V to VIN" --> AMP[MAX98357A amp]
    ESP -- "GND to GND" --> AMP
    ESP -- "GPIO 26 to BCLK" --> AMP
    ESP -- "GPIO 25 to LRC" --> AMP
    ESP -- "GPIO 22 to DIN" --> AMP
    AMP -- "+ and −" --> SPK[4Ω 3W speaker]
    T[Time button] -- "GPIO 32 and GND" --> ESP
    P[Temperature button] -- "GPIO 33 and GND" --> ESP
    W[Weather button] -- "GPIO 27 and GND" --> ESP
```