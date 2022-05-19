It has storage, compute, memory, and network capabilities as well as different operating systems
(OSes) already built in, which can be customized to your needs (more CPU, memory,
storage, and so on).

If you want to offload even more work to the cloud, you can use an API
called Managed Instance Groups (MIGs), which lets you manage multiple VMs as one.

### Managed Instance Groups (MIGs)
A MIG is a cluster of individual VMs that are managed as a single VM. The main purpose
of using MIGs is automating things such as scalability, deployments, and updates.
By shifting applications (instances) on multiple VMs quickly, the cloud can do
the following:
* Scale up and down.
* Minimize downtime in case one of the VMs crashes or shuts down.
* Monitor application health and verify each application is working as expected on
every VM. If an application does not respond, the cloud auto-heals by creating a
new instance of the app.
* Automatically deploy new versions using different rollout scenarios, such as canary
deployments or rolling updates.

Other powerful features of MIGs include load balancing, support for stateful workloads,
and multiple zone coverages (which can be used to reduce latency).


### Preemptible VMs
are short-lived instances that last up to 24 hours and can reduce the costs of
GCE workloads (especially fault-tolerant workloads) by up to 80%.
Preemptible VMs are great options for batch jobs (you can start up as many
preemptible VMs as you want) and they shut down gracefully, giving your app
time to save its data. Most importantly, preemptible VMs cost significantly less
than regular VMs and are easy to create and end.


### When choose
It's also ideal for bringing existing systems or applications to the cloud (using a migration strategy as
simple as lift and shift). On a similar note, GCE is also great for applications that require
specific third-party solutions or a specific (or custom) OS or kernel, as it is most likely to
be able to accommodate all of your licensing requirements. The powerful VMs are also
ideal for large databases and other resource-intensive workloads. Finally, as with GKE,
GCE also supports network protocols other than HTTP/S.



### Exam Tip
If you do not have an external IP, then a bastion host should be used, also
referred to as terminal servers. If you need access to resources that have
internal IP addresses only, then bastion hosts are configured with external IP
addresses and act as a gateway to your internal resources.

### Snapshots
It is possible to snapshot a persistent disk and use this as part of a new instance creation,
even if is still attached to a running instance. Snapshots can be used to create a new
custom image or instance. Snapshots can be created for a number of reasons, one of which
is data protection. It is recommended to have a snapshot schedule to reduce data loss.
Snapshots are also global resources, which means they are accessible by any resource in
the same project.

Snapshots are incremental and, therefore, will contain blocks that are different
from the previous snapshot. Therefore, if you perform regular snapshots, the
cost is less than performing a regular full image of the disk. Each snapshot is
stored across multiple locations within GCP for redundancy. Snapshots can be
stored across projects with the correct permissions.