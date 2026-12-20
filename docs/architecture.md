# Marina Stores — System Architecture

## 1. Architecture Overview

Marina Stores uses a monorepo architecture consisting of a React frontend, a Django REST Framework backend, and a PostgreSQL relational database.

The frontend communicates with the backend through a versioned REST API. The backend manages business logic, authentication, authorization, data validation, and database operations.

The system is designed to support a central headquarters (HQ) and multiple retail branches, with centralized management of inventory, purchasing, pricing, financial operations, and reporting.

The architecture prioritizes:

- Data integrity and consistency.
- Secure authentication and authorization.
- Centralized business rules.
- Multi-location inventory management.
- Auditability and accountability.
- Maintainability and scalability.
- Reliable backups and recovery.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Programming language | TypeScript |
| Styling | Tailwind CSS |
| Backend | Python |
| Backend framework | Django |
| API | Django REST Framework |
| Database | PostgreSQL |
| Authentication | JSON Web Tokens (JWT) |
| Caching | Redis |
| Testing | pytest |
| Containerization | Docker |
| API communication | REST / JSON |

## 3. System Components and Responsibilities

### 3.1 Frontend

The frontend is responsible for:

- Displaying application screens and dashboards.
- Managing navigation and user interactions.
- Collecting and validating form input for usability.
- Communicating with the backend API.
- Displaying API responses and errors.
- Providing role-appropriate interfaces.
- Supporting search, filtering, sorting, and pagination.

The frontend must not independently enforce business permissions or security rules.

### 3.2 Backend

The backend is the central authority for application operations.

Responsibilities include:

- Authentication and authorization.
- Business rule enforcement.
- Data validation.
- Inventory and stock management.
- Purchasing and supplier management.
- Sales and customer management.
- Invoicing and financial operations.
- Reporting and notifications.
- Audit logging.
- API request and response processing.

### 3.3 PostgreSQL

PostgreSQL stores permanent application data.

Responsibilities include:

- Maintaining relational data.
- Enforcing database constraints.
- Supporting transactional operations.
- Maintaining referential integrity.
- Supporting inventory and financial records.
- Providing reliable data persistence.

### 3.4 Redis

Redis supports:

- Application caching.
- Background task processing.
- Temporary application data.
- Other asynchronous operations where required.

Redis is not the permanent source of business data.

## 4. Backend Domain Modules

The backend will be organized into business-domain applications.

Planned modules include:

- accounts
- employees
- departments
- locations
- inventory
- suppliers
- customers
- sales
- purchases
- invoicing
- expenses
- finance
- reports
- notifications
- audit

Modules will be introduced incrementally.

Each module should maintain clear responsibilities and communicate with other modules through defined application interfaces.

## 5. Frontend Organization

The React frontend will use feature-based organization.

Planned directory structure:

- `app/` — Application setup, routing, and providers.
- `components/` — Reusable interface components.
- `features/` — Business-domain functionality.
- `services/` — API client and endpoint communication.
- `hooks/` — Reusable React hooks.
- `types/` — Shared TypeScript types.
- `utils/` — General-purpose utilities.

Each business feature should maintain its own components, types, services, and related logic where appropriate.

## 6. API Contract

The backend exposes a versioned REST API.

Standards:

- API prefix: `/api/v1/`
- Data exchange format: JSON.
- Resource routes: plural nouns.
- Dates and timestamps: ISO 8601.
- Monetary values: decimal representations.
- Currency: KES.
- List endpoints: pagination, filtering, and searching.
- Errors: consistent response structures.
- Authentication: JWT.
- Authorization: enforced by the backend.

The API should use appropriate HTTP methods and status codes.

Breaking API changes should be introduced through controlled versioning.

## 7. Organizational and Location Architecture

Marina Stores will operate using a centralized headquarters and multiple branches.

### Headquarters (HQ)

HQ is responsible for:

- Centralized inventory management.
- Supplier relationships.
- Receiving supplier deliveries.
- Purchasing approvals.
- Global pricing management.
- Branch stock allocation.
- Financial oversight.
- Consolidated reporting.
- Centralized administration.

### Branches

Each branch is responsible for:

- Selling its allocated inventory.
- Recording sales.
- Managing branch-level stock.
- Recording operating expenses.
- Managing customers.
- Recording stock discrepancies.
- Maintaining operational records.

Branch users must only access information permitted by their assigned roles and locations.

### Stock Transfers

- HQ can allocate stock to branches.
- Branch-to-branch transfers require HQ approval.
- Transfers must be recorded and traceable.
- Stock balances must be updated through controlled transactions.

## 8. Inventory Architecture

Inventory management will use a transaction-based stock ledger.

The system will support:

- Product registration.
- Product categories.
- Stock receipts.
- Stock transfers.
- Stock adjustments.
- Stock reservations.
- Stock recalls.
- Damaged and expired stock.
- Stocktaking.
- Inventory reporting.

Products may use different tracking methods:

- No additional tracking.
- Batch or lot tracking.
- Serial number tracking.

Inventory quantities will distinguish:

- Physical stock.
- Reserved stock.
- Held stock.
- Available stock.

Available stock is calculated as:

`Available = Physical - Reserved - Held`

Stock movements must be recorded in an immutable ledger.

Historical stock transactions must not be silently overwritten or deleted.

## 9. Purchasing and Supplier Architecture

Purchasing will follow a controlled workflow:

1. Purchase request.
2. Purchase order.
3. Supplier delivery.
4. Goods received note (GRN).
5. Inspection.
6. Acceptance or rejection.
7. Inventory update.
8. Supplier invoice recording.
9. Payment processing.

The system must support partial deliveries, rejected goods, supplier credits, and installment payments.

Supplier payment approvals must follow the defined authorization structure.

## 10. Sales and Customer Architecture

The sales module will support:

- Point of sale operations.
- Product selection.
- Pricing and discounts.
- Sales invoices.
- Customer records.
- Customer payments.
- Partial payments.
- Customer credit facilities.
- Returns and refunds.
- Exchanges.
- Store credit.

Sales must be associated with the appropriate branch.

Each sale must preserve a snapshot of the actual selling price and relevant product information at the time of the transaction.

Credit sales and exceptional refunds must follow approval requirements.

## 11. Financial Architecture

The financial modules will support:

- Supplier invoices.
- Customer invoices.
- Supplier payments.
- Customer payments.
- Operating expenses.
- Expense approvals.
- Branch budgets.
- Financial summaries.
- Profitability reporting.
- Exportable financial reports.

Financial records must maintain historical accuracy.

Monetary values will use decimal precision rather than floating-point arithmetic.

The default operating currency is Kenyan Shillings (KES).

Financial approvals and payment authorization must be separated according to the defined roles.

## 12. Authentication and Authorization

The system will use JWT-based authentication.

Authentication responsibilities include:

- User login.
- Access token generation.
- Refresh token generation.
- Access token validation.
- Token refresh.
- Protected API endpoints.

Role-based access control (RBAC) will define permissions.

Initial roles:

- Administrator.
- Manager.
- Employee.

Permissions will be enforced by the backend.

Sensitive operations must require appropriate authorization and, where necessary, additional approval.

## 13. Security Boundaries

The backend is the authority for:

- Authentication.
- Authorization.
- Business validation.
- Access to protected information.
- Financial approvals.
- Inventory operations.

Security requirements include:

- Secrets must be stored outside source code.
- Environment files must not be committed to Git.
- Passwords must be securely hashed.
- API endpoints must enforce permissions.
- Database access must use appropriate credentials.
- Production must use HTTPS.
- Sensitive operations must be audited.
- Access must follow the principle of least privilege.

The frontend must never be trusted to enforce permissions by itself.

## 14. Data Architecture

PostgreSQL is the source of truth for permanent application data.

Database design principles:

- UUID primary keys.
- Human-readable reference codes where appropriate.
- Relational integrity.
- Appropriate database constraints.
- Selective indexing.
- Transactional consistency.
- Controlled deletion and deactivation.
- Historical record preservation.

Timestamps will be stored consistently and displayed using the Africa/Nairobi timezone.

Inventory and financial operations must use database transactions where consistency is essential.

Critical stock operations must prevent concurrent transactions from creating invalid balances.

## 15. Audit and Activity Logging

The system will maintain an audit trail for important business operations.

Audited activities include:

- Authentication events.
- User and permission changes.
- Inventory adjustments.
- Stock transfers.
- Sales and refunds.
- Purchase approvals.
- Financial approvals.
- Expense records.
- Pricing changes.

Audit records should identify the responsible user, affected record, operation, and relevant timestamps.

Important historical records must remain traceable.

## 16. Deployment Architecture

The application will use Docker for containerized deployment.

Planned services include:

- Frontend application.
- Django backend.
- PostgreSQL database.
- Redis service.
- Background worker where required.

Development, testing, staging, and production environments must remain separate.

Production configuration must use secure environment variables and appropriate network restrictions.

Database backups and recovery procedures must be established before production deployment.

## 17. Testing Strategy

The application will use automated testing.

Planned testing includes:

- Unit tests.
- API tests.
- Authentication tests.
- Authorization tests.
- Database constraint tests.
- Inventory transaction tests.
- Sales workflow tests.
- Purchasing workflow tests.
- Financial calculation tests.
- Integration tests.

Critical business operations must have automated tests before production release.

## 18. Data Ownership and Source of Truth

PostgreSQL is the authoritative source for permanent business data.

Redis is used for supporting services such as caching and background processing. It is not an authoritative database.

The backend owns business rules and data integrity.

The frontend consumes backend data and presents it to users.

All permanent business transactions must be recorded through controlled backend operations.

## 19. Development Principles

Development will follow these principles:

1. Build incrementally.
2. Verify each milestone before proceeding.
3. Keep business logic in the backend.
4. Maintain clear separation of responsibilities.
5. Preserve historical business records.
6. Test critical operations.
7. Protect credentials and sensitive information.
8. Use Git for version control.
9. Document significant architectural decisions.
10. Prioritize data integrity and security.

---

**Document:** Marina Stores System Architecture
**Architecture style:** Monorepo with a REST API backend
**Primary database:** PostgreSQL
**Primary currency:** KES
**Operating timezone:** Africa/Nairobi
**API version:** v1
