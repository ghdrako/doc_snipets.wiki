In PostgreSQL, the Visibility Map (VM) is a specialized data structure that optimizes the VACUUM process and enhances the performance of index-only
scans. The VM tracks whether all tuples (rows) on a specific page of a table are visible to all active transactions. This enables PostgreSQL to skip unnecessary operations during VACUUM and perform faster index-only scans when possible.

Key fFunctions Visibility Map
* Optimizing VACUUM
  * The VM indicates whether a page contains any dead tuples (deleted or updated rows that need cleanup).
  * If a page is marked as " all visible ," the VACUUM process can skip it entirely since there are no dead tuples to remove. This increases VACUUM efficiency, especially for large tables, by avoiding unnecessary scans.
* Index-Only Scans:
  * The VM helps optimize index-only scans, allowing PostgreSQL to return query results using only index data without reading the corresponding table (heap) pages.
  * For an index-only scan to be possible, PostgreSQL must ensure that all tuples in the relevant heap pages are visible to all transactions (no row visibility checks needed). The VM provides this information.
  * If a page is marked " all visible " in the VM, PostgreSQL can skip fetching actual data from the table and return results based on the index alone.