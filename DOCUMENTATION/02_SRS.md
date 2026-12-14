# Software Requirements Specification (SRS) – SauceDemo (as tested)

## Functional requirements
| ID | Requirement |
|---|---|
| FR-01 | The system shall authenticate users with a username and password and redirect valid users to the inventory page. |
| FR-02 | The system shall reject invalid, empty and locked-out accounts and show a specific error message. |
| FR-03 | The system shall list six products with name, description, image and price. |
| FR-04 | The system shall sort products by name (A–Z, Z–A) and price (low–high, high–low). |
| FR-05 | The system shall allow adding/removing products from the inventory and cart pages and show the item count in a cart badge. |
| FR-06 | The cart shall show selected products, prices and quantities, and allow Continue Shopping and Checkout. |
| FR-07 | Checkout shall require first name, last name and postal code, with a specific error for each missing field. |
| FR-08 | The overview shall show items, item total, 8% tax and total (= item total + tax). |
| FR-09 | Finishing an order shall show a confirmation page; Back Home returns to the inventory. |
| FR-10 | Logout shall return to the login page; protected pages shall be inaccessible when logged out. |

## Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-01 | Usability: labels, buttons and images are visible and clear. |
| NFR-02 | Reliability: cart contents persist across page refresh within a session. |
| NFR-03 | Performance: pages respond within the 10 s test timeout (performance_glitch_user observed separately). |
| NFR-04 | Security/Access control: protected URLs redirect to login with an error message. |
| NFR-05 | Compatibility: tested on Chrome; Firefox via `--browser firefox`. |
