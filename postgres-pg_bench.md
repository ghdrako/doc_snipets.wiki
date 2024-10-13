To start using pgBench, you first need to initialize a test database. This sets up a set of standard test tables with data for benchmarking:
```
pgbench -i -s 10 database_name
```
The -s 10 flag represents the scale factor, which determines the size of the test data. A higher scale factor creates larger tables, simulating more intensive workloads.

After initialization, you can run a benchmark test to evaluate how the database performs under load. For example:
```
pgbench -c 10 -t 1000 database_name
```
This command simulates 10 clients (-c 10), each executing 1,000 transactions (-t 1000), providing a realistic simulation of concurrent database activity. The tool then reports key performance metrics, such as:

    Transactions per second (TPS): Indicates the throughput of the database.
    Latency: Measures the response time for each transaction, helping identify potential delays.
    Client-side and server-side performance: Allows you to evaluate both sides of the transaction process.

pgBench also supports advanced features like custom scripts, different transaction types, and adjustable workloads, making it highly customizable for various performance scenarios. Whether you're stress-testing your system or fine-tuning PostgreSQL for production workloads, pgBench provides valuable insights into how your database will perform under load.