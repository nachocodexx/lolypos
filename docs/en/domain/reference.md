# Domain model reference

Public fields declared by domain models and their base classes. Repository interfaces, DTOs and Mongo documents are documented separately.

## `contexts/catalog/domain/brand.py`

### `Brand`

Reference Entity: Brand. Independent of Product aggregate.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `icon_name` | `Optional[str]` | field | `None` | Name of the icon shown in the catalog. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `image_url` | `str` | field | `DEFAULT_IMAGE_URL` | URL of the record image. |
| `name` | `str` | field | `required` | Display name of the record. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `contexts/catalog/domain/category.py`

### `Category`

Reference Entity: Category. Self-referential tree. Independent of Product aggregate.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `icon_name` | `Optional[str]` | field | `None` | Name of the icon shown in the catalog. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `image_url` | `str` | field | `DEFAULT_IMAGE_URL` | URL of the record image. |
| `name` | `str` | field | `required` | Display name of the record. |
| `parent_id` | `Optional[UUID]` | field | `None` | Parent category in the hierarchy. |
| `slug` | `Slug` | field | `required` | Stable textual identifier used in routes and searches. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `contexts/catalog/domain/events.py`

### `ProductVariantAddedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `product_id` | `UUID` | field | `None` | Product that owns this record. |
| `sku` | `str` | field | `''` | Unique internal variant code. |
| `variant_id` | `UUID` | field | `None` | Variant that owns this record. |

### `ProductDiscontinuedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `product_id` | `UUID` | field | `None` | Product that owns this record. |

## `contexts/catalog/domain/packaging.py`

### `ContainerType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `BAG` | `'bag'` | enum | `—` | Allowed `ContainerType` value: 'bag'. |
| `BLISTER` | `'blister'` | enum | `—` | Allowed `ContainerType` value: 'blister'. |
| `BOTTLE` | `'bottle'` | enum | `—` | Allowed `ContainerType` value: 'bottle'. |
| `BOX` | `'box'` | enum | `—` | Allowed `ContainerType` value: 'box'. |
| `CAN` | `'can'` | enum | `—` | Allowed `ContainerType` value: 'can'. |
| `CARTON` | `'carton'` | enum | `—` | Allowed `ContainerType` value: 'carton'. |
| `CUP` | `'cup'` | enum | `—` | Allowed `ContainerType` value: 'cup'. |
| `JAR` | `'jar'` | enum | `—` | Allowed `ContainerType` value: 'jar'. |
| `NONE` | `'none'` | enum | `—` | Allowed `ContainerType` value: 'none'. |
| `OTHER` | `'other'` | enum | `—` | Allowed `ContainerType` value: 'other'. |
| `POUCH` | `'pouch'` | enum | `—` | Allowed `ContainerType` value: 'pouch'. |
| `SACHET` | `'sachet'` | enum | `—` | Allowed `ContainerType` value: 'sachet'. |
| `TRAY` | `'tray'` | enum | `—` | Allowed `ContainerType` value: 'tray'. |
| `TUBE` | `'tube'` | enum | `—` | Allowed `ContainerType` value: 'tube'. |
| `WRAPPER` | `'wrapper'` | enum | `—` | Allowed `ContainerType` value: 'wrapper'. |

### `Material`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ALUMINUM` | `'aluminum'` | enum | `—` | Allowed `Material` value: 'aluminum'. |
| `CARDBOARD` | `'cardboard'` | enum | `—` | Allowed `Material` value: 'cardboard'. |
| `COMPOSITE` | `'composite'` | enum | `—` | Allowed `Material` value: 'composite'. |
| `FOAM` | `'foam'` | enum | `—` | Allowed `Material` value: 'foam'. |
| `GLASS` | `'glass'` | enum | `—` | Allowed `Material` value: 'glass'. |
| `NYLON` | `'nylon'` | enum | `—` | Allowed `Material` value: 'nylon'. |
| `OTHER` | `'other'` | enum | `—` | Allowed `Material` value: 'other'. |
| `PAPER` | `'paper'` | enum | `—` | Allowed `Material` value: 'paper'. |
| `PAPERBOARD` | `'paperboard'` | enum | `—` | Allowed `Material` value: 'paperboard'. |
| `PLASTIC` | `'plastic'` | enum | `—` | Allowed `Material` value: 'plastic'. |
| `TIN` | `'tin'` | enum | `—` | Allowed `Material` value: 'tin'. |

### `SizeUnit`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `G` | `'g'` | enum | `—` | Allowed `SizeUnit` value: 'g'. |
| `KG` | `'kg'` | enum | `—` | Allowed `SizeUnit` value: 'kg'. |
| `L` | `'l'` | enum | `—` | Allowed `SizeUnit` value: 'l'. |
| `LB` | `'lb'` | enum | `—` | Allowed `SizeUnit` value: 'lb'. |
| `ML` | `'ml'` | enum | `—` | Allowed `SizeUnit` value: 'ml'. |
| `OZ` | `'oz'` | enum | `—` | Allowed `SizeUnit` value: 'oz'. |
| `UNITS` | `'units'` | enum | `—` | Allowed `SizeUnit` value: 'units'. |

### `PackagingSpec`

Immutable value object describing a variant's physical packaging. Equality is structural — two specs with identical fields are equal. Validation fires in __post_init__; construction raises ValueError on violation.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `container_type` | `ContainerType` | field | `required` | Container used to package the variant. |
| `material` | `Material` | field | `required` | Container or packaging material. |
| `pack_quantity` | `int` | field | `1` | Number of units in the package. |
| `size_unit` | `SizeUnit` | field | `required` | Unit of measure for size. |
| `size_value` | `Decimal` | field | `required` | Numeric size magnitude. |

## `contexts/catalog/domain/product.py`

### `ProductVariant`

Entity: ProductVariant — part of the Product aggregate. Must only be mutated through Product methods. BR-CA-01: price must be > 0. cost, safety_stock, reorder_point live here because each variant is a distinct sellable SKU.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `cost` | `Decimal` | field | `Decimal('0')` | Acquisition or production cost. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `icon_name` | `Optional[str]` | field | `None` | Name of the icon shown in the catalog. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `image_url` | `str` | field | `DEFAULT_IMAGE_URL` | URL of the record image. |
| `is_active` | `bool` | field | `True` | Whether the record can be used. |
| `name` | `str` | field | `''` | Display name of the record. |
| `packaging` | `PackagingSpec \| None` | field | `None` | Variant packaging specification. |
| `price` | `Money` | field | `required` | Variant selling price. |
| `product_id` | `UUID` | field | `required` | Product that owns this record. |
| `reorder_point` | `int` | field | `0` | Unit threshold that triggers a replenishment alert. |
| `safety_stock` | `int` | field | `0` | Desired minimum reserve of units. |
| `sku` | `SKU` | field | `required` | Unique internal variant code. |
| `units_per_pack` | `int` | field | `1` | Base units consumed by one sold variant. |
| `upc` | `Optional[UPC]` | field | `None` | Product or variant barcode. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `weight_kg` | `Optional[float]` | field | `None` | Weight in kilograms. |

### `Product`

Aggregate Root: Product. BR-CA-02: SKU unique per store (enforced at repo level + here within product). BR-CA-03: activate requires at least one active variant. BR-CA-04: never delete if sold — use discontinue().  Product is a catalog container (e.g., "Coca Cola"). The sellable unit is ProductVariant, which carries price, cost, safety_stock, and reorder_point per SKU. Current stock level is an inventory concern and lives in the InventoryItem aggregate.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `base_unit_label` | `Optional[str]` | field | `None` | Name of the shared inventory base unit. |
| `brand_id` | `Optional[UUID]` | field | `None` | Brand associated with the product. |
| `category_id` | `UUID` | field | `required` | Primary category associated with the product. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `inventory_type` | `InventoryType` | field | `InventoryType.PER_VARIANT` | Whether variants share inventory or hold separate stock. |
| `name` | `str` | field | `required` | Display name of the record. |
| `status` | `ProductStatus` | field | `ProductStatus.DRAFT` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `variants` | `list[ProductVariant]` | field | `computed` | Variants belonging to the product. |

## `contexts/customer/domain/customer.py`

### `CreditTransactionType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `CHARGE` | `'CHARGE'` | enum | `—` | Allowed `CreditTransactionType` value: 'CHARGE'. |
| `PAYMENT` | `'PAYMENT'` | enum | `—` | Allowed `CreditTransactionType` value: 'PAYMENT'. |

### `CreditTransactionSource`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `PAYMENT` | `'PAYMENT'` | enum | `—` | Allowed `CreditTransactionSource` value: 'PAYMENT'. |
| `VOID_COMPENSATION` | `'VOID_COMPENSATION'` | enum | `—` | Allowed `CreditTransactionSource` value: 'VOID_COMPENSATION'. |

### `Customer`

Aggregate Root: Customer. Store-scoped customer profile.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `email` | `Optional[str]` | field | `None` | Contact email address. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `is_active` | `bool` | field | `True` | Whether the record can be used. |
| `is_blocked` | `bool` | field | `False` | Whether the customer is blocked. |
| `name` | `str` | field | `required` | Display name of the record. |
| `notes` | `str` | field | `''` | Free-form notes entered by the user. |
| `phone` | `Optional[str]` | field | `None` | Contact phone number. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `CustomerAccount`

Aggregate Root: CustomerAccount. One per customer per store. Created lazily on first credit sale. BR-CU-04: balance_owed can never go below 0.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `balance_owed` | `Decimal` | field | `Decimal('0')` | Customer's outstanding balance. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `customer_id` | `UUID` | field | `required` | Customer associated with the operation. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `CreditTransaction`

Append-only record of a CHARGE or PAYMENT on a CustomerAccount. Not an aggregate — never mutated after creation.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `amount` | `Decimal` | field | `required` | Monetary amount of the operation. |
| `customer_id` | `UUID` | field | `required` | Customer associated with the operation. |
| `id` | `UUID \| None` | field | `None` | Unique entity identifier. |
| `notes` | `str` | field | `''` | Free-form notes entered by the user. |
| `payment_method` | `Optional[PaymentMethod]` | field | `None` | Method chosen to pay for the sale. |
| `recorded_at` | `datetime \| None` | field | `None` | Time when the operation was recorded. |
| `sale_id` | `Optional[UUID]` | field | `None` | Sale associated with the record. |
| `shift_id` | `Optional[UUID]` | field | `None` | Shift associated with the record. |
| `source` | `CreditTransactionSource` | field | `CreditTransactionSource.PAYMENT` | Origin of the event or transaction. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `transaction_type` | `CreditTransactionType` | field | `required` | Kind of customer credit transaction. |

## `contexts/customer/domain/events.py`

### `CustomerCreatedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

### `CustomerUpdatedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |

### `CustomerBlockedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

### `CustomerUnblockedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

### `CustomerAccountChargedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `sale_id` | `UUID` | field | `None` | Sale associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

### `CustomerDebtPaidEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | field | `None` | Customer associated with the operation. |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

## `contexts/expense/domain/events.py`

### `ExpenseRecordedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `expense_id` | `UUID` | field | `None` | Expense that produced the event. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `shift_id` | `UUID` | field | `None` | Shift associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

## `contexts/expense/domain/expense.py`

### `ExpenseCategory`

Reference Entity: ExpenseCategory. Store-scoped, owner-managed.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `is_system` | `bool` | field | `False` | Whether the system created the record. |
| `name` | `str` | field | `required` | Display name of the record. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `Expense`

Aggregate Root: Expense. BR-EX-01: must belong to an open shift (enforced in use case). BR-EX-04: can carry multiple categories.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `amount` | `Money` | field | `required` | Monetary amount of the operation. |
| `category_ids` | `list[UUID]` | field | `None` | Categories assigned to the record. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `description` | `str` | field | `''` | Explanation shown to the user. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `name` | `str` | field | `required` | Display name of the record. |
| `payment_method` | `PaymentMethod` | field | `PaymentMethod.CASH` | Method chosen to pay for the sale. |
| `recorded_at` | `datetime \| None` | field | `None` | Time when the operation was recorded. |
| `recorded_by_profile_id` | `UUID` | field | `required` | Profile of the user who recorded the operation. |
| `shift_id` | `UUID` | field | `required` | Shift associated with the record. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `contexts/identity/domain/user_profile.py`

### `AppearanceSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `accent_color` | `str` | field | `'blue'` | Accent color selected for the interface. |
| `compact_mode` | `bool` | field | `False` | Enables a more compact display layout. |
| `font_size` | `int` | field | `16` | Base font size in pixels. |
| `theme` | `str` | field | `'light'` | Light or dark visual theme. |

### `ExportationSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `default_format` | `str` | field | `'csv'` | Preferred data export format. |
| `include_headers` | `bool` | field | `True` | Whether exported files include headers. |
| `include_metadata` | `bool` | field | `True` | Whether exported files include metadata. |

### `ExplorationSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `bucket_minutes` | `int` | field | `30` | Minutes represented by each chart bucket. |
| `default_view` | `str` | field | `'grid'` | Preferred catalog display. |
| `page_size` | `int` | field | `25` | Preferred number of results per page. |
| `show_inactive_items` | `bool` | field | `False` | Whether searches include inactive records. |

### `GeneralSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `currency` | `str` | field | `'MXN'` | Code of the currency used. |
| `language` | `str` | field | `'es'` | User's preferred language. |
| `timezone` | `str` | field | `'UTC'` | Timezone used for schedules and reports. |
| `worker_gate_refresh_interval_seconds` | `int` | field | `10` | Seconds between shift availability checks. |

### `ConfirmationPreferences`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `cart_remove_item` | `bool` | field | `False` | Whether to skip confirmation when removing a cart item. |
| `close_shift` | `bool` | field | `False` | Whether to skip shift closing confirmation. |
| `delete_product` | `bool` | field | `False` | Whether to skip discontinuation confirmation. |
| `open_shift` | `bool` | field | `False` | Whether to skip shift opening confirmation. |
| `stock_update` | `bool` | field | `False` | Whether to skip stock adjustment confirmation. |
| `update_product` | `bool` | field | `False` | Whether to skip confirmation when editing products. |

### `InteractionSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `confirmation_preferences` | `ConfirmationPreferences` | field | `generated` | Preferences for confirmations before actions. |

### `TutorialState`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `completed` | `bool` | field | `False` | Whether the tutorial or process is complete. |
| `completed_at` | `str \| None` | field | `None` | Time when the process completed. |
| `skipped` | `bool` | field | `False` | Whether the step or tutorial was skipped. |

### `OnboardingSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `catalog_management` | `TutorialState` | field | `generated` | Permission to manage the catalog. |
| `create_sale` | `TutorialState` | field | `generated` | Permission to record sales. |
| `getting_started` | `TutorialState` | field | `generated` | State of the getting started tutorial. |
| `shift_management` | `TutorialState` | field | `generated` | Permission to manage shifts. |
| `stock_replenishment` | `TutorialState` | field | `generated` | Permission to replenish inventory. |

### `UserProfileSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `appearance` | `AppearanceSettings` | field | `generated` | Profile display preferences. |
| `exploration` | `ExplorationSettings` | field | `generated` | Browsing and search preferences. |
| `exportation` | `ExportationSettings` | field | `generated` | Data export preferences. |
| `general` | `GeneralSettings` | field | `generated` | General language, currency, and timezone preferences. |
| `interaction` | `InteractionSettings` | field | `generated` | Interaction and confirmation preferences. |
| `onboarding` | `OnboardingSettings` | field | `generated` | State of onboarding tutorials. |

### `UserProfile`

Aggregate Root: UserProfile. Links LolyPos to the external Xolo auth system. Owns POS-specific data: settings and the user's platform role (owner / manager / worker). Identity (password, JWT) lives in Xolo; role is a local POS concern.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `email` | `str` | property | `computed` | Contact email address. |
| `external_user_id` | `str` | field | `required` | User identifier in Xolo. |
| `first_name` | `str` | property | `computed` | Person's given name. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `last_name` | `str` | property | `computed` | Person's family name. |
| `role` | `StoreRole` | field | `StoreRole.WORKER` | Role defining permissions in the store. |
| `settings` | `UserProfileSettings` | field | `None` | Complete profile or store settings. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `username` | `str` | field | `required` | User's sign-in name. |

## `contexts/inventory/domain/events.py`

### `LowStockAlertEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `inventory_scope` | `InventoryScope` | field | `None` | Whether inventory belongs to a product or variant. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `qty_on_hand` | `int` | field | `0` | Units available after the change. |
| `reorder_point` | `int` | field | `0` | Unit threshold that triggers a replenishment alert. |
| `scope_id` | `UUID` | field | `None` | Inventory product or variant identifier. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

### `InventoryEventProcessedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `inv_event_id` | `UUID` | field | `None` | Inventory event that produced the result. |
| `inventory_scope` | `InventoryScope` | field | `None` | Whether inventory belongs to a product or variant. |
| `new_qty` | `int` | field | `0` | New available quantity after the event. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `scope_id` | `UUID` | field | `None` | Inventory product or variant identifier. |

## `contexts/inventory/domain/inventory_event.py`

### `InventoryEvent`

Immutable audit log entity for all stock changes. BR-IN-02: every stock change must produce one of these. Processed asynchronously by a background job.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `event_type` | `InventoryEventType` | field | `required` | Inventory movement type. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `inventory_scope` | `InventoryScope` | field | `required` | Whether inventory belongs to a product or variant. |
| `processed_at` | `Optional[datetime]` | field | `None` | Time when the movement was processed. |
| `quantity_delta` | `int` | field | `required` | Unit change applied to inventory by this event. |
| `reference_id` | `Optional[str]` | field | `None` | Identifier of the related record. |
| `reference_type` | `Optional[str]` | field | `None` | Type of the related record. |
| `scope_id` | `UUID` | field | `required` | Inventory product or variant identifier. |
| `status` | `InventoryEventStatus` | field | `InventoryEventStatus.PENDING` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `contexts/inventory/domain/inventory_item.py`

### `InventorySnapshot`

Immutable stock snapshot written on shift close or manual trigger.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `inventory_scope` | `InventoryScope` | field | `required` | Whether inventory belongs to a product or variant. |
| `quantity_on_hand` | `int` | field | `required` | Physical units available; cannot be negative. |
| `scope_id` | `UUID` | field | `required` | Inventory product or variant identifier. |
| `snapshot_at` | `value` | field | `computed` | Time when the inventory snapshot was taken. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `triggered_by` | `ShiftSnapshotTrigger` | field | `required` | Source that requested the inventory snapshot. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `InventoryItem`

Aggregate Root: InventoryItem. BR-IN-01: quantity_on_hand must never go below zero. BR-IN-03: only the background processor updates via apply_event(). Keyed by (inventory_scope, scope_id, store_id) — scope_id is a variant_id or product_id.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `inventory_scope` | `InventoryScope` | field | `required` | Whether inventory belongs to a product or variant. |
| `scope_id` | `UUID` | field | `required` | Inventory product or variant identifier. |
| `stock` | `StockLevel` | field | `None` | Available quantity and reorder point grouped together. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `contexts/notification/domain/models.py`

### `NotificationImportance`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `CRITICAL` | `'critical'` | enum | `—` | Allowed `NotificationImportance` value: 'critical'. |
| `INFO` | `'info'` | enum | `—` | Allowed `NotificationImportance` value: 'info'. |
| `WARNING` | `'warning'` | enum | `—` | Allowed `NotificationImportance` value: 'warning'. |

### `NotificationType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `INVENTORY_OUT_OF_STOCK` | `'inventory.out_of_stock'` | enum | `—` | Allowed `NotificationType` value: 'inventory.out_of_stock'. |
| `INVENTORY_REORDER_POINT_REACHED` | `'inventory.reorder_point_reached'` | enum | `—` | Allowed `NotificationType` value: 'inventory.reorder_point_reached'. |
| `SYSTEM_ANNOUNCEMENT` | `'system.announcement'` | enum | `—` | Allowed `NotificationType` value: 'system.announcement'. |

### `NotificationSource`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `context` | `str` | field | `required` | Domain context that produced the notification. |
| `event_id` | `str` | field | `required` | Unique event identifier. |
| `resource_id` | `str` | field | `required` | Identifier of the resource that produced the event. |
| `resource_type` | `str` | field | `required` | Type of the resource that produced the event. |

### `NotificationDestination`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `action_label` | `str \| None` | field | `None` | Label of the link to the suggested action. |
| `params` | `dict[str, str]` | field | `required` | Identifiers needed to build the internal route. |
| `route` | `str` | field | `required` | Name of the internal destination route. |

### `Notification`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | field | `generated` | Creation time in UTC. |
| `description` | `str` | field | `required` | Explanation shown to the user. |
| `destination` | `NotificationDestination \| None` | field | `None` | Optional route for addressing the alert. |
| `id` | `UUID` | field | `generated` | Unique entity identifier. |
| `importance` | `NotificationImportance` | field | `required` | Visual priority level of the alert. |
| `metadata` | `dict[str, Any]` | field | `generated` | Additional structured alert data. |
| `resolved_at` | `datetime \| None` | field | `None` | Time the alert condition ceased. |
| `source` | `NotificationSource` | field | `required` | Origin of the event or transaction. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `title` | `str` | field | `required` | Short title shown to the user. |
| `type` | `NotificationType` | field | `required` | Kind of record or alert. |

### `NotificationRecipient`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `delivered_at` | `datetime` | field | `generated` | Time the alert reached the inbox. |
| `notification_id` | `UUID` | field | `required` | Notification linked to the recipient. |
| `read_at` | `datetime \| None` | field | `None` | Time the recipient marked the alert as read. |
| `seen_at` | `datetime \| None` | field | `None` | Time the recipient opened the inbox. |
| `user_id` | `UUID` | field | `required` | Recipient or responsible user. |

## `contexts/promotion/domain/promotion.py`

### `Promotion`

Aggregate Root: Promotion. BR-PD-01: only valid if status=active and within date range. BR-PD-02: subtotal >= min_sale_amount. BR-PD-03: max_uses_total cap. BR-PD-04: discount cannot exceed subtotal.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `code` | `str` | field | `required` | User-entered identifying code. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `discount` | `DiscountValue` | field | `required` | Discount applied to the line or promotion. |
| `end_date` | `Optional[date]` | field | `None` | Last active date. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `max_uses_total` | `Optional[int]` | field | `None` | Maximum number of promotion uses. |
| `min_sale_amount` | `Optional[Money]` | field | `None` | Minimum sale amount required by the promotion. |
| `start_date` | `date` | field | `required` | First active date. |
| `status` | `PromotionStatus` | field | `PromotionStatus.ACTIVE` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `used_count` | `int` | field | `computed` | Number of times the promotion was used. |

## `contexts/sale/domain/events.py`

### `SaleCompletedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `sale_id` | `UUID` | field | `None` | Sale associated with the record. |
| `shift_id` | `UUID` | field | `None` | Shift associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |
| `total` | `Decimal` | field | `Decimal('0')` | Final amount of the operation. |

### `SaleVoidedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `sale_id` | `UUID` | field | `None` | Sale associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |

## `contexts/sale/domain/sale.py`

### `SaleItem`

Entity: SaleItem — embedded inside the Sale aggregate. BR-SA-02: unit_price locked at time of sale — immutable.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `cost_price` | `Money` | field | `None` | Unit cost used in margin calculations. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `inventory_scope` | `InventoryScope` | field | `InventoryScope.VARIANT` | Whether inventory belongs to a product or variant. |
| `inventory_scope_id` | `UUID \| None` | field | `None` | Product or variant that owns the inventory. |
| `quantity` | `int` | field | `required` | Number of units in the line item. |
| `sale_id` | `UUID` | field | `required` | Sale associated with the record. |
| `sku` | `str` | field | `required` | Unique internal variant code. |
| `total_price` | `Money` | property | `computed` | Final line item amount after calculations. |
| `unit_price` | `Money` | field | `required` | Selling price per line item unit. |
| `units_per_pack` | `int` | field | `1` | Base units consumed by one sold variant. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `variant_id` | `UUID` | field | `required` | Variant that owns this record. |

### `Payment`

Entity: Payment — within the Sale aggregate boundary. BR-PI-01: amount must equal Sale.total.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `amount` | `Money` | field | `required` | Monetary amount of the operation. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `method` | `PaymentMethod` | field | `required` | Method used to make the payment. |
| `reference` | `Optional[str]` | field | `None` | External reference or reconciliation text. |
| `sale_id` | `UUID` | field | `required` | Sale associated with the record. |
| `status` | `PaymentStatus` | field | `PaymentStatus.COMPLETED` | Current lifecycle state. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `Invoice`

Entity: Invoice — 1-to-1 with Sale. BR-PI-02: auto-generated when a sale completes. BR-PI-03: immutable once issued; voids produce a new void invoice.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `invoice_number` | `str` | field | `required` | Readable unique invoice number. |
| `issued_at` | `datetime \| None` | field | `None` | Invoice issue time. |
| `sale_id` | `UUID` | field | `required` | Sale associated with the record. |
| `status` | `InvoiceStatus` | field | `InvoiceStatus.ISSUED` | Current lifecycle state. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `Sale`

Aggregate Root: Sale. BR-SA-01: must belong to an open shift (enforced in use case). BR-SA-03: total = subtotal - discount_total + tax_total (enforced by SaleTotals). BR-SA-06: max one promotion per sale. BR-CU-01: customer_id must belong to the same store (enforced in use case).

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `customer_id` | `Optional[UUID]` | field | `None` | Customer associated with the operation. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `invoice` | `Optional[Invoice]` | field | `None` | Invoice associated with the sale. |
| `items` | `list[SaleItem]` | field | `None` | Line items in the sale or collection. |
| `payment` | `Optional[Payment]` | field | `None` | Payment associated with the sale. |
| `promotion_id` | `Optional[UUID]` | field | `None` | Promotion applied to the record. |
| `shift_id` | `UUID` | field | `required` | Shift associated with the record. |
| `status` | `SaleStatus` | field | `SaleStatus.COMPLETED` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `totals` | `SaleTotals` | field | `required` | Breakdown of subtotal, discounts, taxes, and total. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `voided_by_profile_id` | `Optional[UUID]` | field | `None` | Profile of the user who voided the sale. |
| `worker_profile_id` | `UUID` | field | `required` | Profile of the assigned worker. |

## `contexts/shift/domain/events.py`

### `ShiftClosedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `shift_id` | `UUID` | field | `None` | Shift associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |
| `user_profile_id` | `UUID` | field | `None` | Associated local user profile. |

### `ShiftAutoClosedEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | inherited | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | inherited | `generated` | Time when the event occurred. |
| `shift_id` | `UUID` | field | `None` | Shift associated with the record. |
| `store_id` | `UUID` | field | `None` | Store that owns this record. |
| `user_profile_id` | `UUID` | field | `None` | Associated local user profile. |

## `contexts/shift/domain/shift.py`

### `ShiftSnapshot`

Immutable summary written on shift close. BR-SH-04.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `shift_id` | `UUID` | field | `required` | Shift associated with the record. |
| `snapshot_at` | `Optional[datetime]` | field | `None` | Time when the inventory snapshot was taken. |
| `total_cash` | `Money` | field | `required` | Total cash calculated for the shift. |
| `total_expenses` | `Optional[Money]` | field | `None` | Sum of shift expenses. |
| `total_sales` | `Money` | field | `required` | Sum of shift sales. |
| `total_transactions` | `int` | field | `required` | Number of shift transactions. |
| `triggered_by` | `ShiftSnapshotTrigger` | field | `required` | Source that requested the inventory snapshot. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `Shift`

Aggregate Root: Shift. BR-SH-01: Only one shift per worker per store can be open at a time (enforced at use-case level). BR-SH-05: closingCashAmount must be set before closing.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `closed_by_system` | `bool` | field | `False` | Whether the system closed the shift automatically. |
| `closed_by_user_profile_id` | `Optional[UUID]` | field | `None` | Profile of the user who closed the shift. |
| `closing_cash` | `Optional[Money]` | field | `None` | Cash counted when closing the shift. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `ended_at` | `Optional[datetime]` | field | `None` | Actual ending time. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `opening_cash` | `Money` | field | `required` | Cash counted when opening the shift. |
| `schedule_entry_id` | `Optional[UUID]` | field | `None` | Schedule entry assigned to the shift. |
| `started_at` | `datetime` | field | `None` | Actual starting time. |
| `status` | `ShiftStatus` | field | `ShiftStatus.OPEN` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `user_profile_id` | `UUID` | field | `required` | Associated local user profile. |

## `contexts/store/domain/store.py`

### `TaxConfig`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `is_enabled` | `bool` | field | `False` | Whether the option is enabled. |
| `is_inclusive` | `bool` | field | `False` | Whether tax is already included in the price. |
| `name` | `str` | field | `''` | Display name of the record. |
| `rate` | `Decimal` | field | `Decimal('0')` | Rate used in the calculation. |

### `ShiftSettings`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `enforce_open_window` | `bool` | field | `False` | Requires opening a shift within its scheduled window. |
| `enforce_overdue` | `bool` | field | `False` | Enables overdue shift enforcement. |
| `manager_open_window_minutes` | `int` | field | `30` | Minutes of opening tolerance for a manager. |
| `manager_overdue_window_minutes` | `int` | field | `30` | Minutes of overdue tolerance for a manager. |
| `require_assignment_to_open` | `bool` | field | `False` | Requires staff assignment to open a shift. |
| `worker_open_window_minutes` | `int` | field | `5` | Minutes of opening tolerance for a worker. |
| `worker_overdue_window_minutes` | `int` | field | `5` | Minutes of overdue tolerance for a worker. |

### `ShiftScheduleEntry`

A named shift window for a store on a specific day of the week. BR-SC-01: no overlaps.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `day_of_week` | `int` | field | `required` | Weekday of the shift schedule. |
| `end_time` | `Time` | field | `required` | Scheduled window closing time. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `label` | `str` | field | `''` | Short visible label for the option. |
| `start_time` | `Time` | field | `required` | Scheduled window opening time. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

### `StoreUser`

Entity: StoreUser — lives inside the Store aggregate. Role is the POS-local role; identity lives in Xolo.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `abac_policy_id` | `str \| None` | field | `None` | Identifier of the Xolo access policy. |
| `assigned_at` | `datetime` | field | `None` | Time of assignment to the store. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `first_name` | `str` | field | `''` | Person's given name. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `is_active` | `bool` | property | `computed` | Whether the record can be used. |
| `last_name` | `str` | field | `''` | Person's family name. |
| `role` | `StoreRole` | field | `required` | Role defining permissions in the store. |
| `status` | `StoreUserStatus` | field | `StoreUserStatus.ACTIVE` | Current lifecycle state. |
| `store_id` | `UUID` | field | `required` | Store that owns this record. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `user_profile_id` | `UUID` | field | `required` | Associated local user profile. |
| `username` | `str` | field | `required` | User's sign-in name. |

### `Store`

Aggregate Root: Store. BR-US-02: Each store must have exactly one owner.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `address` | `str` | field | `required` | Physical or contact address. |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `name` | `str` | field | `required` | Display name of the record. |
| `phone` | `str \| None` | field | `None` | Contact phone number. |
| `shift_settings` | `ShiftSettings` | field | `None` | Rules for opening and closing shifts. |
| `status` | `StoreStatus` | field | `StoreStatus.ACTIVE` | Current lifecycle state. |
| `tax_config` | `TaxConfig` | field | `None` | Store tax rate and calculation rules. |
| `timezone` | `str` | field | `'America/Mexico_City'` | Timezone used for schedules and reports. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |
| `users` | `list[StoreUser]` | field | `computed` | Staff assigned to the store. |

## `shared/domain/base/aggregate.py`

### `AggregateRoot`

Base for all Aggregate Roots. Holds pending domain events.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | inherited | `generated` | Creation time in UTC. |
| `id` | `UUID` | inherited | `generated` | Unique entity identifier. |
| `updated_at` | `datetime` | inherited | `generated` | Last update time in UTC. |

## `shared/domain/base/domain_event.py`

### `DomainEvent`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | field | `generated` | Unique event identifier. |
| `occurred_at` | `datetime` | field | `generated` | Time when the event occurred. |

## `shared/domain/base/entity.py`

### `Entity`

Base for all Entities. Identity by id; timestamps updated on mutation.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | field | `None` | Creation time in UTC. |
| `id` | `UUID` | field | `None` | Unique entity identifier. |
| `updated_at` | `datetime` | field | `None` | Last update time in UTC. |

## `shared/domain/base/value_object.py`

### `ValueObject`

Base for all value objects. Frozen dataclass — equality by value, immutable.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |

## `shared/domain/value_objects.py`

### `StoreStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | enum | `—` | Allowed `StoreStatus` value: 'ACTIVE'. |
| `INACTIVE` | `'INACTIVE'` | enum | `—` | Allowed `StoreStatus` value: 'INACTIVE'. |

### `StoreRole`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `MANAGER` | `'MANAGER'` | enum | `—` | Allowed `StoreRole` value: 'MANAGER'. |
| `OWNER` | `'OWNER'` | enum | `—` | Allowed `StoreRole` value: 'OWNER'. |
| `WORKER` | `'WORKER'` | enum | `—` | Allowed `StoreRole` value: 'WORKER'. |

### `StoreUserStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | enum | `—` | Allowed `StoreUserStatus` value: 'ACTIVE'. |
| `INACTIVE` | `'INACTIVE'` | enum | `—` | Allowed `StoreUserStatus` value: 'INACTIVE'. |

### `ShiftStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `CLOSED` | `'CLOSED'` | enum | `—` | Allowed `ShiftStatus` value: 'CLOSED'. |
| `OPEN` | `'OPEN'` | enum | `—` | Allowed `ShiftStatus` value: 'OPEN'. |

### `ShiftSnapshotTrigger`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `AUTO_CLOSE` | `'AUTO_CLOSE'` | enum | `—` | Allowed `ShiftSnapshotTrigger` value: 'AUTO_CLOSE'. |
| `MANUAL` | `'MANUAL'` | enum | `—` | Allowed `ShiftSnapshotTrigger` value: 'MANUAL'. |
| `SCHEDULED` | `'SCHEDULED'` | enum | `—` | Allowed `ShiftSnapshotTrigger` value: 'SCHEDULED'. |
| `SHIFT_CLOSE` | `'SHIFT_CLOSE'` | enum | `—` | Allowed `ShiftSnapshotTrigger` value: 'SHIFT_CLOSE'. |

### `ProductStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | enum | `—` | Allowed `ProductStatus` value: 'ACTIVE'. |
| `DISCONTINUED` | `'DISCONTINUED'` | enum | `—` | Allowed `ProductStatus` value: 'DISCONTINUED'. |
| `DRAFT` | `'DRAFT'` | enum | `—` | Allowed `ProductStatus` value: 'DRAFT'. |
| `INACTIVE` | `'INACTIVE'` | enum | `—` | Allowed `ProductStatus` value: 'INACTIVE'. |

### `InventoryEventType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ADJUSTMENT` | `'ADJUSTMENT'` | enum | `—` | Allowed `InventoryEventType` value: 'ADJUSTMENT'. |
| `RESTOCK` | `'RESTOCK'` | enum | `—` | Allowed `InventoryEventType` value: 'RESTOCK'. |
| `SALE` | `'SALE'` | enum | `—` | Allowed `InventoryEventType` value: 'SALE'. |
| `TRANSFER` | `'TRANSFER'` | enum | `—` | Allowed `InventoryEventType` value: 'TRANSFER'. |
| `VOID` | `'VOID'` | enum | `—` | Allowed `InventoryEventType` value: 'VOID'. |

### `InventoryEventStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `FAILED` | `'FAILED'` | enum | `—` | Allowed `InventoryEventStatus` value: 'FAILED'. |
| `PENDING` | `'PENDING'` | enum | `—` | Allowed `InventoryEventStatus` value: 'PENDING'. |
| `PROCESSED` | `'PROCESSED'` | enum | `—` | Allowed `InventoryEventStatus` value: 'PROCESSED'. |

### `SaleStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `COMPLETED` | `'COMPLETED'` | enum | `—` | Allowed `SaleStatus` value: 'COMPLETED'. |
| `REFUNDED` | `'REFUNDED'` | enum | `—` | Allowed `SaleStatus` value: 'REFUNDED'. |
| `VOIDED` | `'VOIDED'` | enum | `—` | Allowed `SaleStatus` value: 'VOIDED'. |

### `PaymentMethod`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `CARD` | `'CARD'` | enum | `—` | Allowed `PaymentMethod` value: 'CARD'. |
| `CASH` | `'CASH'` | enum | `—` | Allowed `PaymentMethod` value: 'CASH'. |
| `OTHER` | `'OTHER'` | enum | `—` | Allowed `PaymentMethod` value: 'OTHER'. |
| `TRANSFER` | `'TRANSFER'` | enum | `—` | Allowed `PaymentMethod` value: 'TRANSFER'. |

### `PaymentStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `COMPLETED` | `'COMPLETED'` | enum | `—` | Allowed `PaymentStatus` value: 'COMPLETED'. |
| `FAILED` | `'FAILED'` | enum | `—` | Allowed `PaymentStatus` value: 'FAILED'. |
| `REFUNDED` | `'REFUNDED'` | enum | `—` | Allowed `PaymentStatus` value: 'REFUNDED'. |

### `InvoiceStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ISSUED` | `'ISSUED'` | enum | `—` | Allowed `InvoiceStatus` value: 'ISSUED'. |
| `VOID` | `'VOID'` | enum | `—` | Allowed `InvoiceStatus` value: 'VOID'. |

### `PromotionType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `FIXED_AMOUNT` | `'FIXED_AMOUNT'` | enum | `—` | Allowed `PromotionType` value: 'FIXED_AMOUNT'. |
| `PERCENTAGE` | `'PERCENTAGE'` | enum | `—` | Allowed `PromotionType` value: 'PERCENTAGE'. |

### `PromotionStatus`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | enum | `—` | Allowed `PromotionStatus` value: 'ACTIVE'. |
| `EXPIRED` | `'EXPIRED'` | enum | `—` | Allowed `PromotionStatus` value: 'EXPIRED'. |
| `INACTIVE` | `'INACTIVE'` | enum | `—` | Allowed `PromotionStatus` value: 'INACTIVE'. |

### `BarcodeType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `EAN_13` | `'EAN_13'` | enum | `—` | Allowed `BarcodeType` value: 'EAN_13'. |
| `UPC_A` | `'UPC_A'` | enum | `—` | Allowed `BarcodeType` value: 'UPC_A'. |

### `DiscountType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `FIXED_AMOUNT` | `'FIXED_AMOUNT'` | enum | `—` | Allowed `DiscountType` value: 'FIXED_AMOUNT'. |
| `PERCENTAGE` | `'PERCENTAGE'` | enum | `—` | Allowed `DiscountType` value: 'PERCENTAGE'. |

### `InventoryType`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `PER_VARIANT` | `'per_variant'` | enum | `—` | Allowed `InventoryType` value: 'per_variant'. |
| `SHARED` | `'shared'` | enum | `—` | Allowed `InventoryType` value: 'shared'. |

### `InventoryScope`



| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `PRODUCT` | `'product'` | enum | `—` | Allowed `InventoryScope` value: 'product'. |
| `VARIANT` | `'variant'` | enum | `—` | Allowed `InventoryScope` value: 'variant'. |

### `Money`

Non-negative monetary amount with currency.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `amount` | `Decimal` | field | `required` | Monetary amount of the operation. |
| `currency` | `str` | field | `'USD'` | Code of the currency used. |

### `SKU`

Unique variant identifier. Always uppercase, alphanumeric + hyphens, 3–30 chars.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `value` | `str` | field | `required` | Primitive value validated by the value object. |

### `UPC`

Universal Product Code. Accepts UPC-A (12 digits) or EAN-13 (13 digits). barcode_type is auto-detected from length.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `barcode_type` | `BarcodeType` | field | `field(init=False)` | Barcode format. |
| `value` | `str` | field | `required` | Primitive value validated by the value object. |

### `Slug`

URL-safe category identifier. Lowercase alphanumeric + hyphens.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `value` | `str` | field | `required` | Primitive value validated by the value object. |

### `StockLevel`

Current stock state for an inventory item.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `is_low_stock` | `bool` | property | `computed` | Whether quantity is at or below the reorder point. |
| `quantity_on_hand` | `int` | field | `required` | Physical units available; cannot be negative. |
| `reorder_point` | `int` | field | `required` | Unit threshold that triggers a replenishment alert. |

### `SaleTotals`

Immutable sale totals. Invariant: total == subtotal - discount_total + tax_total.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `discount_total` | `Money` | field | `required` | Sum of applied discounts. |
| `subtotal` | `Money` | field | `required` | Amount before discounts and taxes. |
| `tax_total` | `Money` | field | `required` | Sum of applied taxes. |
| `total` | `Money` | field | `required` | Final amount of the operation. |

### `DiscountValue`

Promotion discount — percentage (0–100) or fixed amount (> 0).

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `type` | `DiscountType` | field | `required` | Kind of record or alert. |
| `value` | `Decimal` | field | `required` | Primitive value validated by the value object. |

### `PersonName`

Human name part with basic normalization.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `value` | `str` | field | `required` | Primitive value validated by the value object. |

### `EmailAddress`

Normalized email address.

| Attribute | Type or value | Kind | Initial | Meaning |
| --- | --- | --- | --- | --- |
| `value` | `str` | field | `required` | Primitive value validated by the value object. |
