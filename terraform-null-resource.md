## null_resource
1) Is useful when we need to do something that is not directly associated with the lifecycle of an actual resource ex running scripts, update instance
2) Within a null_resource, you can configure provisioners to run scripts to do pretty much whatever you want ex ssh to instance and run a command or connect to a database to execute a query, or simply run a script to register an instance with DNS,
3) Just like provisioners, it is a googd idea to use null_resource sparingly (rarry) since it adds to the complexity of Teraform usage
4) test it 

Actions that are done inside a null_resource are nto managed by Terraform. If you decide to call a command to create resources in your null_resource, Terraform will not know about the resource creation and therefore can't manage its lifecycle and state.
 