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