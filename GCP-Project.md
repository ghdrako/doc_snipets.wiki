---
tags:
  - cloud
  - gcp
---

# GCP Project

For every project in GCP, the following must be defined:
* Project Name: Set by you and doesn't need to be globally unique. Can be changed after project creation.
* Project ID: Can be set by you but needs to be globally unique and cannot be changed.
* Project Number: Assigned by GCP. It is globally unique and cannot be changed.

### Resource hierarchy
The project level is where you enable and manage GCP capabilities such as specific APIs
to be used, billing, and other Google services, and is also where you can add or remove
collaborators. Any resources that are created are connected to a project and belong to
exactly one project. A project can have multiple owners and users, and multiple projects
can be organized into folders. Folders can nest other folders (sub-folders) up to 10 levels
deep, and contain a combination of projects and folders. 

One common way to define a folder hierarchy is to have each folder represent
a department within the company, with sub-folders representing different teams within
the department, each with their own sub-folders representing different applications
managed by the team. These will then contain one or more projects that will host the
actual cloud resources. At the top level of the hierarchy is the organization node.

At every level in this hierarchy (and down to the cloud resources for certain types of
resources), Identity and Access Management (IAM) policies can be defined, which
are inherited by the nodes down the hierarchy. For example, a policy applied at the
organization node level will be automatically inherited by all folders, projects, and
resources under it.

Folders can also be used to isolate requirements for different environments, such as
production and development. You are not required to organize projects into folders,
but it is a recommended best practice that will greatly facilitate management (and
access management in particular) for your projects. An organization node is also not
a requirement, and not necessarily something you have to obtain if, for example,
you have a GCP project for your own personal use and experimentation.

One important thing to note is that an access policy, when applied at a level in the
hierarchy, cannot take away access that's been granted at a lower level. For example,
a policy applied at project A granting user John editing access will take effect even
if, at the organization node (the project's parent level), view-only access is granted. The
less restrictive (that is, more permissive) access is applied in this case, and user John will
be able to edit resources under project A (but still not under other projects belonging to
the same organization)