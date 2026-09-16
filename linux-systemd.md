---
tags:
  - automation
  - linux
  - sysadmin
  - systemd
---

# Linux systemd

#### Verify systemd
```
stat /sbin/init
sudo stat /proc/1/exe
sudo stat /proc/1/comm
ps -p 1
pstree - p

```

```
systemctl -t help # show unit types
systemctl show-unit-files # list all instaled units
systemctl show-unit # list active units
```


#### Remove service
* https://superuser.com/questions/513159/how-to-remove-systemd-services
```
systemctl stop [servicename]
systemctl disable [servicename]
rm /etc/systemd/system/[servicename]
rm /etc/systemd/system/[servicename] # and symlinks that might be related
rm /usr/lib/systemd/system/[servicename] 
rm /usr/lib/systemd/system/[servicename] # and symlinks that might be related
systemctl daemon-reload
systemctl reset-failed
```



* https://docs.fedoraproject.org/en-US/quick-docs/understanding-and-administering-systemd/
* https://www.computernetworkingnotes.com/linux-tutorials/systemd-units-explained-with-types-and-states.html

Systemd is a suite of basic building blocks for a Linux system. It provides a system and service manager that runs as PID 1 and starts the rest of the system.


The advantages of systemd:
* simplicity - simpler script,  we have a much cleaner way of killing processes - all processes that are associated with that service will also get terminated.
* consistency - same commands on all Linux distros. 
* performance - can start services in parallel,
* security


```/etc/systemd/system.conf``` - sets the configuration for the systemd init process. Information ```man systemd-system.conf```, ```apropos systemd``` or ```man -k systemd``` -find all pages that match the systemd string

Each service is stored in a .service file under the ``/lib/systemd/system`` or ``/etc/systemd/system`` directory. The services found in ``/lib`` are
definitions for system startup services and those in ``/etc`` are for the services that start during system runtime.





```/etc/systemd/system/``` - tu wrzucamy *.service np ```cloud-sql-proxy.service``` ```stunnel.service``` itd



```/etc/systemd/system/``` directory chock-full of symlinks to files in ```usr/lib/systemd/system/```. ```/usr/lib/systemd/system/``` contains init scripts; to start a service at boot it must be linked to ```/etc/systemd/system/```. The systemctl command does this for you when you enable a new service

* ```/usr/lib/systemd/system/```  Systemd unit files distributed with installed RPM packages.
* ```/run/systemd/system/```      Systemd unit files created at run time. This directory takes precedence over the directory with installed service unit files.
* ```/etc/systemd/system/```      Systemd unit files created by systemctl enable as well as unit files added for extending a service. This directory takes precedence over the directory with runtime unit files.


The two tools is use to interact with systemd are:
* `systemctl`: Controls services (called ‘units’ in systemd nomenclature)
* `journalctl`: Lets you work with system logs


### systemctl

The systemctl utility is for controlling systemd

#### Command:
* `systemctl start <service>`: starts a service.
* `systemctl stop <service>`: stops a service.
* `systemctl restart <service>`: restarts a service.
* `systemctl status <service>`: displays the current status of a service.

* ``enable`` - start automatically on boot (when the system enters multi-user mode). Creates a symbolic link from our unit file to ``/etc/systemd/system/multi-user.target.wants/my-daemon.service``. ``multi-user.target`` was the target we specified in the unit file. So when the system reaches the multi-user level, systemd will start all services in that directory. Its define in configuration:
```
[Install]
WantedBy=multi-user.target
```
```
sudo systemctl enable my-daemon
```

* ``start`` -  when the daemon start create ``/var/run/my-daemon.pid`` file - this is how systemd keeps track of _forking daemons_.
```
sudo systemctl start my-daemon
```

```
systemctl list-units           # list the active units that systemd currently has in memory
systemctl list-units --all     # list all units either not active
systemctl list-units -t service # list the active units specific type
systemctl list-units -t service --state=dead #  see the services that are dead
sudo systemctl --failed       # List failed services on boot
systemctl --state=help          # see a list of all of the different states that you can view for the different unit types
systemctl is-enabled systemd-timesyncd
systemctl is-active systemd-timesyncd
systemctl is-enabled NetworkManager
systemctl list-unit-files -t swap
systemctl show                     # see the actual running configuration
systemctl show --property=DefaultLimitSIGPENDING
systemctl start name.service
systemctl stop name.service
systemctl restart name.service
systemctl try-restart name.service # Restarts a service only if it is running. 
systemctl reload name.service      # Reloads configuration.  
systemctl status name.service
systemctl is-active name.service
systemctl is-enabled name.service
systemctl list-units --type service --all  # Displays the status of all services. 
systemctl enable name.service
systemctl disable name.service
systemctl list-dependencies --after
systemctl list-dependencies --before
systemctl list-units --type service  # list all currently loaded service units - see which services are available and their status
systemctl list-units --type service --all
systemctl mask name.service           # Prevent a service from starting dynamically or even manually unless unmasked
systemctl edit httpd.service
systemctl daemon-reload           # To make systemd aware of the new service, reload its service files
systemctl kill SERVICE.service    # Kill SERVICE (all processes) with SIGTERM
systemctl kill -s SIGKILL SERVICE.service # Kill SERVICE (all processes) with SIGKILL

```

#### Run levels
W starym systemie SysVinit istniały tzw. "runlevele" (zazwyczaj od 0 do 6), określające stan systemu (np. 3 - tryb tekstowy z siecią, 5 - tryb graficzny). W systemd zastąpiono je jednostkami .target.
Są to grupy celów, które system musi osiągnąć. Na przykład graphical.target wymaga wcześniej osiągnięcia multi-user.target, który z kolei wymaga network.target. Pozwala to na bardzo płynne i równoległe uruchamianie usług podczas startu komputera.


Action | Command
-- | --
Go to single user mode | systemctl rescue
Go to multi-user mode | systemctl isolate multi-user.target
(= old runlevel 3) | systemctl isolate runlevel3.target
Go to graphical level | systemctl isolate graphical.target
Get default runlevel | systemctl get-default
Set default runlevel | systemctl set-default graphical.target
Shutdown | systemctl poweroff
Reboot, suspend, hibernate | systemctl STATE


```
[Unit]
Description=My custom service
After=network.target

[Service]
Type=simple
ExecStart=/usr/bin/sleep infinity

[Install]
WantedBy=multi-user.target
```
#### Example
```
$ cat greeter.service
[Unit]
Description=My custom service
After=network.target

[Service]
Type=oneshot
ExecStart=/home/ak/greeter.sh

$cat greeter.timer
[Unit]
Description=Uruchamianie co godzine uslugi

[Timer]
OnCalendar=hourly
```
Oba pliki do /run/systemd/system

Dystrybucje Debian automatycznie rozpoznaja i wlaczaja nowe uslugi. W Redhat trzeba wyraznie wskazac:
```
sudo systemctl start  greeter.timer
```
To samo tyczy sie wlaczenia uslugi do rozruchu w Redhat:
```
sudo systemctl enable  greeter.timer
```
Status:
```
sudo systemctl status  greeter.timer
journalctl -f greeter.service  # -f wyswietla nowo pojawiajace sie wpisy
```

The systemd init system controls system and service operations with various types of unit files. Each unit file has a filename with a filename extension that describes which type of unit it is.

The ```/lib/systemd/system/``` directory is the default location for unit files that either come with the operating system or come with any packages that you might install.

When you'll either need to modify some of these unit files or even create your own ou'll do that in the ```/etc/systemd/system/``` directory. Any unit files in this directory that have the same name as unit files in ```/lib/systemd/system/``` take precedence.
```
man systemd.unit
```

### Types of unit files
```
$ systemctl -t help # list all available unit types
$ systemctl --all list-units | grep .[unit-type]
$ systemctl --all list-units | grep .service # lists all available units in the type service
$ systemctl
$ systemctl list-units --type=service
$ systemctl list-units --type=socket --state=LOAD
$ systemctl list-units --type=path --all
$ systemctl list-unit-files
```
Unit type | Description
-- | --
Target | A group of units that defines a synchronization  point. The synchronization point is used at boot time to start the  system in a particular state.
Service | A unit of this type starts, stops, restarts or reloads a service daemon such as Apache webserver.
Socket | A unit of this type activates a service when the service receives incoming traffic on a listening socket.
Device | A unit of this type implements device-based activation such as a device driver.
Mount | A unit of this type controls the file-system mount point.
Automount | A unit of this type provides and controls on-demand mounting of file systems.
Swap | A unit of this type encapsulates/activates/deactivates swap partition.
Path | A unit of this type monitors files/directories and  activates/deactivates a service if the specified file or directory is  accessed.
Timer | A unit of this type activates/deactivates specified service based on a timer or when the set time is elapsed.
Snapshot | A unit that creates and saves the current state of all running units. This state can be used to restore the system later.
Slice | A group of units that manages system resources such as CPU, and memory.
Scope | A unit that organizes and manages foreign processes.
busname | A unit that controls DBus system.

```
systemctl --all list-units | grep active | grep .service
```

Status | Description
-- | --
loaded | The unit's configuration file has been successfully read and processed.
Active (exited) | Successfully executed the one-time  configuration and after execution, the unit is neither running an active  process nor waiting for an event.
Active (running) | Successfully executed the one-time configuration and after execution, the unit is running one or more active processes.
Active (waiting) | Successfully executed the one-time configuration and after execution, the unit is waiting for an event.
Inactive (dead) | Either the one-time configuration failed to execute or not executed yet.




* ```service```: These are the configuration files for services.
* ```socket```: Sockets can either enable communication between different system services or they can automatically wake up a sleeping service when it receives a connection request.
* ```slice```: Slice units are used when configuring cgroups.
* ```mount``` and ```automount```: These contain mount point information for filesystems that are controlled by systemd. Normally, they get created automatically, so you shouldn't have to do too much with them.
* ```target```: Target units are used during system startup, for grouping units and for providing well-known synchronization points.
* ```timer```: Timer units are for scheduling jobs that run on a schedule. They replace the old cron system.
* ```path```: Path units are for services that can be started via path-based activation.
* ```swap```: Swap units contain information about your swap partitions.

Most of the systemd executables are found instead in the ```/lib/systemd/``` directory. Rest in ```/bin``` and ```/sbin```

#### Narzedzia powloki ekosystemu systemd:
* ``bootctl``  -pozwala sprawdzicstan programu rozruchowego i zarzadza programami tego typu
* ``timedatectl`` - definiowanie i wyswietlanie info o dacie/czasie
* ``coredumpctl`` - pozwala przetwarzac zapisane zrzuty wygenerowane przez jadro
* ``journalctl``  - przegladanie dziennikow zdarzen ktorymi zarzadza systemd


### Systemd timer
* https://wiki.archlinux.org/title/systemd/Timers 
* https://opensource.com/article/20/7/systemd-timers

Systemd timer units are newer versions of cron daemon jobs. They can do everything that cron can. However, they
offer some additional capabilities:
* You can specify the job to run at some time after a system boots.
* You can specify that the job has to run at some interval after some other job has run.
* The dependency on the timer unit can even be a service unit – the normal system service task.
* The granularity is much better. Cron jobs only go down to every minute. Systemd timers can trigger with accuracy defined to a second.
* Zależności: Timer może poczekać z uruchomieniem zadania, aż sieć będzie w pełni dostępna (czego cron nie potrafi).`Requires=network-online.target`
* Nadrabianie zaległości: Jeśli komputer był wyłączony o 3:00 w nocy, kiedy miało wykonać się zadanie, timer systemd potrafi wykonać je natychmiast po porannym włączeniu maszyny (opcja `Persistent=true`).
* Dokładność do mikrosekund: Cron operuje na minutach, systemd na ułamkach sekund.
* Logowanie z pudełka: W cronie trzeba ręcznie przekierowywać wyjście (np. `>> /var/log/moj_skrypt.log 2>&1`). W systemd robisz po prostu `journalctl -u moj-skrypt.service` i masz wszystkie logi z każdego uruchomienia, wraz ze znacznikami czasu.
* Losowe opóźnienia (`RandomizedDelaySec`): Jeśli masz 100 serwerów i wszystkie mają pobrać aktualizacje o 2:00 w nocy, mogą zabić Twój serwer główny (tzw. problem thundering herd). W timerze dodajesz `RandomizedDelaySec=10m`, a systemd sam wylosuje moment startu dla każdej maszyny między 2:00 a 2:10.



Timers are [systemd](https://wiki.archlinux.org/title/Systemd) unit files whose name ends in `.timer` that control `.service` files or events.

Timers have built-in support for calendar time events, monotonic time events, and can be run asynchronously. 

Dwa rodzaje czasu:
* Realtime (OnCalendar): Działa jak cron – odpala się o konkretnej dacie/godzinie (np. "w każdy piątek o 17:00").
* Monotonic (OnBootSec / OnUnitActiveSec): Odpala się względem zdarzeń w systemie. Możesz powiedzieć: "Uruchom ten skrypt 15 minut po starcie systemu" albo "uruchamiaj go co 2 godziny od momentu poprzedniego wykonania".

*  list timers 
```
$ systemctl list-timers
$ systemctl list-timers --all  #  list all timers (including inactive)
$ systemctl status *timer
```
Example
```
$ loginctl enable-linger # run once - makes sure that the user mode systemd is launched on boot
$ systemctl --user edit --full --force mpop.service # does a daemon-reload in manual editing you have to remember
[Service]
Type=oneshot
ExecStart=mpop --quiet
$ systemctl --user start mpop
$ systemctl --user status mpop
$ journalctl --user -u mpop # full output of past runs
$ systemctl --user edit --full --force mpop.timer
[Timer]
OnCalendar=*-*-* 14,21:30:00

[Install]
WantedBy=timers.target
$ systemctl --user enable mpop.timer  # hooks it into the timers.target
$ systemctl --user start timers.target  # or systemctl --user start mpop.timer
```

Package `systemd-cron` (at least on Debian) serves you systemd timers with a cron user interface: it translates the crontab line transparently for you and the command line tools are the same.


##### Time-span accuracy
Time spans can be used to specify the desired accuracy as well as to define time spans for repeating or one-time events. It recognizes the following units:
* usec, us, µs
* msec, ms
* seconds, second, sec, s
* minutes, minute, min, m
* hours, hour, hr, h
* days, day, d
* weeks, week, w
* months, month, M (defined as 30.44 days)
* years, year, y (defined as 365.25 days)

```
AccuracySec=1us
```
```
grep Accur /usr/lib/systemd/system/*timer
```

See the man pages for systemd.timer and systemd.time for more information about timer accuracy, event-time specifications, and trigger events.

##### Monotonic timers
Systemd timers can be configured to **trigger based on status changes in other systemd units**. For example, a timer might be configured to trigger a specific elapsed time after system boot, after startup, or after a defined service unit activates. These are called monotonic timers. Monotonic refers to a count or sequence that continually increases. These timers are not persistent because they reset after each boot.


Timer | Monotonic | Definition
-- | -- | --
`OnActiveSec=` | X | This defines a timer relative to the moment the timer is activated.
`OnBootSec=` | X | This defines a timer relative to when the machine boots up.
`OnStartupSec=` | X | This defines a timer relative to when the service manager first starts. For system timer units, this is very similar to `OnBootSec=`,  as the system service manager generally starts very early at boot. It's  primarily useful when configured in units running in the per-user  service manager, as the user service manager generally starts on first  login only, not during boot.
`OnUnitActiveSec=` | X | This defines a timer relative to when the timer that is to be activated was last activated.
`OnUnitInactiveSec=` | X | This defines a timer relative to when the timer that is to be activated was last deactivated.
`OnCalendar=` |   | This defines real-time (i.e., wall clock) timers with calendar event expressions. See systemd.time(7) for more information on the syntax of calendar event expressions. Otherwise, the semantics are similar to OnActiveSec= and related settings. This timer is the one most like those used with the cron service.

Example Monotonic timer - will start 15 minutes after boot and again every week while the system is running
```
/etc/systemd/system/foo.timer

[Unit]
Description=Run foo weekly and on boot

[Timer]
OnBootSec=15min
OnUnitActiveSec=1w

[Install]
WantedBy=timers.target
```

##### Calendar event specifications
systemd and its timers use a different style for time and date specifications than the format used in crontab. 

The basic format for systemd timers using `OnCalendar=` is `DOW YYYY-MM-DD HH:MM:SS`. DOW (day of week) is optional, and other fields can use an asterisk (`*`) to match any value for that position. All calendar time forms are converted to a normalized form. If the time is not specified, it is assumed to be 00:00:00. If the date is not specified but the time is, the next match might be today or tomorrow, depending upon the current time. Names or numbers can be used for the month and day of the week. Comma-separated lists of each unit can be specified. Unit ranges can be specified with `..` between the beginning and ending values.

There are a couple interesting options for specifying dates. The Tilde (`~`) can be used to specify the last day of the month or a specified number of days prior to the last day of the month. The `/` can be used to specify a day of the week as a modifier.

Calendar event specification | Description
-- | --
`DOW YYYY-MM-DD HH:MM:SS` | format  
`*-*-* 00:15:30` | Every day of every month of every year at 15 minutes and 30 seconds after midnight
`Weekly` | Every Monday at 00:00:00
`Mon *-*-* 00:00:00` | Same as weekly
`Mon` | Same as weekly
`Wed 2020-*-*` | Every Wednesday in 2020 at 00:00:00
`Mon..Fri 2021-*-*` | Every weekday in 2021 at 00:00:00
`2022-6,7,8-1,15 01:15:00` | The 1st and 15th of June, July, and August of 2022 at 01:15:00am
`Mon *-05~03` | The next occurrence of a Monday in May of any year which is also the 3rd day from the end of the month.
`Mon..Fri *-08~04` | The 4th day preceding the end of August for any years in which it also falls on a weekday.
`*-05~03/2` | The 3rd day from the end of the month of May and then again two days  later. Repeats every year. Note that this expression uses the Tilde  (`~`).

systemd provides an excellent tool for validating and examining calendar time event specifications in a timer. The `systemd-analyze calendar` tool parses a calendar time event specification and provides the normalized form as well as other interesting information such as the date and time of the next "elapse," i.e., match, and the approximate amount of time before the trigger time is reached.
*-05-03/2 | The third day of the month of may and then every 2nd day for the  rest of May. Repeats every year. Note that this expression uses the dash  (-).

In this example, the date and time are analyzed separately as non-related entities:
```
[root@testvm1 system]# systemd-analyze calendar 2030-06-17 15:21:16
  Original form: 2030-06-17                 
Normalized form: 2030-06-17 00:00:00        
    Next elapse: Mon 2030-06-17 00:00:00 EDT
       (in UTC): Mon 2030-06-17 04:00:00 UTC
       From now: 10 years 0 months left     

  Original form: 15:21:16                   
Normalized form: *-*-* 15:21:16             
    Next elapse: Mon 2020-06-15 15:21:16 EDT
       (in UTC): Mon 2020-06-15 19:21:16 UTC
       From now: 3h 55min left             
```
To analyze the date and time as a single unit, enclose them together in quotes. Be sure to remove the quotes when using them in the OnCalendar= event specification in a timer unit or you will get errors:
```
[root@testvm1 system]# systemd-analyze calendar "2030-06-17 15:21:16"
Normalized form: 2030-06-17 15:21:16        
    Next elapse: Mon 2030-06-17 15:21:16 EDT
       (in UTC): Mon 2030-06-17 19:21:16 UTC
       From now: 10 years 0 months left
```
list the next five elapses for the timestamp expression.

```
[root@testvm1 ~]# systemd-analyze calendar --iterations=5 "Mon *-05~3"
  Original form: Mon *-05~3                 
Normalized form: Mon *-05~03 00:00:00       
    Next elapse: Mon 2023-05-29 00:00:00 EDT
       (in UTC): Mon 2023-05-29 04:00:00 UTC
       From now: 2 years 11 months left     
       Iter. #2: Mon 2028-05-29 00:00:00 EDT
       (in UTC): Mon 2028-05-29 04:00:00 UTC
       From now: 7 years 11 months left     
       Iter. #3: Mon 2034-05-29 00:00:00 EDT
       (in UTC): Mon 2034-05-29 04:00:00 UTC
       From now: 13 years 11 months left    
       Iter. #4: Mon 2045-05-29 00:00:00 EDT
       (in UTC): Mon 2045-05-29 04:00:00 UTC
       From now: 24 years 11 months left    
       Iter. #5: Mon 2051-05-29 00:00:00 EDT
       (in UTC): Mon 2051-05-29 04:00:00 UTC
       From now: 30 years 11 months left    
```



####  journal
systemd-journald zbiera logi z jądra systemu, usług, błędów uruchamiania i standardowego wyjścia programów, zapisując je w ustrukturyzowanym, binarnym formacie (zamiast w zwykłych plikach tekstowych).Daje to niesamowite możliwości filtrowania danych za pomocą narzędzia journalctl.
* `journalctl -u nginx.service` – Pokaże logi pochodzące tylko od serwera Nginx.
* `journalctl -p err` – Wyświetli wyłącznie błędy krytyczne z całego systemu.
* `journalctl --since "1 hour ago"` – Pokaże logi z ostatniej godziny.


The journal is systemd's logging facility. All messages that a daemon prints to either stdout or stderr gets added to the journal. There's also the system's boot messages, among other things.

* ``-u`` unit
```
sudo journalctl -u new-style-daemon
```
* ``-f`` follow - Działa jak `tail -f`. Zawiesza terminal i wyświetla nowe logi na żywo, w momencie ich powstawania. Idealne, gdy uruchamiasz usługę i chcesz patrzeć, co się dzieje.
```
sudo journalctl -u new-style-daemon -f
```
* ``--since and --until``
```
sudo journalctl -u new-style-daemon \
> --since "2020-12-06 20:32:00" \
> --until "2020-12-06 20:33:00"
```
* ``lines <n>`` - show last n lines
```
sudo journalctl -u new-style-daemon --lines 5
```
* `-e` (End): Zamiast pokazywać logi od początku istnienia systemu (co wymaga żmudnego przewijania), od razu przeskakuje na sam dół, do najnowszych wpisów.
* `-x` (Catalog): Systemd posiada wbudowany "katalog błędów". Jeśli dodasz tę flagę, journalctl pod niektórymi błędami wyświetli dodatkowy, tekstowy akapit z ludzkim wyjaśnieniem, co ten błąd zazwyczaj oznacza i jak go naprawić.

Najczesciej uzywane: `journalctl -xeu nazwa-usługi.service` (Skok na koniec + Wyjaśnienia + Konkretna jednostka).

##### Journald ma mechanizm rotowania i zarządzania miejscem wbudowany w siebie nie potrzebuje logrotate
* `journalctl --disk-usage` - Sprawdzenie, ile miejsca zajmują logi
* Czyszczenie do rozmiaru `sudo journalctl --vacuum-size=500M` 
* Czyszczenie do maksymalnego wieku wpisu `sudo journalctl --vacuum-time=2weeks`
* domyslny limit - Nigdy nie zajmie więcej niż 10% całkowitej pojemności partycji, na której leżą logi (zazwyczaj /var/log/journal/). Mozna zmienic

journald może działać w dwóch trybach, sterowanych opcją Storage= w pliku konfiguracyjnym:
* Storage=volatile – logi są trzymane w całości w pamięci RAM (w katalogu /run/log/journal/). Działa to błyskawicznie, nie zużywa dysku (świetne dla kart SD w Raspberry Pi!), ale po restarcie systemu wszystkie logi znikają.
* Storage=persistent – logi są zapisywane fizycznie na dysku w /var/log/journal/ i przetrwają restart maszyny. Zazwyczaj jest to tryb domyślny na dużych serwerach.


#### Path
Example service that will have the purpose of monitoring whether a given file is being modified.
1. create file to monitor
```
$ touch /etc/test_config/config
```
2. prepare a script that describes the procedure we require to be executed when the file is changed.
```
$ cat ~/sniff_printer.sh
echo "File /etc/test_config/config changed!"
```
3. define our new service through the required unit – myservice_test.service – implementing the following script:
```
[Unit]
Description=This service is triggered through a file change
[Service]
Type=oneshot
ExecStart=bash /home/oem/sniff_printer.sh
[Install]
WantedBy=multi-user.target
```
4.  file path we’re monitoring through another unit called myservice_test.path, implemented via the following code:
```
[Unit]
Description=Path unit for watching for changes in "config"
[Path]
PathModified=/etc/test_config/config
Unit=myservice_test.service
[Install]
WantedBy=multi-user.target
```
5. As we are adding a new file to the service directory, we must execute a reload:
```
$ systemctl daemon-reload
```
6.  enable and start the service:
```
$ systemctl enable myservice_test
$ systemctl start myservice_test
```
7. Change file and observe effect
```
$ echo test >> /etc/test_config/config
$ systemctl status myservice_test

Apr 06 15:37:12 oem-virtual-machine bash[5340]: File /etc/
```
But the process is no longer active as the service unit is of
type oneshot, therefore only another file update will
retrigger it.

#### Diagnozowanie wolnego uruchamiania systemu
Wyświetla usługi i czas ich uruchomienia.
```
systemd-analyze blame
systemd-analyze blame --user
```
#### Zatrzymanie procesów uslugi
```
systemctl kill nazwa-uslugi
systemctl kill -9 nazwa-uslugi
```

#### Zastosowanie Namespaces w systemd (Sandboxing usług)

Dawniej usługa uruchomiona jako root miała dostęp do wszystkiego. Dziś, dzięki systemd i namespaces, administrator może nałożyć na usługę ścisłe ograniczenia bez konieczności modyfikowania jej kodu.

W plikach konfiguracyjnych usług (tzw. Unit files, np. nginx.service) można użyć dyrektyw, które pod maską tworzą odpowiednie namespaces:
* `PrivateNetwork=yes`     Wykorzystuje NET namespace. Usługa zostaje odcięta od sieci fizycznej i widzi tylko interfejs loopback (lo). Idealne rozwiązanie dla usług, które działają wyłącznie lokalnie i nie powinny mieć wyjścia na świat.
* `PrivateTmp=yes`     Wykorzystuje MNT namespace. Usługa otrzymuje własny, prywatny katalog /tmp oraz /var/tmp. Żaden inny proces nie widzi tych plików, co chroni przed atakami polegającymi na zgadywaniu nazw plików tymczasowych.
* `ProtectSystem=strict` oraz `ProtectHome=yes`     Również wykorzystują MNT namespace. Systemd montuje całą hierarchię systemu plików (jak /usr, /boot, /etc) jako Tylko do Odczytu (Read-Only) specjalnie dla tej jednej usługi, a katalogi domowe użytkowników (/home) całkowicie ukrywa.
* `PrivateUsers=yes`     Wykorzystuje USER namespace. Usługa, nawet jeśli wymaga uruchomienia jako root, jest izolowana w taki sposób, że jakikolwiek atakujący przejmujący nad nią kontrolę nie zdobędzie uprawnień roota w rzeczywistym systemie.

#### Cgroups (Control Groups)
cgroups decydują o tym, ile zasobów sprzętowych może zużyć. Każda usługa uruchamiana przez systemd ląduje we własnej grupie kontrolnej. Pozwala to na nałożenie twardych limitów za pomocą kilku prostych linijek w konfiguracji:
* `MemoryMax=500M` – Usługa zostanie zabita (OOM killer), jeśli przekroczy 500 MB pamięci RAM.
* `CPUQuota=50%` – Usługa nigdy nie użyje więcej niż połowy mocy pojedynczego rdzenia procesora.
* `IOReadBandwidthMax=/dev/sda 10M` – Ogranicza prędkość odczytu z dysku do 10 MB/s, aby usługa działająca w tle nie "zadusiła" systemu.

#### Socket Activation (Aktywacja przez gniazda)
Dawniej wszystkie usługi sieciowe (np. serwer SSH, serwer wydruku CUPS) musiały uruchamiać się wraz z systemem i działać cały czas w tle, pożerając pamięć, nawet jeśli nikt z nich nie korzystał.
Dzięki Socket Activation, systemd sam nasłuchuje na danym porcie (np. na porcie 22 dla SSH). Właściwy demon (usługa) jest wyłączony. Dopiero w momencie, gdy z zewnątrz nadejdzie pierwsze żądanie połączenia, systemd błyskawicznie uruchamia odpowiednią usługę i przekazuje jej to połączenie.


#### Sekcje w plikach konfiguracyjnych - Unit files
1. Sekcja [Unit] – Metadane i Zależności

Ta sekcja znajduje się na samej górze niemal każdego pliku systemd (niezależnie od tego, czy to usługa, timer, czy gniazdo). Opisuje ona, czym jest dana jednostka i jakich innych jednostek potrzebuje do życia.

Najważniejsze dyrektywy:
* Description= Krótki, czytelny dla człowieka opis (np. Description=Serwer WWW Nginx). To ten tekst widzisz, wpisując systemctl status.
* Documentation= Link do manuala (np. man:nginx(8)) lub strony internetowej z dokumentacją.
* Zależności (Czy mogę wystartować?):
  * `Requires=` Twarda zależność. Jeśli usługa "A" wymaga ("Requires") usługi "B", a "B" ulegnie awarii lub zostanie wyłączona, systemd natychmiast zabije również usługę "A".
  * `Wants=` Miękka zależność (zalecana). Systemd spróbuje uruchomić usługę "B" razem z "A", ale jeśli "B" się nie uruchomi, "A" i tak wystartuje.
* Kolejność (Kiedy mam wystartować?):
  * After= i Before= Same Requires/Wants nie gwarantują kolejności! Systemd uruchamia wszystko równolegle. Jeśli chcesz, aby Twoja aplikacja bazodanowa ruszyła dopiero po zamontowaniu dysku sieciowego, musisz użyć After=mnt-dane.mount.

2. Sekcja [Service] – Serce usługi

Ta sekcja występuje tylko w plikach z rozszerzeniem .service. Konfiguruje ona wszystko, co dotyczy samego procesu aplikacji: jak go włączyć, wyłączyć i na jakich prawach ma działać.

Najważniejsze dyrektywy:

* Type= Jak systemd ma traktować Twój proces?
  * simple (domyślny) – proces startuje i działa na pierwszym planie (nie odłącza się).
  * forking – używane dla starszych demonów, które po starcie tworzą proces potomny (fork), a główny proces się zamyka.
  * oneshot – proces wykonuje szybkie zadanie i kończy działanie (często używane z Timerami).
  * notify – nowoczesne usługi wysyłają do systemd sygnał "jestem gotowy" po zakończeniu inicjalizacji.
* Wywoływanie komend:
  * ExecStart= Główna komenda uruchamiająca usługę. Ważne: Musi to być absolutna ścieżka (np. /usr/bin/python3 /opt/app/main.py), systemd nie domyśla się zmiennej $PATH!
  * ExecStop= Komenda używana do kulturalnego wyłączenia usługi (opcjonalna, systemd i tak potrafi wysłać SIGTERM).
  * ExecReload= Komenda przeładowująca konfigurację (np. kill -HUP $MAINPID).
* Zarządzanie awariami:
  * Restart= Kiedy systemd ma podnieść usługę po jej śmierci? (np. always, on-failure, on-abnormal).
  * RestartSec= Ile sekund poczekać przed próbą ponownego podniesienia usługi.
* Środowisko i bezpieczeństwo:
  * User= / Group= Uruchamia proces z uprawnieniami konkretnego użytkownika (nigdy nie uruchamiaj usług sieciowych jako root, jeśli nie musisz!).
  * Environment= Definiuje zmienne środowiskowe, np. Environment="APP_ENV=production".
  * opcje namespaces i cgroups
3. Sekcja [Install] – Rejestracja w systemie
Ta sekcja określa, co ma się stać, gdy wpiszesz komendę systemctl enable (czyli "uruchamiaj automatycznie przy starcie systemu") lub systemctl disable. Jeśli plik nie ma tej sekcji, nie da się go "włączyć" na stałe (można go tylko uruchomić ręcznie przez start).

Najważniejsze dyrektywy:
* `WantedBy`= Definiuje, do jakiego "targetu" (stanu systemu) ma zostać podpięta ta usługa. Najczęściej używa się 
  * `WantedBy=multi-user.target`, co oznacza: "uruchom tę usługę, gdy system jest gotowy do obsługi wielu użytkowników i ma dostępną sieć" (odpowiednik starego `Runlevel 3`).
  * `WantedBy=timers.target`  używa się dla timerów z kolei. Włącza to odliczanie czasu. Stosuje sie w sekcji [Install] plikow .timer
  * `WantedBy=sockets.target` – Używane w plikach .socket do nasłuchiwania portów (aktywacja przez gniazda).

* Targety zdarzeniowe
  * sleep.target lub suspend.target – Możesz podpiąć tu swój skrypt (z użyciem specjalnej składni), aby wykonał się zawsze, gdy komputer jest usypiany (np. skrypt rozłączający bezpiecznie sesje VPN przed zamknięciem klapy laptopa).
  * hibernate.target – Zdarzenie hibernacji

4. Sekcje specyficzne dla danego typu
Oprócz powyższych, istnieją sekcje powiązane z konkretnym rozszerzeniem pliku:
* [Timer] – Tylko w plikach `.timer`. Ustawia harmonogram (np. `OnCalendar=``).
* [Socket] – Tylko w plikach `.socket`. Definiuje gniazda nasłuchujące (np. `ListenStream=80`).
* [Mount] – Tylko w plikach `.mount`. Definiuje punkt montowania dysku (np. What=/dev/sdb1, Where=/mnt/dane`). Zastępuje klasyczny plik /etc/fstab.
