### log4perl

* http://log4perl.sourceforge.net/releases/Log-Log4perl/docs/html/Log/Log4perl/FAQ.html

By default ``Log::Log4perl`` will print to the STDERR (Standard error) channel which is by default connected to the screen. 
```
use Log::Log4perl qw(:easy);     #load the module importing the :easy key that will import 6 functions for the 6 logging levels provided by Log::Log4perl and 6 variables with corresponding names
Log::Log4perl->easy_init($WARN); #set the minimal log-level to be WARN
 
FATAL "This is", " fatal";
ERROR "This is error";
WARN  "This is warn";
INFO  "This is info";   # not show
DEBUG "This is debug";
TRACE "This is trace";  # not show
```

```
use Log::Log4perl qw(:easy);


DEBUG("message");
INFO("message");
WARN("message");
ERROR("message");
FATAL("message");
```
Turn off logging
```
Log::Log4perl->easy_init($OFF);
```
Using methods
```
use Log::Log4perl qw(:easy);
Log::Log4perl->easy_init($WARN);
 
my $logger = Log::Log4perl->get_logger();
$logger->fatal( "This is", " fatal");
$logger->error( "This is error");
$logger->warn(  "This is warn");
$logger->info(  "This is info");
$logger->debug( "This is debug");
$logger->trace( "This is trace");
```
```
use Log::Log4perl ();
use Log::Log4perl::Level ();
 
Log::Log4perl->easy_init(Log::Log4perl::Level::to_priority( 'WARN' ));
 
my $logger = Log::Log4perl->get_logger();
$logger->fatal( "This is", " fatal");
$logger->error( "This is error");
$logger->warn(  "This is warn");
$logger->info(  "This is info");
$logger->debug( "This is debug");
$logger->trace( "This is trace");
```
```
open FILE, "<blah" or die "Can't open blah -- bailing out!";  <--->  open FILE, "<blah" or $log->logdie("Can't open blah -- bailing out!");
                                                                     open FILE, "<blah" or LOGDIE "Can't open blah -- bailing out!";
```

#### Log::Any
``Log::Any`` allows CPAN modules to safely and efficiently log messages, while letting the application choose 
(or decline to choose) a logging mechanism such as ``Log::Dispatch`` or ``Log::Log4perl``.
