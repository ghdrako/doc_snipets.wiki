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
* **GCP managed** : Cannot be downloaded and are automatically rotated Managed by Google for many Google Cloud services to run internal Google processes on your behalf Ex. Google APIs Service Agent (<project_number>@cloudservices.gserviceaccount.com IAM Role: Editor) - use wheen you enable APIs or service that need it
* **User-managed**: Create, manage, and rotate yourself serviceAccout.key.create() serviceAccout.key.delete()
   *  **User service accouts** include **default service accounts**. There are user service accouts create when you use some Google Cloud Service to help you get started. Ex App Engine Default Service Account <PROJECT_ID>@appspot.gserviceaccount.com, Compute Engine Service Account <PROJECT_NUMBER>-compute@cloudservices.gserviceaccount.com Default service account are generally granted the editor role on your project. In production it may be too match so it's recomended to create your own user service accounts to apply more restrictive role to them.

```
gcloud iam service-accounts list # List user-managed service accounts
gcloud projects get-iam-policy PROJECT # See all service accout included  Google-managed onces with project role binding
gcloud iam service-accounts create <NAME>  # create user managed service account in current project  with no rule assigment 
gcloud iam service-accounts create <NAME> \
--display-name 'DISPLAY_NAME' \
--description 'DESCRIPTION'
gcloud iam service-accounts describe <SEVICE_ACCOUNT> # show info abaut sa including description and display name
gcloud iam service-accounts update <NAME> \
--display-name 'DISPLAY_NAME' \
--description 'DESCRIPTION'
gcloud iam service-accounts get-iam-policy  <SEVICE_ACCOUNT>
gcloud iam service-accounts disable <SEVICE_ACCOUNT>
gcloud iam service-accounts enable <SEVICE_ACCOUNT>
gcloud iam service-accounts delete <SEVICE_ACCOUNT>
```
Roles to manage service accouts:
* Create Service Accout roles/iam.serviceAccountCreator
* Delete Service Account roles/iam.serviceAccountDeleter
* Service Account User roles/iam.serviceAccoutUser - run operation as service account , attach service accouts to certain resources
* Service Account Admin roles/iam.serviceAccountAdmin - very pawerfull
* Service Account Key Admin roles/iam.serviceAccountKeyAdmin - create/upload/delete service accout key
* Service Account Token Creator  roles/iam.serviceAccountTokenCreator - create OAuth2 tokens,inpersonate service acounts,sign blobs, generate self-signed JWT

Managing Service Accout Keys
- rotating keys

```
gcloud iam service-accounts keys upload PUB_KEY_FILE --iam-account=SERVICE_ACCOUNT # upload public key to sa
gcloud iam service-accounts keys create OUTPUT_FILE --iam-account=SERVICE_ACCOUNT # google generate key pair and seve private key in fileprivate key. it's ony time when privet key is provided to you

curl --request POST --header 'Authorization: Bearer $(glod auth print-access-token)"
'https://iam.googleapis.com/v1/projects/-/serviceAccounts/SERVICE_ACCOUT_EMAIL/keys' # generate key via API
gcloud iam service-accounts keys list --iam-account=SERVICE_ACCOUNT # list currently exist with KEY_ID
gcloud iam service-accounts keys delete KEY_ID --iam-account=SERVICE_ACCOUNT # delete key with KEY_ID
```

# Short-lived service account credentials
* user with role Service Accoutn token creatorgcloud GROUP create OAuth2 token ...
```
gcloud GROUP COMMAND --impersonate-service-account SERVICE_ACCOUNT # no key required
```
if a principal has the Service Account User role on a service account, and the service account has the Cloud SQL Admin role ( roles/cloudsql. admin ) on the project, then the principal can impersonate the service account to create a Cloud SQL instance.
**Service Account User role  allows that person to use a service account. You could perform this activity for a specific user, group, or domain.** 

Service Accout Structure
* Email
* Key - authenticated by public/private key per, no password
* Accessible by
  * user accout
  * application
  * compute instance
* IAM Roles:
  * Cloud SQL Viewer
  * BigQuery Data Editor

### IAM Best Practice
* Principle of least privilege - minimal access level required to get the job done
* Use groups when when configuring GCP access
* Assign roles to the groups instead of invidual users
* Utilizing predefined roles offers less administrative overhead. Predefined role are managed by Google but Custom role are not
* Audit logs record project-levelpermitionchanges
* Audit policy changes
* Export audit logs to Cloud Storage to store your logs for long periods of time
