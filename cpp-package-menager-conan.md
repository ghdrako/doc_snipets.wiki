* [Conan documentation](https://docs.conan.io/2/)
* [Conan repository](https://conan.io/center)
* [Conan Instalation](https://docs.conan.io/2/installation.html)

#### Install
```
$ sudo apt-get update
$ sudo apt-get install python3.7
$ sudo apt-get install python3-pip
$ sudo pip3 install conan
$ conan --version
```
#### Configure
Domyślnie Conan tworzy nam podkatalog z Konfiguracją / Danymi Paczek / wszystkimi swoimi danymi w podfolderze .conan w katalogu domowym.
<html><body>
1. Sprawdzenie gdzie jest zapisana konfiguracja Conana:
```
$ conan config 
home/home/asyta/.conan
```
2. Możemy zmienić tę lokalizację przez zdefiniowanie zmiennej środowiskowej:
```
export CONAN_USER_HOME=/micro
```
