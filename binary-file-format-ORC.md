* https://orc.apache.org/specification/ORCv1/

ORC (Optimized Row Columnar), like Parquet, is also a columnar file format and
 successor to Apache Hive’s standard RCFile format. ORC provides ACID support, has
 built-in indexes for faster data retrieval, and supports complex data types like struct,
 lists, and maps.

The ORC file format is as follows:
 * Each ORC file contains the header, footer, and multiple data blocks known as stripes.
 * The header has details to indicate that the file is in ORC format.
 * Each stripe consists of index data, row data, and stripe footer.
 * Index data holds the indexes for the stored data and stores the min and max values for row groups.
 * Row data holds the actual data used in scanning.
 * The stripe footer contains details related to each column, including encoding,  location, min, and max values.
 * The file footer contains statistics related to stripes in the files, the number of rows  in each stripe, and other helpful information that can help skip data.

ORC has 3 levels of indexes:
 * File level to store column statistics across the entire file
 * Stripe level to store column statistics across for each stripe
 * Row level to store column statistics across each set of 10,000 rows within a stripe

 File- and stripe-level column statistics are stored in the file footer  (similar to Parquet) to skip the rest of the file during scanning

 ORC has been used mostly in Hadoop ecosystems that use Hive extensively for pro
cessing data. 

ORC is the only file format that enables Hive to offer ACID features for transactional processing. 

