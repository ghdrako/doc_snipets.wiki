Cloud Storage
Storage Classes
* Regional - used in one region
* Multi-Regional - used globally - geo redundancy - in store 2 geographic location - placed only on lulti regiona location US,Asia,Europe
* Nearline - once a month min 30 dey - buckup
* Coldline - once a year  min 90 day - archiving and disaster revovery

Object Livecycle Managament

Access Control
* Cloud IAM
* ACL - how can access objects in buckets (max 100 ACL per object) Permition(Owner Writer Reader) Scope(user,group ex AllUsers,ALlAuthenticatedUsers) ACL entry = [scope + permition]
* signed URL (and timed) gsutil signurl -d 10m path/to/privatekey.p12 gs://bucket/object operation permmitet in ticket (HTTP GET,PUT DELETE)
* signed Policy Document


* Object change Notification - web Hook
* Pub Sub Object change Notification - better (faster and cost effective)

Strong Global Cosistency
* Read-after-write
* Read-after-metadata-update
* Read-after-update
* Read-after-delete
* Bucket listing
* Object listing
* Granting access to resource


1)stworz backet - unikaln nazwa globalnie - dodaj pro0jekt bo tez unikalna nazwa globalnie w gcp z consoli web lub
```
gsutil mb -p [project-name] -c [storage-class] -l [bucket-location] gs://[bucket-name]/

gsutil mb [-b (on|off)] [-c <class>] [-l <location>] [-p <proj_id>]
          [--retention <time>] gs://<bucket_name>...
```


### Single global namespace simplifies locating buckets and objects
buckets are containers which hold objects, and objects exist inside of those buckets and not apart from them. So, buckets are containers for our purposes for data, buckets are identified in a single globally unique name space. So that means, once a name is given to a bucket, it can't be used by anyone else until that bucket's deleted and that name is released. Having a global name space for buckets greatly simplifies locating any particular bucket. When the bucket is created it's associated with a particular region or multiple regions, choosing a region close to where the data will be processed will reduce latency. And if you're processing the data using cloud services within that region, it will see you on network egress charges. When an object is stored, cloud storage replicates that object, it'll then monitor the replicas and if one of them is lost or corrupted it'll replace it automatically with a fresh copy. This is how cloud storage get many of the nines of durability, from multi-region bucket the objects are replicated across regions. And for a single region bucket as you might expect, the objects are replicated across zones within that one region. In any case, when the object is retrieved it's served up from the closest replica to the requester. And that's how the low-latency happens, multiple requesters could be retrieving the objects at the same time from different replicas, and that's how high throughput is achieved. Finally, the objects are stored with metadata, metadata is information about that object. Additional cloud storage features use the metadata for purposes such as, access control, compression, encryption and lifecycle management of those objects and buckets. For example, cloud storage knows when an object was stored, it can automatically set up to delete it after a period of time. This feature uses the object metadata to determine when to delete that object. When you create a bucket, you need to make several decisions. The first is the location of that bucket, location is set when a bucket is created and it can never be changed. If you need to move a bucket later, you'll have to copy all the contents to the new location and pay for the network egress charges. So choose your location very carefully, their location could be a single region such as Europe north one or Asia South one. It might be multiple regions, like EU or Asia, this means that the object is replicated in several regions within the European Union or Asia respectively. The third option is to have the location to be a dual region bucket. For example, North America for means that the object is replicated in the US Central one and US East one. So how do you choose a region? Well, let's say if all of your computation and all of your users are in Asia, you can choose an Asian region to reduce network latency. But beyond that, how do you choose between Asia South one and Asia multi-region? You can select one region and the data will be replicated to multiple zones within this region. This way a single zone might go down but you'll still have access to the data, different zones within the same region provide isolation from most types of physical infrastructure and infrastructure software service failures. But if the entire region goes down such that there's like a flood in the region, for example, you won't be able to access that regional data. If you want to make sure that the data is available during a natural disaster. You could select multi-region or dual region, in which case is the replicas will be stored in physically separate data centers. And you can read more about this in the current SLAs online, I'll provide a link to it. Third, you need to determine how often you need to access or change your data. You can get deep discounts on storing the data if you're willing to pay a lot more when you need to access it. The discount starts to make sense, if you'll access the data no more than once a month or once a quarter, what are some scenarios? Well, good examples are archival storage, backups or disaster recovery, and the discount really works in your favor. If you access the data only once a quarter or once a year, these are called storage classes. Look at the link to see the SLAs and the costs associated with each of these storage classes. Cloud storage uses the bucket name and the object name to simulate a file system. This is how it works, the bucket name is the first term in the URI, a forward slash is appended to it, and then it's concatenated with the object name. The object name allows the forward slash character as a valid character in the name, the very long object name with forward slash characters in it. Looks like a file path system even though it's just a single name, in the example shown the bucket name is de class. The object name is de/modules/O2/script.sh, the forward slashes are just characters in the name. If this path were in a file system, it would appear to be shown on the left with a set of nested directories beginning with d class. Now for all practical purposes, Google Cloud Storage works like a file system, but there are some key differences. For example, imagine that you wanted to move all the files in the 02 directory to the 03 directory inside of the modules directory. In a file system, you'd have an actual directory structure or structures and you would simply modify the file system metadata, so the entire move is atomic. But in an object store simulating a file system, you'd have to search through all of the objects contained in the bucket for names that had 02 in the right position in the name. Then you'd have to edit each object name and rename them using 03. This would produce apparently the same result though moving the files between directories. However, instead of working with a dozen files in a directory, the system had to search over possibly thousands of objects in the bucket to locate the ones with the right names and then change each of them. So the performance characteristics are a little different. It might take longer to move a dozen objects from the directory 02 to the directory 03, depending on how many other objects are stored within that bucket.

**A best practice** is to avoid the use of sensitive information as part of bucket names, because bucket names are in a global namespace. Bucket names not the data in the buckets, the data in the buckets can be kept private if you need it to be.

Cloud storage has many object management features. For example, you can set a retention policy on all of the objects in a bucket like, the object should be expired after 30 days automatically. You can also use versioning, so you can have multiple versions of an object and they're each tracked and available if necessary, you might even set up lifecycle management. So automatically move objects that have been accessed in 30 days to nearline storage class or after 90 days to coldline storage to help optimize your costs.


storage-class
- standard storage hot data
- nearline storage one per month
- coldline storage one per quarter
- archiveline storage one per year (archive)


single-region
dual-regin
multi-region

For data analysis workloads, it's common to use a standard storage bucket within a region for staging your data.
you need the data to be available to your data processing computing resources, and these will often be within a single region. 
Co-locating your resources this way maximizes the performance for data-intensive computations and could reduce network charges. 

A project is a base-level organizing entity for creating and using resources and services for managing billing, APIs, and permissions. 
Zones and regions physically organize the GCP resources you use, whereas projects logically organize them. Projects can be created, managed, 
deleted, even recovered from accidental deletions. Folders are another logical grouping you can have for collections of projects. 
Having an organization is required to use folders.


### Example
```
gsutil mb -c nearline gs://some-bucket
gsutil mb -l asia gs://some-bucket
gsutil mb -c standard -l us-east1 gs://some-bucket
gsutil mb --retention 1y gs://some-bucket
gsutil mb --retention 36m gs://some-bucket
gsutil mb -b off gs://bucket-with-acls
gsutil mb -b on gs://bucket-with-no-acls
gsutil mb -p ${PROJECT} gs://realtimecrypto-${PROJECT}


export PROJECT_ID=$DEVSHELL_PROJECT_ID
export DEST_BUCKET_NAME="$PROJECT_ID-destination"
export SRC_BUCKET_NAME="$PROJECT_ID-source"
echo “Making bucket: gs://$DEST_BUCKET_NAME”
gsutil mb --retention 120m -c standard -l europe-west3 -p $DEVSHELL_PROJECT_ID gs://$DEST_BUCKET_NAME 
gsutil mb --retention 120m -c standard -l us-central1 -p $DEVSHELL_PROJECT_ID gs://$SRC_BUCKET_NAME 

export PROJECT_ID=$(gcloud cofig list --format 'value(core.project)' 2>/dev/null)
gsutil mb -c regional -l us-central1 gd://${PROJECT_ID}-serving-bucket

gsutil mb -p ${DEVSHELL_PROJECT_ID} -c standard -l EU gs://${DEVSHELL_PROJECT_ID}

export PROJECT_ID=$DEVSHELL_PROJECT_ID
gsutil mb -p $PROJECT_ID \
    -c regional    \
    -l us-central1 \
    gs://$PROJECT_ID-vcm/

gsutil ls gs://<bucket>             # List bucket
gsutil cp earthquake* gs://<bucket> # Copy file to bucket

# Add permition to backet 
gsutil acl ch -u allUsers:R gd://${PROJECT_ID}-serving-bucket # make the bucket public
gsutil acl ch -u allUsers:R gd://${PROJECT_ID}-serving-bucket/file.txt # make the file public

# Confirm acces to file
curl http://storage.googleapis.com/${PROJECT_ID}-serving-bucket/file.txt
```


### UI
Storage->browser->perrmisions->add members
add memeber and role

member:allUser
role: Storage->Storage Object Viewer

5) Simulate reguests to file  (10000 times)
```
ab -n 10000 http://storage.googleapis.com/${PROJECT_ID}-serving-bucket/file.txt
```
5) gsutil rm -r gs://turing-thought-284314_test
```
gsutil -m rm -r gs://realtimecrypto-${PROJECT}/*
gsutil rb gs://realtimecrypto-${PROJECT}
```

### Optimizing Cost with Google Cloud Storage https://www.qwiklabs.com/focuses/7830?parent=catalog
1) Enable the Cloud Scheduler API:
```gcloud services enable cloudscheduler.googleapis.com```

2) Clone the repository:
```git clone https://github.com/GoogleCloudPlatform/gcf-automated-resource-cleanup.git && cd gcf-automated-resource-cleanup/```

3) Set environment variables and make the repository folder your $WORKDIR where you run all commands related to this lab:
```
export PROJECT_ID=$(gcloud config list --format 'value(core.project)' 2>/dev/null)
WORKDIR=$(pwd)
```
4) Install Apache Bench, an open source load-generation tool:
```
sudo apt-get install apache2-utils -y
```
**ab** is a tool for benchmarking your Apache Hypertext Transfer Protocol (HTTP) server https://httpd.apache.org/docs/2.4/programs/ab.html

5) Create Cloud Storage buckets and add a file
```
cd $WORKDIR/migrate-storage
export PROJECT_ID=$(gcloud config list --format 'value(core.project)' 2>/dev/null)
gsutil mb -c regional -l us-central1 gs://${PROJECT_ID}-serving-bucket
gsutil acl ch -u allUsers:R gs://${PROJECT_ID}-serving-bucket
gsutil cp $WORKDIR/migrate-storage/testfile.txt  gs://${PROJECT_ID}-serving-bucket
gsutil acl ch -u allUsers:R gs://${PROJECT_ID}-serving-bucket/testfile.txt
curl http://storage.googleapis.com/${PROJECT_ID}-serving-bucket/testfile.txt

gsutil mb -c regional -l us-central1 gs://${PROJECT_ID}-idle-bucket
```
6) Create a Monitoring dashboard
In the Cloud Console, click Navigation menu > Monitoring.
Wait for your workspace to be provisioned.
In the left panel, click Dashboards > Create Dashboard.
Name the Dashboard Bucket Usage and click Confirm.
In the top right of the window, click Add Chart.
For Chart Title, type Bucket Access.
For Find resource type and metric, type gcs_bucket for the resource, then select the Request count metric.
To filter by the method name:
  - For Filter, select method.
  - For Value, select ReadObject.
  - Click Apply.
To group the metrics by bucket name, in the Group By drop-down list, click bucket_name.
Click Save.
You’ve configured Cloud Monitoring to observe object access in your buckets. 

7) Generate load on the serving bucket
```
ab -n 10000 http://storage.googleapis.com/$PROJECT_ID-serving-bucket/testfile.txt
```
In the left panel, click Dashboards and then click the name of your Dashboard that is Bucket Usage to see the Bucket Access chart.
If you closed this tab earlier, select Navigation menu > Monitoring, and then in the left panel, click Dashboards > Bucket Usage.
View traffic details.
In the Bucket Access section, click the hamburger in the upper right to view the traffic details under the chart.
If you don't see bucket_name, you may have to check bucket_name in the Legend Columns:

8) deploy the Cloud Function
```
cat $WORKDIR/migrate-storage/main.py | grep "migrate_storage(" -A 15

def migrate_storage(request):
    # process incoming request to get the bucket to be migrated:
    request_json = request.get_json(force=True)
    # bucket names are globally unique
    bucket_name = request_json['incident']['resource_name']

    # create storage client
    storage_client = storage.Client()

    # get bucket
    bucket = storage_client.get_bucket(bucket_name)

    # update storage class
    bucket.storage_class = "NEARLINE"
    bucket.patch()
```

Deploy the Cloud Function:
```
gcloud functions deploy migrate_storage --trigger-http --runtime=python37
```
Capture the trigger URL into an environment variable that you use in the next section:
```
export FUNCTION_URL=$(gcloud functions describe migrate_storage --format=json | jq -r '.httpsTrigger.url')
```
9) Test and validate alerting automation
```
export IDLE_BUCKET_NAME=$PROJECT_ID-idle-bucket
```
Send a test notification to the Cloud Function you deployed using the incident.json file:
```
envsubst < $WORKDIR/migrate-storage/incident.json | curl -X POST -H "Content-Type: application/json" $FUNCTION_URL -d @-
```
Confirm that the idle bucket was migrated to Nearline:
```
gsutil defstorageclass get gs://$PROJECT_ID-idle-bucket
```
------------------------------
Permition 

1) IAM Access Control on Bucket Level  (reader,Writer,Owner)
2) ACL policy



Cloud storage supports logging of data access and those logs are immutable. In addition to cloud audit logs in Google Cloud Storage access logs. There are various holds and locks that you can place in the data itself. For auditing purposes, you can place a hold on an object and all the operations that could change or delete the objects are suspended until that hold is released. You can also lock a bucket and no changes or deletions can occur until the lock is released. Finally, there is a locked retention policy as we previously discussed. And it continues to remain in effect and prevent deletion whether a bucket lock or an object hold or enforce or not. Data locking is different from encryption. Where encryption prevents somebody from understanding the data, locking prevents them from modifying the data.
Play video starting at 4 minutes 36 seconds and follow transcript4:36
There are a whole host of special use cases supported by cloud storage. For example, decompressive coding. By default, the data you upload is the same data that you get back from cloud storage. This includes gzip archives, which are usually returned as gzip archives. However, if you tag an object properly in the metadata, you can cause cloud storage to decompress the file as it's being served. Benefits of the smaller compressed file are faster upload and lower storage cost compared with the uncompressed files. You can set up a bucket to be requester pays. Normally, if data is accessed from a different region, you have to pay network egress charges, that's traffic going out of the network. You can make the requester pay, so that you pay only for data storage.
Play video starting at 5 minutes 27 seconds and follow transcript5:27
You can create a sign URL to anonymously share an object in cloud storage. And even have the URL expire after a period of time.
Play video starting at 5 minutes 36 seconds and follow transcript5:36
It's possible to upload a single object in pieces and create a composite object without having to concatenate the pieces after upload.