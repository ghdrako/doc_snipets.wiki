Netmiko is another third-party connection module like paramiko. The official
project document (www.github.com/ktbyers/netmiko) says that netmiko is a
multi-vendor library that simplifies paramiko SSH connections to network
devices.
The netmiko module has numerous features that are better to use than the
paramiko module, such as:
* It can support more than 40 vendors like Cisco, Juniper, Huawei, and Nokia. Netmiko is created on top of the paramiko module.
• It is based on paramiko and supports SSH, telnet, and SCP connections. Instead of paramiko, we can log in to many vendor network devices by
telnet in the netmiko module.
• Netmiko has simplified code. The paramiko module had many functions to run in the code, code lines are fewer in netmiko, making it easier to
understand

```
from netmiko import Netmiko
```
write device information inside the device variable as a
dictionary. We write host as IP address, username, password, and device
type as vendor type. Optionally, we can choose timer delay between
commands as a global_delay_factor, in seconds
```
device = {
"host": "10.10.10.1",
"username": "admin",
"password": "cisco",
"device_type": "cisco_ios",
"global_delay_factor": 0.1,
```

```
net_connect = Netmiko(**device)
```

send configuration commands to the Cisco device. We
create a list as a command variable and enter the commands by order.
```
config= ["interface GigabitEthernet0/0", "description
TEST"]
command = "show run interface GigabitEthernet0/0"
```
```
config_output = net_connect.send_config_set(config)
show_output = net_connect.send_command(command)
```
call the disconnect function to close the SSH session and
print the output. Netmiko has clear code to run according to the
paramiko module. It automatically does many things in the background,
and we almost write only the device information and command lists.

In the netmiko module, commands are automatically run with the
send_config_set function one-by-one in order. So if we try to connect
multiple devices, we don’t need to create nested loops. Only one for
loop is enough for the device list. For the command list, netmiko does the
loop action for us.

```
net_connect.disconnect()
print(config_output )
print(show_output )
```
