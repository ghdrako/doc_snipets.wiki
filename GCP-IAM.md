In GCP, an IAM policy can be summarized as "[who] [can do what] [on what resources]."
It has, therefore, three components:
* who: This can be a Google account, a Google group, a service account, or an entire
G-suite or Cloud Identity domain.
* can do what: The permissions defined by an IAM role. There are three kinds
of roles: primitive, predefined, and custom, as follows:
> 1. Primitive: These are the broad roles of owner, editor, and viewer. A viewer can
examine but not change the state or configuration of a resource (that is, a viewer
has read-only access); an editor can do everything a viewer can do, plus change
the state and configuration of a resource; and an owner can do everything the
editor can do, plus manage roles and permissions on the resource. If they're
the owner at the project level, they can also set up billing for that project. The
additional primitive role of the Billing administrator exists at the project level for
access to setting up and managing billing, but not to editing project resources.