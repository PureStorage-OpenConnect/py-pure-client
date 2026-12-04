# py-pure-client 1.100.1

Restores the Pure1 REST 1.6 planning and recommendations calls that 1.100.0 removed from the `Pure1_1_6` client.
The Pure1-1.6 spec now includes them as patch release Pure1-1.6.2. No FlashArray or FlashBlade changes.

## Pure1 REST 1.6 (Pure1-1.6.2)

### POST /arrays/simulations
-  endpoint added (`post_arrays_simulations`)

### GET /recommendations
-  endpoint added (`get_recommendations`)

### GET /recommendations/flasharray-hardware-upgrade
-  endpoint added (`get_recommendations_flasharray_hardware_upgrade`)

### GET /recommendations/license-upgrade
-  endpoint added (`get_recommendations_license_upgrade`)

### GET /recommendations/support-contract-renewal
-  endpoint added (`get_recommendations_support_contract_renewal`)
