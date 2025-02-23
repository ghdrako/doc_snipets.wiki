```
sudo apt update
sudo apt upgrade
sudo apt-get install -y vlc
```
```
vlc
vlc /home/pi/pimylifeup.mp4
```

```
cvlc
```
-------------------------------------------------
#### Downloader
* https://www.instructables.com/DIY-Raspberry-Pi-Downloadbox/
#### Oled
* https://www.raspberrypi-spy.co.uk/2018/04/i2c-oled-display-module-with-raspberry-pi/

qBittorrent, Aria2, and AriaNg for the WebUI,Samba

#### SSh
* https://www.raspberrypi-spy.co.uk/2024/02/disable-ssh-password-login-on-raspberry-pi/

### Pico 3V3 logic
* 3V3 -
* VBUS - 5V power
* sensor_pir = machine.Pin(28, machine.Pin.IN, machine.Pin.PULL_DOWN) 
#### pull-down
Raspberry Pi Pico ma wbudowane, programowalne rezystory dla każdego pinu GPIO. Najlepiej sie zdecydowac i w calym projekcie korzystac z jednego rodzaju np Pull-down
```
3.3V ─── Przycisk ─── GPIO (z pull-down)
```
Wewnętrzne rezystory pull-up i pull-down są potrzebne, ponieważ przycisk nie wymusza konkretnego stanu napięcia, gdy jest otwarty (nie wciśnięty).

Jeśli nie użyjesz rezystora, to po puszczeniu przycisku pin GPIO znajdzie się w stanie nieokreślonym (floating) – będzie działał losowo, łapiąc zakłócenia i czasem odczytując 1, a czasem 0, mimo że nic nie naciskasz.
* Pull-down (do GND, stan domyślny = 0):
  * Gdy przycisk jest puszczony, rezystor podciąga pin do 0V (stan niski – 0).
  *  Gdy przycisk jest wciśnięty, łączy pin z 3.3V, zmieniając stan na 1.
* Pull-up (do 3.3V, stan domyślny = 1):
 * Gdy przycisk jest puszczony, rezystor podciąga pin do 3.3V (stan wysoki – 1).
 * Gdy przycisk jest wciśnięty, łączy pin z 0V, zmieniając stan na 0.

Dlaczego to działa?
* Rezystor jest wystarczająco duży (np. 10kΩ), więc nie zakłóca działania przycisku, ale jednocześnie ustala domyślny stan pinu.
* Bez niego po puszczeniu przycisku stan wejścia GPIO byłby przypadkowy.

Raspberry Pi Pico ma wbudowane rezystory pull-up i pull-down, więc wystarczy je włączyć w kodzie, np.:
```
from machine import Pin

przycisk = Pin(15, Pin.IN, Pin.PULL_DOWN)  # Pin 15 z pull-down
```

#### Reset button
* https://www.raspberrypi-spy.co.uk/2022/12/how-to-add-a-raspberry-pi-pico-reset-button/