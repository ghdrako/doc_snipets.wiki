* https://cloud.google.com/sql/docs/postgres/using-query-insights
* https://cloud.google.com/blog/topics/developers-practitioners/boost-your-query-performance-troubleshooting-skills-cloud-sql-insights
* https://cloud.google.com/blog/topics/developers-practitioners/introducing-sqlcommenter-open-source-orm-auto-instrumentation-library
* https://google.github.io/sqlcommenter/#support
* https://github.com/google/sqlcommenter
* https://codelabs.developers.google.com/codelabs/cloud-sql-insights-intro#0


There's no additional cost for Query insights. You can access one week of data on the Query insights dashboard.
Query insights doesn't occupy any storage space in your Cloud SQL instance storage space. Metrics are stored in Cloud Monitoring.

### IAM permissions
To view a query plan or perform end-to-end tracing, you need specific IAM permissions.
[Create a custom role](https://cloud.google.com/iam/docs/creating-custom-roles#creating_a_custom_role) and add the ``cloudtrace.traces.get`` IAM permission to it. Then, add this role to each user account that needs to use Query insights.

```
gcloud sql instances patch INSTANCE_ID --insights-config-query-insights-enabled
```
* ``--insights-config-record-client-address``
* ``--insights-config-record-application-tags``
* ``--insights-config-query-string-length``  - default 1024 bytes
* ``--query_plans_per_minut``                - default 5 per minute

```
gcloud sql instances patch INSTANCE_ID --no-insights-config-query-insights-enabled
```


Developers can use tags to associate queries with specific business functions, such as payment, inventory, business analytics, and shipping. Developers can then quickly evaluate the database load contributed by specific microservices or user flows, for example.

Developers simply add tags to their application code:
```
UPDATE "payment" SET "balance" = ("payment"."balance" + ?) WHERE "payment"."name"::text LIKE ? /* application='rideshare',controller='payment_charge',route='demo/charge'*/
```

ORMs are used in most applications to simplify database query development. One of the drawbacks of ORMs is that they can generate inefficient queries that are very difficult to diagnose. Insights provides [SQL Commenter](https://google.github.io/sqlcommenter/), an open-source library that auto-instruments your ORMs to help identify which application code is causing problems. Once installed, SQL Commenter automatically tags queries, alleviating the need to make any changes to application code. SQL Commenter supports [many popular ORMs](https://google.github.io/sqlcommenter/#frameworks) such as Hibernate, Spring, Express, Django, Flask, and others.