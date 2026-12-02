# API Changelog 2.30 vs. 2.31


## API Changes

### GET /admins/settings
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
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


### GET /alert-watchers/test
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### GET /alerts
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /alerts
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /api-clients
-  added the new optional `query` request parameter `context_names`


### GET /api-clients
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /api-clients
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /api-clients
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /certificate-groups
-  added the new optional `query` request parameter `context_names`


### GET /certificate-groups
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /certificate-groups
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /certificate-groups/certificates
-  added the new optional `query` request parameter `context_names`


### GET /certificate-groups/certificates
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /certificate-groups/certificates
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /certificate-groups/uses
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /certificates
-  added the new optional `query` request parameter `context_names`


### GET /certificates
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /certificates
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /certificates
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /certificates/certificate-groups
-  added the new optional `query` request parameter `context_names`


### GET /certificates/certificate-groups
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /certificates/certificate-groups
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /certificates/certificate-signing-requests
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /certificates/uses
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /file-system-snapshots
-  added the new optional request property `keep_for`


### POST /file-system-snapshots
-  added the new optional request property `keep_for`


### DELETE /kmip
-  added the new optional `query` request parameter `context_names`


### GET /kmip
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /kmip
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /kmip
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /kmip/test
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `filter`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the new optional `query` request parameter `sort`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /maintenance-windows
-  added the new optional `query` request parameter `context_names`


### GET /maintenance-windows
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /maintenance-windows
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /mmc-access-policies
-  endpoint added


### GET /mmc-access-policies
-  endpoint added


### PATCH /mmc-access-policies
-  endpoint added


### POST /mmc-access-policies
-  endpoint added


### GET /mmc-access-policies/members
-  endpoint added


### DELETE /mmc-access-policies/rules
-  endpoint added


### GET /mmc-access-policies/rules
-  endpoint added


### PATCH /mmc-access-policies/rules
-  endpoint added


### POST /mmc-access-policies/rules
-  endpoint added


### DELETE /mmc-access-policies/servers
-  endpoint added


### GET /mmc-access-policies/servers
-  endpoint added


### PATCH /mmc-access-policies/servers
-  endpoint added


### POST /mmc-access-policies/servers
-  endpoint added


### DELETE /network-interfaces
-  added the new optional `query` request parameter `context_names`


### GET /network-interfaces
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /network-interfaces
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /network-interfaces
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /network-interfaces/neighbors
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /network-interfaces/ping
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /network-interfaces/tls-policies
-  added the new optional `query` request parameter `context_names`


### GET /network-interfaces/tls-policies
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /network-interfaces/tls-policies
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /network-interfaces/trace
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /node-groups/nodes
-  added the optional property `items/context` to the response with the `200` status


### POST /node-groups/nodes
-  added the optional property `items/context` to the response with the `200` status


### GET /object-store-roles/object-store-trust-policies
-  the response optional property `items/rules/effect` became not read-only for the status `200`
-  the response optional property `items/rules/effect` became not read-only for the status `207`


### GET /object-store-roles/object-store-trust-policies/rules
-  the response optional property `items/effect` became not read-only for the status `200`
-  the response optional property `items/effect` became not read-only for the status `207`


### PATCH /object-store-roles/object-store-trust-policies/rules
-  the request optional property `effect` became not read-only
-  the response optional property `items/effect` became not read-only for the status `200`


### POST /object-store-roles/object-store-trust-policies/rules
-  the request optional property `effect` became not read-only
-  the response optional property `items/effect` became not read-only for the status `200`


### PATCH /object-store-roles/object-store-trust-policies/upload
-  the response optional property `items/rules/effect` became not read-only for the status `200`


### PATCH /object-store-roles/object-store-trust-policies/upload/test
-  endpoint added


### DELETE /realm-connections
-  added the new optional `query` request parameter `context_names`


### GET /realm-connections
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /realm-connections
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /realm-connections/connection-key
-  added the new optional `query` request parameter `context_names`


### GET /realm-connections/connection-key
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /realm-connections/connection-key
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /realms
-  added the new optional `query` request parameter `context_names`


### GET /realms
-  added the optional property `items/context` to the response with the `200` status (shared schema: `Realm`, also at `total/context`)
-  added the optional property `items/context` to the response with the `207` status (shared schema: `Realm`, also at `total/context`)


### PATCH /realms
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /realms
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /remote-arrays
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /remote-arrays
-  added the optional property `items/context` to the response with the `200` status


### GET /remote-realms
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /resiliency-groups/members
-  added the optional property `items/context` to the response with the `200` status


### DELETE /resource-accesses
-  added the new optional `query` request parameter `context_names`


### GET /resource-accesses
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /resource-accesses/batch
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /servers/mmc-access-policies
-  endpoint added


### GET /servers/mmc-access-policies
-  endpoint added


### PATCH /servers/mmc-access-policies
-  endpoint added


### POST /servers/mmc-access-policies
-  endpoint added


### DELETE /smb-share-policies
-  added the new optional `query` request parameter `detach_policy`
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`


### GET /smb-share-policies
-  added the new optional `query` request parameter `exclusive`
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`
-  added the optional property `items/exclusive_member` to the response with the `200` status
-  added the optional property `items/exclusive_member` to the response with the `207` status
-  added the optional property `items/rules/exclusive_member` to the response with the `200` status
-  added the optional property `items/rules/exclusive_member` to the response with the `207` status


### PATCH /smb-share-policies
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`
-  added the new optional request property `rules/exclusive_member`
-  added the optional property `items/exclusive_member` to the response with the `200` status
-  added the optional property `items/rules/exclusive_member` to the response with the `200` status


### POST /smb-share-policies
-  added the new optional `query` request parameter `replace_attachment`
-  added the new optional request property `exclusive_member`
-  added the optional property `items/exclusive_member` to the response with the `200` status
-  added the optional property `items/rules/exclusive_member` to the response with the `200` status


### DELETE /smb-share-policies/rules
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`


### GET /smb-share-policies/rules
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`
-  added the optional property `items/exclusive_member` to the response with the `200` status
-  added the optional property `items/exclusive_member` to the response with the `207` status


### PATCH /smb-share-policies/rules
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`
-  added the new optional request property `exclusive_member`
-  added the optional property `items/exclusive_member` to the response with the `200` status


### POST /smb-share-policies/rules
-  added the new optional `query` request parameter `exclusive_member_ids`
-  added the new optional `query` request parameter `exclusive_member_names`
-  added the optional property `items/exclusive_member` to the response with the `200` status


### GET /snmp-agents
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /snmp-agents
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /snmp-agents/mib
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the new optional `query` request parameter `limit`
-  added the new optional `query` request parameter `offset`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /snmp-managers
-  added the new optional `query` request parameter `context_names`


### GET /snmp-managers
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /snmp-managers
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /snmp-managers
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /snmp-managers/test
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### GET /software-bundle
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software-bundle
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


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


### GET /software-patches
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /software-patches
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### DELETE /sso/oidc/idps
-  added the new optional `query` request parameter `context_names`


### GET /sso/oidc/idps
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /sso/oidc/idps
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /sso/oidc/idps
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /sso/oidc/idps/test
-  endpoint added


### PATCH /sso/oidc/idps/test
-  endpoint added


### DELETE /sso/saml2/idps
-  added the new optional `query` request parameter `context_names`


### GET /sso/saml2/idps
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /sso/saml2/idps
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /sso/saml2/idps
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /sso/saml2/idps/test
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the new optional `query` request parameter `continuation_token`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /sso/saml2/idps/test
-  added the new optional `query` request parameter `context_names`
-  added the new optional request property `test_parameters`
-  added the optional property `continuation_token` to the response with the `200` status
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the optional property `total_item_count` to the response with the `200` status


### DELETE /tls-policies
-  added the new optional `query` request parameter `context_names`


### GET /tls-policies
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### PATCH /tls-policies
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### POST /tls-policies
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status


### GET /tls-policies/members
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### DELETE /tls-policies/network-interfaces
-  added the new optional `query` request parameter `context_names`


### GET /tls-policies/network-interfaces
-  added the new optional `query` request parameter `allow_errors`
-  added the new optional `query` request parameter `context_names`
-  added the optional property `errors` to the response with the `200` status
-  added the optional property `items/context` to the response with the `200` status
-  added the success response with the status `207`


### POST /tls-policies/network-interfaces
-  added the new optional `query` request parameter `context_names`
-  added the optional property `items/context` to the response with the `200` status




## Components
-  removed the schema `_policyManagementAccessRole`
-  removed the schema `_policyManagementAccessRolePermission`
-  removed the schema `_policyManagementAccessRolePermissionPatch`
-  removed the schema `_policyManagementAccessRolePermissionPost`
-  removed the schema `_policyManagementAccessRolePermissionSupportedResource`
-  removed the schema `_policyManagementAccessRolePost`



