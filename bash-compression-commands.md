```
    apack log.log.apack.gz log.log
    gzip -k log.log
    zstd log.log
    brotli -3 log.log
```
#### bzip
Set of utilities for bz files includes ``bzcat, bzcmp, bzdiff, bzegrep, bzfgrep, bzgrep, bzless, and bzmore``.
#### zip
```
zip file.zip file1 file2 file3 
zip sample2.zip *.txt 
#Alternatively, you can use the Java jar command:
jar cvf sample3.zip *.txt 

# The unzip command will unzip the contents of a zip file, as shown here:
unzip sample1.zip 
# Alternatively, you can use the Java jar command to unzip a zip file:
jar xvf sample3.zip The
```
The zip command has useful options (such as ``–x`` for excluding files). 
There are various commands for handling zip files, including ``zdiff, zcmp, zmore, zless, zcat, zipgrep, zipsplit, zipinfo, zgrep, zfgrep``, and ``zegrep``.



