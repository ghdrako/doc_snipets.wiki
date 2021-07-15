## Docker
Warstwy - AUFS limit 42 warstwy

````
cat /home/docker/myimage.tar | docker import - <image name>
````

Zaspisywanie zmian w konenerze jako obras
````
docker commit <id-contenera> <image-name>
````
URI 
{adres rejestru}/{przestrzen nazw}/{nazwa repozytorium}:{tag}