* https://nixos.org/
* https://nixos.wiki/wiki/
* https://nix.dev/
* https://book.divnix.com/
* https://xeiaso.net/talks/2024/nix-docker-build/
* https://garnix.io/blog/hosting-nixos
* https://gvolpe.com/blog/nixos-server/
* https://search.nixos.org/packages

### Shell
#### immediately use any program packaged with Nix, without installing it permanently
```
nix-shell with the -p (--packages) option to specify that we need
use package
exit
```
```
nix-shell -p hello
hello
exit
```
#### Search for packages
Enter the program name you want to run in [search.nixos.org](https://search.nixos.org/packages) to find packages that provide it.


#### Running programs once
```
nix-shell -p cowsay --run "cowsay Nix"
nix-shell -p hello --run hello
```
