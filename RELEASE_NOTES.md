# API Changelog 2.59 vs. 2.60


## API Changes

### GET /admins/settings
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /admins/settings
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /alert-watchers
-  added the new optional `query` request parameter `context_names`


### GET /alert-watchers
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /alert-watchers
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /alert-watchers
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### PATCH /alerts
-  added the new optional `query` request parameter `context_names`


### DELETE /alerts/rules
-  added the new optional `query` request parameter `context_names`


### PATCH /alerts/rules
-  added the new optional `query` request parameter `context_names`


### POST /alerts/rules
-  added the new optional `query` request parameter `context_names`


### DELETE /arrays
-  added the new optional `query` request parameter `context_names`


### GET /arrays/cache
-  added the new optional `header` request parameter `x-request-id`
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `filter`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the new optional `query` request parameter `sort`
-  added the new optional `query` request parameter `total_item_count`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `more_items_remaining` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /arrays/erasures
-  added the new optional `query` request parameter `context_names`


### GET /arrays/erasures
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /arrays/erasures
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /arrays/erasures
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /arrays/eula
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /arrays/eula
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /arrays/factory-reset-token
-  added the new optional `query` request parameter `context_names`


### GET /arrays/factory-reset-token
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /arrays/factory-reset-token
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /arrays/ntp-test
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `filter`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the new optional `query` request parameter `sort`
-  added the new optional `query` request parameter `total_item_count`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /arrays/nvme-config
-  endpoint added


### PATCH /arrays/nvme-config
-  endpoint added


### GET /arrays/performance
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /arrays/performance/by-link
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /buckets
-  added the optional property `items/eradication_config` to the response with the `200` status (shared schema: `Bucket`, also at `total/eradication_config`)
-  added the optional property `items/eradication_config` to the response with the `207` status (shared schema: `Bucket`, also at `total/eradication_config`)
-  added the optional property `items/object_lock_config` to the response with the `200` status (shared schema: `Bucket`, also at `total/object_lock_config`)
-  added the optional property `items/object_lock_config` to the response with the `207` status (shared schema: `Bucket`, also at `total/object_lock_config`)


### PATCH /buckets
-  added the new optional request property `object_lock_config`
-  added the optional property `items/eradication_config` to the response with the `200` status
-  added the optional property `items/object_lock_config` to the response with the `200` status


### POST /buckets
-  added the optional property `items/eradication_config` to the response with the `200` status
-  added the optional property `items/object_lock_config` to the response with the `200` status


### GET /directories/performance
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoryPerformance`, also at `total/antivirus_usec_per_read_op`)


### GET /directories/performance/by-array
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `207` status (shared schema: `DirectoriesPerformanceByArray`, also at `total/antivirus_usec_per_read_op`)


### PATCH /hosts
-  added the new optional request property `allow_disconnect`


### GET /network-interfaces/neighbors
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /network-interfaces/port-details
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /pods/performance
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_usec_per_read_op`)


### GET /pods/performance/by-array
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `207` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `207` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `207` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `207` status (shared schema: `PodPerformanceByArray`, also at `total/antivirus_usec_per_read_op`)


### GET /realms/performance
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_policy_evaluation_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_policy_evaluation_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_queue_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_queue_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_scan_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_scan_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `200` status (shared schema: `ContainerPerformance`, also at `total/antivirus_usec_per_read_op`)
-  added the optional property `items/antivirus_usec_per_read_op` to the response with the `207` status (shared schema: `ContainerPerformance`, also at `total/antivirus_usec_per_read_op`)


### DELETE /software
-  added the new optional `query` request parameter `context_names`


### GET /software
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /software-bundle
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software-bundle
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /software-check
-  added the new optional `query` request parameter `context_names`


### GET /software-check
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software-check
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /software-installation-steps
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /software-installations
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /software-installations
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /software-installations
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /software-patches
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software-patches
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /software-patches/catalog
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /software-versions
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`





