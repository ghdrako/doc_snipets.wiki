### maven

#### Goal
Goals in Maven are packaged in plug-ins, which are essentially a collection of one or more goals. in example the compiler is the plug-in
that provides the goal compile.
The clean goal cleaned out of the target folder from Maven-generated temporary files and artifacts. The format of the command clean:clean The
clean before the colon (:) represents the clean plug-in, and the clean following the colon represents the clean goal.

Running a goal in the command line requires the following syntax:
```
mvn plugin_identifier:goal_identifier  
```



Maven provides near 50 “built-in” plugins, split in four different categories:
* core plugins, like clean, compiler, install, deploy, site, surefire (test), …
* packaging plugins, like jar, war, shade, source, jlink, jmod, …
* reporting plugins, like javadoc, jxr, checkstyle, pmd, jdeps, …
* and many tools plugins, like archetype, assembly, enforcer, dependency, release, antrun, scripting, …


#### Commands
```
mvn dependency:tree
```


#### settings.xml
 Maven looks for the settings.xml file in
two locations – in the conf folder of Maven’s installation and .m2 folder in
the user’s home directory. The settings.xml file under conf folder is called
global settings, and the file under .m2 folder is referred to as user settings.
If both files exist, Maven will merge the contents of two files and the user
settings will take precedence.

#### .m2 folder
By default, the .m2 folder is located in your home directory. In
Windows, this directory is usually c:\Users\<<your_user_
name>>. 
```
 mvn help:evaluate -Dexpression=settings.localRepository
```

```
<settings>
    <localRepository>C:/maven_repository</localRepository>
    ...
```