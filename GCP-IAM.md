In GCP, an IAM policy can be summarized as **"[who] [can do what] [on what resources]."**
It has, therefore, three components:
* who: This can be a Google account, a Google group, a service account, or an entire
G-suite or Cloud Identity domain.
* can do what: The permissions defined by an IAM role. There are three kinds
of roles: primitive, predefined, and custom, as follows:
> 1. **Primitive(Basic)**: These are the broad roles of **owner**, **editor**, and **viewer**. A viewer can
examine but not change the state or configuration of a resource (that is, a viewer
has read-only access); an editor can do everything a viewer can do, plus change
the state and configuration of a resource; and an owner can do everything the
editor can do, plus manage roles and permissions on the resource. If they're
the owner at the project level, they can also set up billing for that project. The
additional primitive role of the Billing administrator exists at the project level for
access to setting up and managing billing, but not to editing project resources.
**Primitive roles are applied at the project level. [can do what] [on all resources in project]**
> 2. **Predefined**: These are predefined roles specific to a GCP service that are aligned
with the typical job roles of individuals using those services. For example,
Compute Engine offers a set of predefined roles that define permissions to
Compute Engine resources exclusively, such as instanceAdmin, along with
a set of permissions necessary to create, modify, and delete virtual machines
(VMs); or imageUser, which has a more specific set of permissions for listing
and reading images. Each service will have its own set of predefined roles.
**Predefined roles are designed to map job functions. [can do what][on resource in project or folder or org]**
**Colection of permission on particular services**.
Example Instance Admin Role (compute.instance.delete,compute.instances.get,compute.instances.list,
                             compute.instances.setMachineType,compute.instances.start,compute.instances.stop
> 3. **Custom**: Roles where you can manually specify the list of permissions associated
with the role. You must create and manage these types of roles yourself, but
they're a fundamental component of the least privilege principle, which we will
discuss in more detail later.
* on what resources: The specific resources access is assigned for; that is, the scope
of the permissions, which can also be a project, folder, or organization node. Since
permissions are inherited from parent nodes, an access policy that's applied at any
of the parent levels will affect all the resources down the hierarchy. Custom roles can
only be applied at project and organization levels (not folders).



**Service accounts** are used when the "who" is a machine. They control server-to-server
interactions, such as when a VM needs to access the Cloud Storage service. It is a crucial
component of IAM as it prevents the usage (and storage) of a real user's credentials for
this type of authentication. In GCP, service accounts use managed cryptographic keys as
opposed to passwords to access resources. You can assign IAM roles to service accounts, just
like you would with any user account. They are identified with email addresses, as follows:
* PROJECT_NUMBER-compute@developer.gserviceaccount.com
* PROJECT_ID@appspot.gserviceaccount.com


### Principle of least privilege and the IAM Recommender
The principle of least privilege states that an identity (be it a user, a system, or a group)
should only be able to access the resources and perform actions that are strictly necessary
for the user or system to perform its function.

The least privilege principle is one of the components of the **zero trust** security model

### IAM allow policys
You can grant access to Google Cloud resources by using allow policies which are attached to resources. 
You can attach only one allow policy to each resource.

An allow policy is a collection of role bindings and metadata. A role binding specifies what access should be granted to a resource. It associates, or binds, one or more principals with a single IAM role and any context-specific conditions that change how and when the role is granted. The metadata includes additional information about the allow policy, such as an etag and version to facilitate policy management.

Policy metadata - etag (concurrency and consistency control) version (schema version for a given allow policy)
```
{
  "bindings": [
    {
      "members": [
        "user:jie@example.com"
      ],
      "role": "roles/resourcemanager.organizationAdmin"
    },
    {
      "members": [
        "user:raha@example.com",
        "user:jie@example.com"
      ],
      "role": "roles/resourcemanager.projectCreator"
    }
  ],
  "etag": "BwUjMhCsNvY=",
  "version": 1
}

```
```
gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
    --member=PRINCIPAL --role=ROLE_ID \
    --condition=CONDITION
# RESOURCE_TYPE projects, resource-manager folders, or organizations
```
```
#gcloud <resourceType> add-iam-policy-binding <resourceName> --member=<accountToGrantOnTheResource> --role=<roleToGrantOnTheResource>
# gcloud compute instances add-iam-policy-binding 
gcloud compute instances add-iam-policy-binding my-instance --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
# gcloud spanner instances add-iam-policy-binding
gcloud spanner instances add-iam-policy-binding my-instance --member='user:test-user@gmail.com' --role='roles/editor'
# gcloud iam service-accounts add-iam-policy-binding
# Uwaga !!! Service account can be an identity and a resource.
gcloud pubsub subscriptions get-iam-policy \
   projects/${PROJECT}/subscriptions/${SUBSCRIPTION} \
   --format json
gcloud pubsub topics get-iam-policy \
    projects/${PROJECT}/topics/${TOPIC} \
    --format json
gcloud pubsub subscriptions set-iam-policy \
  projects/${PROJECT}/subscriptions/${SUBSCRIPTION} \
  subscription_policy.json
gcloud pubsub topics set-iam-policy  \
   projects/${PROJECT}/topics/${TOPIC}     \
   topic_policy.json
gcloud iam list-testable-permissions \
   https://pubsub.googleapis.com/v1/projects/${PROJECT}/subscriptions/${SUBSCRIPTION} \
   --format json
gcloud iam list-testable-permissions \
   https://pubsub.googleapis.com/v1/projects/${PROJECT}/topics/${TOPIC} \
   --format json

```
Policy contains roles and rolmembers and is asociate with resource. Resource inherit policy from each pareents.
On top of hierarchy is organisation. Roles grant on this level are inherit by all resources.

**If you change project hierarchy the policy hierarch also changed.**

**Child policies cannot restrict access granted at the parrent level.**

org level - grant editor role and on project level grant view role - but effectivly you have editor on projrct level !!!




### Members
* google accout
* service account - represent different logical application components
* Google group - named collection fo google accounts
* Cloud Identity or G Suit DOmain

### Google Cloud Directory Sync

### Service Account
An indentity that an instance or an application can use to run API requests on your behalf. on your behalf - w Twoim imieniu

Default Compute Engine service account 
* Automatically created per project with auto-generated name and email adress   39xxxx0965-compute@developer.gserviceaccount.com
* Automaticly added as a project Editor
* By default enabled on all instances created using gcloud or GCP Console 

Service accout authenticate with keys
* GCP managed : Cannot be downloaded and are automatically rotated
* User-managed: Create, manage, and rotate yourself serviceAccout.key.create() serviceAccout.key.delete()

 **Service Account User role  allows that person to use a service account. You could perform this activity for a specific user, group, or domain.
** 

### IAM Best Practice
* Principle of least privilege - minimal access level required to get the job done
* Use groups when when configuring GCP access
* Assign roles to the groups instead of invidual users
* Utilizing predefined roles offers less administrative overhead. Predefined role are managed by Google but Custom role are not
* Audit logs record project-levelpermitionchanges
* Audit policy changes
* Export audit logs to Cloud Storage to store your logs for long periods of time
