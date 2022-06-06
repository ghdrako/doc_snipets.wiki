A managed instance group is a feature of GCE that allows you to group VM instances
together as a cluster, and associate autoscaling policies to that group so that new instances
can be added (scaled out) or removed (scaled in) as needed. This capability is also
referred to as **horizontal scalability**. You can configure scaling events so that they happen
automatically based on load, and they can be one of **CPU utilization, load balancing service
capacity, or monitoring metrics (which can be any custom monitoring metrics you create)**.
Instance groups can be load balanced with a GCP load balancing service just like VMs
can, and, with the load balancing service capacity option as an autoscaling policy, you can
define the capacity of an instance in the load balancer's backend service, which can be
based on backend utilization or requests per second.

#### Stateful MIGs

If the application you're working
with relies on having the unique state of each instance that hosts it preserved (including
things such as instance name, data on attached persistent disks, and metadata) upon
a restart, recreation, or update event, then stateful MIGs will have you covered. Instances
that run stateful workloads can't simply be discarded and recreated in the same way that
stateless MIGs can. Therefore, Google Cloud delivers the stateful MIG as a service that
allows you to preserve instance state.
Stateful workloads can't be easily scaled horizontally since scaling, in this case, could
require data replication, creation or deletion of data shards, or changes to the overall
application configuration. However, with stateful MIGs, you can still achieve autohealing
features and manual horizontal scaling while preserving state. In addition, you also have
the capability of applying controlled updates (rolling updates) to the instances. Examples
of stateful applications that could benefit from this include ElasticSearch, Kafka, and
Jenkins or database applications such as Cassandra, mongoDB, and MySQL.

Stateful MIGs are not separate services in GCP, but rather, a MIG is considered stateful
if you have created a stateful configuration. This means that you can convert a "regular"
stateless MIG into a stateful MIG after its creation by adding stateful configuration to
it. You do that by setting a non-empty stateful policy and/or one or more non-empty
per-instance configs. A stateful policy defines items that you want to preserve for all
instances, whereas a per-instance config defines instance-specific items to preserve. GCE
will apply your stateful policy configuration to new and existing instances in the MIG
automatically, without disrupting running VMs. Converting an existing MIG into a
stateful MIG is as simple as running a gcloud command, as follows:
```
$ gcloud compute instance-groups managed update MIG_NAME \
--stateful-disk device-name=DEVICE_NAME
```



*  | Stateful MIG | Stateless MIG
-- | -- | --
Workloads | Stateful workloads where disks, IP addresses, and/or metadata are preserved on VM recreate operations. | Highly available and scalable stateless workloads, where disks and IP addresses are recreated from scratch on horizontal scaling, autohealing, auto-updating, and VM recreation.
MIG features | Autohealing; Automated rolling updates; Multi-zone deployments | Autohealing; Automated rolling updates; Multi-zone deployments;       Autoscaling
Preservable items | Instance names; Persistent disks, including support for disks that are not defined in the instance template Instance-specific metadata ; IP addresses (Preview) | Instance names


### When to use stateful MIGs
Stateful MIGs are intended for applications with stateful data or configuration, such as:
* **Databases**: Cassandra, ElasticSearch, mongoDB, and ZooKeeper
* **Data processing applications**: Kafka and Flink.
* **Other stateful applications**: TeamCity, Jenkins, Bamboo, DNS servers with stateful IP address, and custom stateful workloads.
* **Legacy monolith applications**: These applications store application state on a boot disk or additional persistent disks, or they rely on stateful configuration, such as specific VM instance names, IP addresses, or metadata key values.
* **Batch workloads with checkpointing**. With this configuration, you can preserve checkpointed results of long-running computation in anticipation of workload or VM failure or instance preemption. Stateful MIGs can recreate a failed machine, while preserving its data disk, so that your computation can continue from the last checkpoint.


