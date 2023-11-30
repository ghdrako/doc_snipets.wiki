bzip2 is a powerful compression tool that compresses files using the Burrows-Wheeler block sorting
text compression algorithm, followed by Huffman coding. This algorithm allows bzip2 to achieve a
high level of compression while maintaining a relatively fast decompression time. This makes bzip2
ideal for compressing large files, such as backups, databases, and software distributions. When a file
is compressed using bzip2, it is typically given a .bz2 extension. 

```
 tar -cvf - directory_to_backup | bzip2 -9 -c > backup.tar.bz2
```