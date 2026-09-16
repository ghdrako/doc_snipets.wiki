---
tags:
  - cloud
  - gcp
---

# GCP CloudSheduler

The best option will be to use [Cloud Scheluder](https://cloud.google.com/scheduler/docs/quickstart) to schedule a job that publishes to a Pub/Sub topic. Then, have a [Cloud Function](https://cloud.google.com/functions/docs/quickstart-console) subscribed to this topic so it get's triggered by the message sent.

You can configure this job to run as a [Daily routine](https://cloud.google.com/scheduler/docs/configuring/cron-job-schedules?hl=en_US&_ga=2.15040560.-762591278.1543924925#defining_the_job_schedule) x times a day.