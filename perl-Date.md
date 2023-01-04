#### Benchmark 
```
use Benchmark;
$t0 = Benchmark->new;
# ... your code here ...
$t1 = Benchmark->new;
$td = timediff($t1, $t0);
print "the code took:",timestr($td),"\n";

use Benchmark qw( cmpthese ) ;
$x = 3;
cmpthese( -5, {
    a => sub{$x*$x},
    b => sub{$x**2},
} );



use Benchmark qw( timethese cmpthese ) ;
$x = 3;
$r = timethese( -5, {
    a => sub{$x*$x},
    b => sub{$x**2},
} );
cmpthese $r;


$result = timethis(100000, sub { ... });
print "total CPU = ", $result->cpu_a, "\n";

```
#### HiRes
```
#High resolution alarm, sleep, gettimeofday, interval timers

use Time::HiRes qw( usleep ualarm gettimeofday tv_interval nanosleep clock_gettime clock_getres clock_nanosleep clock stat lstat utime);

# signal alarm in 2.5s & every .1s thereafter
ualarm(2_500_000, 100_000);
# cancel that ualarm
ualarm(0);


# measure elapsed time 
# (could also do by subtracting 2 gettimeofday return values)
$t0 = [gettimeofday];
# do bunch of stuff here
$t1 = [gettimeofday];
# do more stuff here
$t0_t1 = tv_interval $t0, $t1;

$elapsed = tv_interval ($t0, [gettimeofday]);
$elapsed = tv_interval ($t0);	# equivalent code



use Time::HiRes qw(gettimeofday tv_interval);
$t0 = [gettimeofday];
$elapsed = tv_interval($t0)

or    
use Time::HiRes qw(time);
$t0 = time;
$elapsed = time - $t0;
```

#### DataTime
```
use strict;
use warnings;

use POSIX qw/strftime/;
use v5.10;
use DateTime;
use DateTime::Duration;

sub gen_last_day_prev_mth {
        my @t = localtime;
        $t[3] = 0; #day
		#$t[4] -= 1;
    return strftime('%Y%m%d',@t);
}

#print localtime,"\n";
my $yyyymmdd = gen_last_day_prev_mth();
print "last day prev month:",$yyyymmdd,"\n";


my $datestring = strftime "%Y %m %d %H:%M:%S %Y", localtime;
print "current date:",$datestring,"\n";

say "----------------------------------------";

my $dt = DateTime->now;

# DateTime->now( ... )
# DateTime->today( ... )  equivalent to DateTime->now(@_)->truncate( to => 'day' );
# DateTime->last_day_of_month( ... )
# DateTime->from_day_of_year( ... )
# $dt->year()
# $dt->month()
# $dt->month_name()
# $dt->day()
# $dt->day_of_week() 1 being Monday and 7 being Sunday
# $dt->local_day_of_week()  The day corresponding to 1 will vary based on the locale
# $dt->day_name()
# $dt->day_of_year()
# $dt->quarter()
# $dt->quarter_name()
# $dt->day_of_quarter()
# $dt->weekday_of_month()

# $dt->is_leap_year()
# $dt->is_last_day_of_month()
# $dt->is_last_day_of_quarter()
# $dt->is_last_day_of_year()
# $dt->month_length()

# $dt->set( .. )
# $dt->set_year()
# $dt->set_month()
# $dt->set_day()
# $dt->set_hour()
# $dt->set_minute()
# $dt->set_second()

# $dt->truncate( to => ... ) reset some of the local time components in the object to their "zero" values
# $dt->truncate( to => month ) local day becomes 1, and the hour, minute, and second all become 0.
# $dt->truncate( to => week ) datetime is set to the Monday of the week in which it occurs, and the time components are all set to 0

# date math
# $dt->add( days => 1 )->subtract( seconds => 1 );

# my $dt = DateTime->new( year => 2003, month => 2, day => 28 );
# $dt->add( months => 1, days => 1 );
# $dt->add( months => 1 )->add( days => 1 );

say "current:",$dt;
 
my $day_before = $dt - DateTime::Duration->new( days => 1 );
say "day_before:",$day_before;
 
my $day_after = $dt + DateTime::Duration->new( days => 1 );
say "day_after:",$day_after;
 
my $year_before = $dt - DateTime::Duration->new( years => 1 );
say "year_before:",$year_before;

my $month_before = $dt - DateTime::Duration->new( months => 1 );
say "month_before:",$month_before;
my $last_day_of_prev_month = DateTime->last_day_of_month(
    year  => $month_before->year,
    month => $month_before->month,
);
say "last_day_of_prev_month:",$last_day_of_prev_month;

say "aln_day:",$last_day_of_prev_month->strftime("%d");
say "yyyymm:",$last_day_of_prev_month->strftime("%Y%m");
say "yymm:",$last_day_of_prev_month->strftime("%y%m");
say "year_nbr:",$last_day_of_prev_month->strftime("%Y");
say "mth_nbr:",$last_day_of_prev_month->strftime("%m");
say "end_day:",$last_day_of_prev_month->day();
say "yer_nbr_old :",$last_day_of_prev_month->subtract( years => 1 )->strftime("%Y");
say "yyyymm12_old :",$last_day_of_prev_month->subtract( years => 1 )->strftime("%Y"),'12';
say "XXX";


die $dt->datetime();


# $t[4] -= 1;

```






