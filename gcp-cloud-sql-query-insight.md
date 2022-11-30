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