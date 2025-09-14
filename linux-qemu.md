* https://www.baeldung.com/linux/qemu-from-terminal


#### QEMU

Emulator + wirtualizator - Potrafi emulować dowolną architekturę procesora (x86, ARM, RISC-V, MIPS, PowerPC itd.).

Tryby pracy:
* pełna emulacja CPU – działa wolniej, ale pozwala odpalić np. program ARM na PC x86, albo RISC-V kernel na zwykłym laptopie.
* KVM (Linux) – jeśli host i guest mają tę samą architekturę (np. obie x86_64), QEMU może korzystać z akceleracji sprzętowej i działa wtedy szybciej (z prędkością zbliżoną do VirtualBox/VMware).

QEMU is a machine emulator.

Example of emulation
* qemu-system-arm: ARM
* qemu-system-mips: MIPS
* qemu-system-ppc: PowerPC
* qemu-system-x86: x86 and x86_64

For each architecture, QEMU emulates a range of hardware, which you can see by using the option—machine help. Each machine emulates most of the hardware that would normally be found on that board. There are options to link hardware to local resources, such as using a local file for the emulated disk drive. Here is a concrete example:
```
$ qemu-system-arm -machine vexpress-a9 -m 256M -drive  file=rootfs.ext4,sd -net nic -net use ...
```



* https://popovicu.com/posts/writing-an-operating-system-kernel-from-scratch/
#### Przyklad emulacji Risk-V
```
qemu-system-riscv64 \
    -machine virt \
    -nographic \
    -bios default \
    -kernel kernel.elf
```
* machine virt → wirtualna płyta RISC-V dostarczana przez QEMU (z UART, timerem itd.).
* nographic → wyłącza GUI, używa terminala jako konsoli (wygodne przy bare-metal).
* bios default → ładuje OpenSBI (firmware, który obsłuży M-mode i uruchomi kernel w S-mode).
* kernel kernel.elf → Twój własny kernel lub program bare-metal.


linux Risk-V
```
qemu-system-riscv64 \
    -machine virt \
    -nographic \
    -bios default \
    -kernel bbl \
    -append "console=ttyS0"
```
(gdzie bbl to bootloader+kernel RISC-V Linuxa)

```
curl -O https://nl.alpinelinux.org/alpine/v3.8/releases/x86_64/alpine-standard-3.8.0-x86_64.iso qemu-img create -f qcow2 alpine.qcow2 16G
qemu-system-x86_64 \
    -enable-kvm \
    -m 2048 \
    -nic user,model=virtio \
    -drive file=alpine.qcow2,media=disk,if=virtio \
    -cdrom alpine-standard-3.8.0-x86_64.iso \
    -sdl
```
* `enable-kvm`: This enables use of the KVM (kernel virtual machine) subsystem to use hardware accelerated virtualisation on Linux hosts.
* `m 2048`: This specifies 2048M (2G) of RAM to provide to the guest.
* `nic user,model=virtio`: Adds a virtual network interface controller, using a virtual LAN emulated by qemu. This is the most straightforward way to get internet in a guest, but there are other options (for example, you will probably want to use -nic tap if you want the guest to do networking directly on the host NIC). model=virtio specifies a special virtio NIC model, which is used by the virtio kernel module in the guest to provide faster networking.
* `drive file=alpine.qcow2,media=disk,if=virtio`: This attaches our virtual disk to the guest. It’ll show up as /dev/vda. We specify if=virtio for the same reason we did for -nic: it’s the fastest interface, but requires special guest support from the Linux virtio kernel module.
* `cdrom alpine-standard-3.8.0-x86_64.iso` - connects a virtual CD drive to the guest and loads our install media into it.
* `sdl` - finally specifies the graphical configuration. We’re using the SDL backend, which is the simplest usable graphical backend. It attaches a display to the guest and shows it in an [SDL](https://www.libsdl.org/) window on the host.