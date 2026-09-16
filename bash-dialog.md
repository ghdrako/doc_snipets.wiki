---
tags:
  - bash
  - scripting
  - shell
---

# Bash dialog

```
dialog --msgbox "This is message box" 5 30
dialog --title "Message Box!" --msgbox "This is message box" 5 30
dialog --inputbox "What your name ?" 10 25 --msgbox "This is message box" 5 30
dialog --textbox /etc/password 20 100
dialog --menu "My menu" 20 50 5 1 "My disk"2 "IP" 3 "Exit" 2 > output.txt
dialog --fselect /home/<user> 20 50
```