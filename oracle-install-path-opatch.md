---
tags:
  - database
  - oracle
---

# Oracle install path opatch

```
cp LINUX.X64_193000_db_home.zip /ora/install
unzip LINUX.X64_193000_db_home.zip
./runInstaller -ignorePrereq -waitforcompletion -silent -responseFile ${ORACLE_HOME}/install/response/db_install.rsp

cp p6880880_190000_Linux-x86-64.zip /ora/install
cd /ora/install/
unzip p6880880_190000_Linux-x86-64.zip
unzip p31720396_190000_Linux-x86-64.zip
cd 31720396/31668882/
opatch apply
cd ..
cd 31771877/
opatch apply
rm -rf /ora/install/
```