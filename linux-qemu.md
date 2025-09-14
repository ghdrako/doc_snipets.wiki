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
