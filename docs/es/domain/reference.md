# Referencia de modelos de dominio

Campos públicos declarados en los modelos del dominio y sus clases base. Las interfaces de repositorio, DTO y documentos Mongo se documentan por separado.

## `contexts/catalog/domain/brand.py`

### `Brand`

Nota del código fuente: Reference Entity: Brand. Independent of Product aggregate.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `icon_name` | `Optional[str]` | campo | `None` | Nombre del icono mostrado en el catálogo. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `image_url` | `str` | campo | `DEFAULT_IMAGE_URL` | Dirección de la imagen del registro. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `contexts/catalog/domain/category.py`

### `Category`

Nota del código fuente: Reference Entity: Category. Self-referential tree. Independent of Product aggregate.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `icon_name` | `Optional[str]` | campo | `None` | Nombre del icono mostrado en el catálogo. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `image_url` | `str` | campo | `DEFAULT_IMAGE_URL` | Dirección de la imagen del registro. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `parent_id` | `Optional[UUID]` | campo | `None` | Categoría superior de la jerarquía. |
| `slug` | `Slug` | campo | `obligatorio` | Identificador textual estable usado en rutas y búsquedas. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `contexts/catalog/domain/events.py`

### `ProductVariantAddedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `product_id` | `UUID` | campo | `None` | Producto al que pertenece el registro. |
| `sku` | `str` | campo | `''` | Código interno único de la variante. |
| `variant_id` | `UUID` | campo | `None` | Variante a la que pertenece el registro. |

### `ProductDiscontinuedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `product_id` | `UUID` | campo | `None` | Producto al que pertenece el registro. |

## `contexts/catalog/domain/packaging.py`

### `ContainerType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `BAG` | `'bag'` | valor enum | `—` | Valor permitido de `ContainerType`: 'bag'. |
| `BLISTER` | `'blister'` | valor enum | `—` | Valor permitido de `ContainerType`: 'blister'. |
| `BOTTLE` | `'bottle'` | valor enum | `—` | Valor permitido de `ContainerType`: 'bottle'. |
| `BOX` | `'box'` | valor enum | `—` | Valor permitido de `ContainerType`: 'box'. |
| `CAN` | `'can'` | valor enum | `—` | Valor permitido de `ContainerType`: 'can'. |
| `CARTON` | `'carton'` | valor enum | `—` | Valor permitido de `ContainerType`: 'carton'. |
| `CUP` | `'cup'` | valor enum | `—` | Valor permitido de `ContainerType`: 'cup'. |
| `JAR` | `'jar'` | valor enum | `—` | Valor permitido de `ContainerType`: 'jar'. |
| `NONE` | `'none'` | valor enum | `—` | Valor permitido de `ContainerType`: 'none'. |
| `OTHER` | `'other'` | valor enum | `—` | Valor permitido de `ContainerType`: 'other'. |
| `POUCH` | `'pouch'` | valor enum | `—` | Valor permitido de `ContainerType`: 'pouch'. |
| `SACHET` | `'sachet'` | valor enum | `—` | Valor permitido de `ContainerType`: 'sachet'. |
| `TRAY` | `'tray'` | valor enum | `—` | Valor permitido de `ContainerType`: 'tray'. |
| `TUBE` | `'tube'` | valor enum | `—` | Valor permitido de `ContainerType`: 'tube'. |
| `WRAPPER` | `'wrapper'` | valor enum | `—` | Valor permitido de `ContainerType`: 'wrapper'. |

### `Material`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ALUMINUM` | `'aluminum'` | valor enum | `—` | Valor permitido de `Material`: 'aluminum'. |
| `CARDBOARD` | `'cardboard'` | valor enum | `—` | Valor permitido de `Material`: 'cardboard'. |
| `COMPOSITE` | `'composite'` | valor enum | `—` | Valor permitido de `Material`: 'composite'. |
| `FOAM` | `'foam'` | valor enum | `—` | Valor permitido de `Material`: 'foam'. |
| `GLASS` | `'glass'` | valor enum | `—` | Valor permitido de `Material`: 'glass'. |
| `NYLON` | `'nylon'` | valor enum | `—` | Valor permitido de `Material`: 'nylon'. |
| `OTHER` | `'other'` | valor enum | `—` | Valor permitido de `Material`: 'other'. |
| `PAPER` | `'paper'` | valor enum | `—` | Valor permitido de `Material`: 'paper'. |
| `PAPERBOARD` | `'paperboard'` | valor enum | `—` | Valor permitido de `Material`: 'paperboard'. |
| `PLASTIC` | `'plastic'` | valor enum | `—` | Valor permitido de `Material`: 'plastic'. |
| `TIN` | `'tin'` | valor enum | `—` | Valor permitido de `Material`: 'tin'. |

### `SizeUnit`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `G` | `'g'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'g'. |
| `KG` | `'kg'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'kg'. |
| `L` | `'l'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'l'. |
| `LB` | `'lb'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'lb'. |
| `ML` | `'ml'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'ml'. |
| `OZ` | `'oz'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'oz'. |
| `UNITS` | `'units'` | valor enum | `—` | Valor permitido de `SizeUnit`: 'units'. |

### `PackagingSpec`

Nota del código fuente: Immutable value object describing a variant's physical packaging. Equality is structural — two specs with identical fields are equal. Validation fires in __post_init__; construction raises ValueError on violation.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `container_type` | `ContainerType` | campo | `obligatorio` | Tipo de recipiente usado para empacar la variante. |
| `material` | `Material` | campo | `obligatorio` | Material del recipiente o empaque. |
| `pack_quantity` | `int` | campo | `1` | Cantidad de unidades contenidas en el paquete. |
| `size_unit` | `SizeUnit` | campo | `obligatorio` | Unidad de medida del tamaño. |
| `size_value` | `Decimal` | campo | `obligatorio` | Magnitud numérica del tamaño. |

## `contexts/catalog/domain/product.py`

### `ProductVariant`

Nota del código fuente: Entity: ProductVariant — part of the Product aggregate. Must only be mutated through Product methods. BR-CA-01: price must be > 0. cost, safety_stock, reorder_point live here because each variant is a distinct sellable SKU.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `cost` | `Decimal` | campo | `Decimal('0')` | Costo de adquisición o producción. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `icon_name` | `Optional[str]` | campo | `None` | Nombre del icono mostrado en el catálogo. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `image_url` | `str` | campo | `DEFAULT_IMAGE_URL` | Dirección de la imagen del registro. |
| `is_active` | `bool` | campo | `True` | Indica si el registro puede usarse. |
| `name` | `str` | campo | `''` | Nombre visible del registro. |
| `packaging` | `PackagingSpec \| None` | campo | `None` | Descripción del empaque de la variante. |
| `price` | `Money` | campo | `obligatorio` | Precio de venta de la variante. |
| `product_id` | `UUID` | campo | `obligatorio` | Producto al que pertenece el registro. |
| `reorder_point` | `int` | campo | `0` | Umbral de unidades que activa una alerta de reposición. |
| `safety_stock` | `int` | campo | `0` | Reserva mínima deseada de unidades. |
| `sku` | `SKU` | campo | `obligatorio` | Código interno único de la variante. |
| `units_per_pack` | `int` | campo | `1` | Unidades base consumidas por una variante vendida. |
| `upc` | `Optional[UPC]` | campo | `None` | Código de barras del producto o variante. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `weight_kg` | `Optional[float]` | campo | `None` | Peso en kilogramos. |

### `Product`

Nota del código fuente: Aggregate Root: Product. BR-CA-02: SKU unique per store (enforced at repo level + here within product). BR-CA-03: activate requires at least one active variant. BR-CA-04: never delete if sold — use discontinue().  Product is a catalog container (e.g., "Coca Cola"). The sellable unit is ProductVariant, which carries price, cost, safety_stock, and reorder_point per SKU. Current stock level is an inventory concern and lives in the InventoryItem aggregate.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `base_unit_label` | `Optional[str]` | campo | `None` | Nombre de la unidad base del inventario compartido. |
| `brand_id` | `Optional[UUID]` | campo | `None` | Marca asociada al producto. |
| `category_id` | `UUID` | campo | `obligatorio` | Categoría principal asociada al producto. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `inventory_type` | `InventoryType` | campo | `InventoryType.PER_VARIANT` | Indica si las variantes comparten inventario o tienen existencias propias. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `status` | `ProductStatus` | campo | `ProductStatus.DRAFT` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `variants` | `list[ProductVariant]` | campo | `calculado` | Variantes que pertenecen al producto. |

## `contexts/customer/domain/customer.py`

### `CreditTransactionType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `CHARGE` | `'CHARGE'` | valor enum | `—` | Valor permitido de `CreditTransactionType`: 'CHARGE'. |
| `PAYMENT` | `'PAYMENT'` | valor enum | `—` | Valor permitido de `CreditTransactionType`: 'PAYMENT'. |

### `CreditTransactionSource`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `PAYMENT` | `'PAYMENT'` | valor enum | `—` | Valor permitido de `CreditTransactionSource`: 'PAYMENT'. |
| `VOID_COMPENSATION` | `'VOID_COMPENSATION'` | valor enum | `—` | Valor permitido de `CreditTransactionSource`: 'VOID_COMPENSATION'. |

### `Customer`

Nota del código fuente: Aggregate Root: Customer. Store-scoped customer profile.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `email` | `Optional[str]` | campo | `None` | Correo electrónico de contacto. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `is_active` | `bool` | campo | `True` | Indica si el registro puede usarse. |
| `is_blocked` | `bool` | campo | `False` | Indica si el cliente está bloqueado. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `notes` | `str` | campo | `''` | Notas libres registradas por el usuario. |
| `phone` | `Optional[str]` | campo | `None` | Número telefónico de contacto. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `CustomerAccount`

Nota del código fuente: Aggregate Root: CustomerAccount. One per customer per store. Created lazily on first credit sale. BR-CU-04: balance_owed can never go below 0.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `balance_owed` | `Decimal` | campo | `Decimal('0')` | Saldo pendiente de pago del cliente. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `customer_id` | `UUID` | campo | `obligatorio` | Cliente asociado a la operación. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `CreditTransaction`

Nota del código fuente: Append-only record of a CHARGE or PAYMENT on a CustomerAccount. Not an aggregate — never mutated after creation.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `amount` | `Decimal` | campo | `obligatorio` | Importe monetario de la operación. |
| `customer_id` | `UUID` | campo | `obligatorio` | Cliente asociado a la operación. |
| `id` | `UUID \| None` | campo | `None` | Identificador único de la entidad. |
| `notes` | `str` | campo | `''` | Notas libres registradas por el usuario. |
| `payment_method` | `Optional[PaymentMethod]` | campo | `None` | Método elegido para pagar la venta. |
| `recorded_at` | `datetime \| None` | campo | `None` | Fecha en que se registró la operación. |
| `sale_id` | `Optional[UUID]` | campo | `None` | Venta asociada al registro. |
| `shift_id` | `Optional[UUID]` | campo | `None` | Turno asociado al registro. |
| `source` | `CreditTransactionSource` | campo | `CreditTransactionSource.PAYMENT` | Origen del evento o movimiento. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `transaction_type` | `CreditTransactionType` | campo | `obligatorio` | Tipo de movimiento de crédito del cliente. |

## `contexts/customer/domain/events.py`

### `CustomerCreatedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

### `CustomerUpdatedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |

### `CustomerBlockedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

### `CustomerUnblockedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

### `CustomerAccountChargedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `sale_id` | `UUID` | campo | `None` | Venta asociada al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

### `CustomerDebtPaidEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `customer_id` | `UUID` | campo | `None` | Cliente asociado a la operación. |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

## `contexts/expense/domain/events.py`

### `ExpenseRecordedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `expense_id` | `UUID` | campo | `None` | Gasto que originó el evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `shift_id` | `UUID` | campo | `None` | Turno asociado al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

## `contexts/expense/domain/expense.py`

### `ExpenseCategory`

Nota del código fuente: Reference Entity: ExpenseCategory. Store-scoped, owner-managed.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `is_system` | `bool` | campo | `False` | Indica si el registro fue creado por el sistema. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `Expense`

Nota del código fuente: Aggregate Root: Expense. BR-EX-01: must belong to an open shift (enforced in use case). BR-EX-04: can carry multiple categories.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `amount` | `Money` | campo | `obligatorio` | Importe monetario de la operación. |
| `category_ids` | `list[UUID]` | campo | `None` | Categorías asignadas al registro. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `''` | Explicación visible para el usuario. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `payment_method` | `PaymentMethod` | campo | `PaymentMethod.CASH` | Método elegido para pagar la venta. |
| `recorded_at` | `datetime \| None` | campo | `None` | Fecha en que se registró la operación. |
| `recorded_by_profile_id` | `UUID` | campo | `obligatorio` | Perfil del usuario que registró la operación. |
| `shift_id` | `UUID` | campo | `obligatorio` | Turno asociado al registro. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `contexts/identity/domain/user_profile.py`

### `AppearanceSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `accent_color` | `str` | campo | `'blue'` | Color de acento elegido para la interfaz. |
| `compact_mode` | `bool` | campo | `False` | Activa una distribución visual más compacta. |
| `font_size` | `int` | campo | `16` | Tamaño base de letra en píxeles. |
| `theme` | `str` | campo | `'light'` | Tema visual claro u oscuro. |

### `ExportationSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `default_format` | `str` | campo | `'csv'` | Formato preferido para exportar datos. |
| `include_headers` | `bool` | campo | `True` | Incluye encabezados en archivos exportados. |
| `include_metadata` | `bool` | campo | `True` | Incluye metadatos en archivos exportados. |

### `ExplorationSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `bucket_minutes` | `int` | campo | `30` | Duración en minutos de cada intervalo de la gráfica. |
| `default_view` | `str` | campo | `'grid'` | Presentación preferida del catálogo. |
| `page_size` | `int` | campo | `25` | Número preferido de resultados por página. |
| `show_inactive_items` | `bool` | campo | `False` | Incluye registros inactivos en búsquedas. |

### `GeneralSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `currency` | `str` | campo | `'MXN'` | Código de la moneda utilizada. |
| `language` | `str` | campo | `'es'` | Idioma preferido del usuario. |
| `timezone` | `str` | campo | `'UTC'` | Zona horaria usada para horarios e informes. |
| `worker_gate_refresh_interval_seconds` | `int` | campo | `10` | Segundos entre consultas de disponibilidad del turno. |

### `ConfirmationPreferences`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `cart_remove_item` | `bool` | campo | `False` | Permiso para omitir la confirmación al quitar un artículo. |
| `close_shift` | `bool` | campo | `False` | Permiso para omitir la confirmación de cierre de turno. |
| `delete_product` | `bool` | campo | `False` | Permiso para omitir la confirmación al descontinuar. |
| `open_shift` | `bool` | campo | `False` | Permiso para omitir la confirmación de apertura. |
| `stock_update` | `bool` | campo | `False` | Permiso para omitir la confirmación de ajuste de stock. |
| `update_product` | `bool` | campo | `False` | Permiso para omitir confirmación al editar productos. |

### `InteractionSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `confirmation_preferences` | `ConfirmationPreferences` | campo | `generado` | Preferencias para pedir confirmación antes de acciones. |

### `TutorialState`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `completed` | `bool` | campo | `False` | Indica si terminó el tutorial o proceso. |
| `completed_at` | `str \| None` | campo | `None` | Fecha en que terminó el proceso. |
| `skipped` | `bool` | campo | `False` | Indica si se omitió el paso o tutorial. |

### `OnboardingSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `catalog_management` | `TutorialState` | campo | `generado` | Permiso para gestionar el catálogo. |
| `create_sale` | `TutorialState` | campo | `generado` | Permiso para registrar ventas. |
| `getting_started` | `TutorialState` | campo | `generado` | Estado del tutorial inicial. |
| `shift_management` | `TutorialState` | campo | `generado` | Permiso para administrar turnos. |
| `stock_replenishment` | `TutorialState` | campo | `generado` | Permiso para reabastecer inventario. |

### `UserProfileSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `appearance` | `AppearanceSettings` | campo | `generado` | Preferencias visuales del perfil. |
| `exploration` | `ExplorationSettings` | campo | `generado` | Preferencias de navegación y búsqueda. |
| `exportation` | `ExportationSettings` | campo | `generado` | Preferencias para exportar datos. |
| `general` | `GeneralSettings` | campo | `generado` | Preferencias generales de idioma, moneda y zona horaria. |
| `interaction` | `InteractionSettings` | campo | `generado` | Preferencias de interacción y confirmación. |
| `onboarding` | `OnboardingSettings` | campo | `generado` | Estado de los tutoriales de incorporación. |

### `UserProfile`

Nota del código fuente: Aggregate Root: UserProfile. Links LolyPos to the external Xolo auth system. Owns POS-specific data: settings and the user's platform role (owner / manager / worker). Identity (password, JWT) lives in Xolo; role is a local POS concern.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `email` | `str` | calculado | `calculado` | Correo electrónico de contacto. |
| `external_user_id` | `str` | campo | `obligatorio` | Identificador del usuario en Xolo. |
| `first_name` | `str` | calculado | `calculado` | Nombre de pila de la persona. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `last_name` | `str` | calculado | `calculado` | Apellido de la persona. |
| `role` | `StoreRole` | campo | `StoreRole.WORKER` | Rol que define los permisos en la tienda. |
| `settings` | `UserProfileSettings` | campo | `None` | Configuración completa del perfil o tienda. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `username` | `str` | campo | `obligatorio` | Nombre de acceso del usuario. |

## `contexts/inventory/domain/events.py`

### `LowStockAlertEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `inventory_scope` | `InventoryScope` | campo | `None` | Indica si el inventario pertenece a un producto o a una variante. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `qty_on_hand` | `int` | campo | `0` | Unidades disponibles después del cambio. |
| `reorder_point` | `int` | campo | `0` | Umbral de unidades que activa una alerta de reposición. |
| `scope_id` | `UUID` | campo | `None` | Identificador del producto o variante del inventario. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

### `InventoryEventProcessedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `inv_event_id` | `UUID` | campo | `None` | Evento de inventario que produjo el resultado. |
| `inventory_scope` | `InventoryScope` | campo | `None` | Indica si el inventario pertenece a un producto o a una variante. |
| `new_qty` | `int` | campo | `0` | Nueva cantidad disponible después del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `scope_id` | `UUID` | campo | `None` | Identificador del producto o variante del inventario. |

## `contexts/inventory/domain/inventory_event.py`

### `InventoryEvent`

Nota del código fuente: Immutable audit log entity for all stock changes. BR-IN-02: every stock change must produce one of these. Processed asynchronously by a background job.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `event_type` | `InventoryEventType` | campo | `obligatorio` | Tipo de movimiento de inventario. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `inventory_scope` | `InventoryScope` | campo | `obligatorio` | Indica si el inventario pertenece a un producto o a una variante. |
| `processed_at` | `Optional[datetime]` | campo | `None` | Fecha en que se procesó el movimiento. |
| `quantity_delta` | `int` | campo | `obligatorio` | Cambio de unidades que aplica el evento al inventario. |
| `reference_id` | `Optional[str]` | campo | `None` | Identificador del registro relacionado. |
| `reference_type` | `Optional[str]` | campo | `None` | Tipo del registro relacionado. |
| `scope_id` | `UUID` | campo | `obligatorio` | Identificador del producto o variante del inventario. |
| `status` | `InventoryEventStatus` | campo | `InventoryEventStatus.PENDING` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `contexts/inventory/domain/inventory_item.py`

### `InventorySnapshot`

Nota del código fuente: Immutable stock snapshot written on shift close or manual trigger.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `inventory_scope` | `InventoryScope` | campo | `obligatorio` | Indica si el inventario pertenece a un producto o a una variante. |
| `quantity_on_hand` | `int` | campo | `obligatorio` | Unidades físicas disponibles; nunca puede ser negativa. |
| `scope_id` | `UUID` | campo | `obligatorio` | Identificador del producto o variante del inventario. |
| `snapshot_at` | `value` | campo | `calculado` | Fecha en que se tomó la captura de inventario. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `triggered_by` | `ShiftSnapshotTrigger` | campo | `obligatorio` | Origen que solicitó la captura de inventario. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `InventoryItem`

Nota del código fuente: Aggregate Root: InventoryItem. BR-IN-01: quantity_on_hand must never go below zero. BR-IN-03: only the background processor updates via apply_event(). Keyed by (inventory_scope, scope_id, store_id) — scope_id is a variant_id or product_id.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `inventory_scope` | `InventoryScope` | campo | `obligatorio` | Indica si el inventario pertenece a un producto o a una variante. |
| `scope_id` | `UUID` | campo | `obligatorio` | Identificador del producto o variante del inventario. |
| `stock` | `StockLevel` | campo | `None` | Cantidad disponible y punto de reorden agrupados. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `contexts/notification/domain/models.py`

### `NotificationImportance`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `CRITICAL` | `'critical'` | valor enum | `—` | Valor permitido de `NotificationImportance`: 'critical'. |
| `INFO` | `'info'` | valor enum | `—` | Valor permitido de `NotificationImportance`: 'info'. |
| `WARNING` | `'warning'` | valor enum | `—` | Valor permitido de `NotificationImportance`: 'warning'. |

### `NotificationType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `INVENTORY_OUT_OF_STOCK` | `'inventory.out_of_stock'` | valor enum | `—` | Valor permitido de `NotificationType`: 'inventory.out_of_stock'. |
| `INVENTORY_REORDER_POINT_REACHED` | `'inventory.reorder_point_reached'` | valor enum | `—` | Valor permitido de `NotificationType`: 'inventory.reorder_point_reached'. |
| `SYSTEM_ANNOUNCEMENT` | `'system.announcement'` | valor enum | `—` | Valor permitido de `NotificationType`: 'system.announcement'. |

### `NotificationSource`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `context` | `str` | campo | `obligatorio` | Contexto de dominio que originó la notificación. |
| `event_id` | `str` | campo | `obligatorio` | Identificador único del evento. |
| `resource_id` | `str` | campo | `obligatorio` | Identificador del recurso que originó el evento. |
| `resource_type` | `str` | campo | `obligatorio` | Tipo del recurso que originó el evento. |

### `NotificationDestination`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `action_label` | `str \| None` | campo | `None` | Texto del enlace que abre la acción sugerida. |
| `params` | `dict[str, str]` | campo | `obligatorio` | Identificadores necesarios para construir la ruta interna. |
| `route` | `str` | campo | `obligatorio` | Nombre de la ruta interna de destino. |

### `Notification`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | campo | `generado` | Fecha de creación en UTC. |
| `description` | `str` | campo | `obligatorio` | Explicación visible para el usuario. |
| `destination` | `NotificationDestination \| None` | campo | `None` | Ruta opcional para atender el aviso. |
| `id` | `UUID` | campo | `generado` | Identificador único de la entidad. |
| `importance` | `NotificationImportance` | campo | `obligatorio` | Nivel de prioridad visual del aviso. |
| `metadata` | `dict[str, Any]` | campo | `generado` | Datos adicionales estructurados del aviso. |
| `resolved_at` | `datetime \| None` | campo | `None` | Fecha en que dejó de existir la condición de alerta. |
| `source` | `NotificationSource` | campo | `obligatorio` | Origen del evento o movimiento. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `title` | `str` | campo | `obligatorio` | Título breve visible para el usuario. |
| `type` | `NotificationType` | campo | `obligatorio` | Clase de registro o aviso. |

### `NotificationRecipient`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `delivered_at` | `datetime` | campo | `generado` | Fecha en que el aviso llegó a la bandeja. |
| `notification_id` | `UUID` | campo | `obligatorio` | Notificación vinculada al destinatario. |
| `read_at` | `datetime \| None` | campo | `None` | Fecha en que el destinatario marcó el aviso como leído. |
| `seen_at` | `datetime \| None` | campo | `None` | Fecha en que el destinatario abrió la bandeja. |
| `user_id` | `UUID` | campo | `obligatorio` | Usuario destinatario o responsable. |

## `contexts/promotion/domain/promotion.py`

### `Promotion`

Nota del código fuente: Aggregate Root: Promotion. BR-PD-01: only valid if status=active and within date range. BR-PD-02: subtotal >= min_sale_amount. BR-PD-03: max_uses_total cap. BR-PD-04: discount cannot exceed subtotal.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `code` | `str` | campo | `obligatorio` | Código identificador que puede ingresar el usuario. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `discount` | `DiscountValue` | campo | `obligatorio` | Descuento aplicado a la línea o promoción. |
| `end_date` | `Optional[date]` | campo | `None` | Última fecha de vigencia. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `max_uses_total` | `Optional[int]` | campo | `None` | Número máximo de usos permitidos de la promoción. |
| `min_sale_amount` | `Optional[Money]` | campo | `None` | Importe mínimo de venta requerido por la promoción. |
| `start_date` | `date` | campo | `obligatorio` | Primera fecha de vigencia. |
| `status` | `PromotionStatus` | campo | `PromotionStatus.ACTIVE` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `used_count` | `int` | campo | `calculado` | Número de veces que se usó la promoción. |

## `contexts/sale/domain/events.py`

### `SaleCompletedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `sale_id` | `UUID` | campo | `None` | Venta asociada al registro. |
| `shift_id` | `UUID` | campo | `None` | Turno asociado al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |
| `total` | `Decimal` | campo | `Decimal('0')` | Importe final de la operación. |

### `SaleVoidedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `sale_id` | `UUID` | campo | `None` | Venta asociada al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |

## `contexts/sale/domain/sale.py`

### `SaleItem`

Nota del código fuente: Entity: SaleItem — embedded inside the Sale aggregate. BR-SA-02: unit_price locked at time of sale — immutable.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `cost_price` | `Money` | campo | `None` | Costo unitario usado para calcular el margen. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `inventory_scope` | `InventoryScope` | campo | `InventoryScope.VARIANT` | Indica si el inventario pertenece a un producto o a una variante. |
| `inventory_scope_id` | `UUID \| None` | campo | `None` | Producto o variante que posee el inventario. |
| `quantity` | `int` | campo | `obligatorio` | Número de unidades de la línea. |
| `sale_id` | `UUID` | campo | `obligatorio` | Venta asociada al registro. |
| `sku` | `str` | campo | `obligatorio` | Código interno único de la variante. |
| `total_price` | `Money` | calculado | `calculado` | Importe final de la línea después de cálculos. |
| `unit_price` | `Money` | campo | `obligatorio` | Precio de venta por unidad de línea. |
| `units_per_pack` | `int` | campo | `1` | Unidades base consumidas por una variante vendida. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `variant_id` | `UUID` | campo | `obligatorio` | Variante a la que pertenece el registro. |

### `Payment`

Nota del código fuente: Entity: Payment — within the Sale aggregate boundary. BR-PI-01: amount must equal Sale.total.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `amount` | `Money` | campo | `obligatorio` | Importe monetario de la operación. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `method` | `PaymentMethod` | campo | `obligatorio` | Método utilizado para realizar el pago. |
| `reference` | `Optional[str]` | campo | `None` | Referencia externa o texto de conciliación. |
| `sale_id` | `UUID` | campo | `obligatorio` | Venta asociada al registro. |
| `status` | `PaymentStatus` | campo | `PaymentStatus.COMPLETED` | Estado actual del ciclo de vida. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `Invoice`

Nota del código fuente: Entity: Invoice — 1-to-1 with Sale. BR-PI-02: auto-generated when a sale completes. BR-PI-03: immutable once issued; voids produce a new void invoice.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `invoice_number` | `str` | campo | `obligatorio` | Número legible y único de la factura. |
| `issued_at` | `datetime \| None` | campo | `None` | Fecha de emisión de la factura. |
| `sale_id` | `UUID` | campo | `obligatorio` | Venta asociada al registro. |
| `status` | `InvoiceStatus` | campo | `InvoiceStatus.ISSUED` | Estado actual del ciclo de vida. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `Sale`

Nota del código fuente: Aggregate Root: Sale. BR-SA-01: must belong to an open shift (enforced in use case). BR-SA-03: total = subtotal - discount_total + tax_total (enforced by SaleTotals). BR-SA-06: max one promotion per sale. BR-CU-01: customer_id must belong to the same store (enforced in use case).

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `customer_id` | `Optional[UUID]` | campo | `None` | Cliente asociado a la operación. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `invoice` | `Optional[Invoice]` | campo | `None` | Factura vinculada con la venta. |
| `items` | `list[SaleItem]` | campo | `None` | Líneas que componen la venta o colección. |
| `payment` | `Optional[Payment]` | campo | `None` | Pago asociado a la venta. |
| `promotion_id` | `Optional[UUID]` | campo | `None` | Promoción aplicada al registro. |
| `shift_id` | `UUID` | campo | `obligatorio` | Turno asociado al registro. |
| `status` | `SaleStatus` | campo | `SaleStatus.COMPLETED` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `totals` | `SaleTotals` | campo | `obligatorio` | Desglose de subtotal, descuentos, impuestos y total. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `voided_by_profile_id` | `Optional[UUID]` | campo | `None` | Perfil del usuario que anuló la venta. |
| `worker_profile_id` | `UUID` | campo | `obligatorio` | Perfil del trabajador asignado. |

## `contexts/shift/domain/events.py`

### `ShiftClosedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `shift_id` | `UUID` | campo | `None` | Turno asociado al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |
| `user_profile_id` | `UUID` | campo | `None` | Perfil local del usuario asociado. |

### `ShiftAutoClosedEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | heredado | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | heredado | `generado` | Fecha en que ocurrió el evento. |
| `shift_id` | `UUID` | campo | `None` | Turno asociado al registro. |
| `store_id` | `UUID` | campo | `None` | Tienda a la que pertenece el registro. |
| `user_profile_id` | `UUID` | campo | `None` | Perfil local del usuario asociado. |

## `contexts/shift/domain/shift.py`

### `ShiftSnapshot`

Nota del código fuente: Immutable summary written on shift close. BR-SH-04.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `shift_id` | `UUID` | campo | `obligatorio` | Turno asociado al registro. |
| `snapshot_at` | `Optional[datetime]` | campo | `None` | Fecha en que se tomó la captura de inventario. |
| `total_cash` | `Money` | campo | `obligatorio` | Efectivo total calculado para el turno. |
| `total_expenses` | `Optional[Money]` | campo | `None` | Suma de gastos del turno. |
| `total_sales` | `Money` | campo | `obligatorio` | Suma de ventas del turno. |
| `total_transactions` | `int` | campo | `obligatorio` | Número de operaciones del turno. |
| `triggered_by` | `ShiftSnapshotTrigger` | campo | `obligatorio` | Origen que solicitó la captura de inventario. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `Shift`

Nota del código fuente: Aggregate Root: Shift. BR-SH-01: Only one shift per worker per store can be open at a time (enforced at use-case level). BR-SH-05: closingCashAmount must be set before closing.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `closed_by_system` | `bool` | campo | `False` | Indica si el sistema cerró el turno automáticamente. |
| `closed_by_user_profile_id` | `Optional[UUID]` | campo | `None` | Perfil del usuario que cerró el turno. |
| `closing_cash` | `Optional[Money]` | campo | `None` | Efectivo contado al cerrar el turno. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `ended_at` | `Optional[datetime]` | campo | `None` | Fecha y hora reales de finalización. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `opening_cash` | `Money` | campo | `obligatorio` | Efectivo contado al abrir el turno. |
| `schedule_entry_id` | `Optional[UUID]` | campo | `None` | Entrada del horario asignada al turno. |
| `started_at` | `datetime` | campo | `None` | Fecha y hora reales de inicio. |
| `status` | `ShiftStatus` | campo | `ShiftStatus.OPEN` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `user_profile_id` | `UUID` | campo | `obligatorio` | Perfil local del usuario asociado. |

## `contexts/store/domain/store.py`

### `TaxConfig`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `is_enabled` | `bool` | campo | `False` | Indica si la opción está habilitada. |
| `is_inclusive` | `bool` | campo | `False` | Indica si el impuesto ya está incluido en el precio. |
| `name` | `str` | campo | `''` | Nombre visible del registro. |
| `rate` | `Decimal` | campo | `Decimal('0')` | Tasa aplicada al cálculo. |

### `ShiftSettings`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `enforce_open_window` | `bool` | campo | `False` | Exige abrir el turno dentro de la ventana programada. |
| `enforce_overdue` | `bool` | campo | `False` | Activa el control de turnos atrasados. |
| `manager_open_window_minutes` | `int` | campo | `30` | Minutos de tolerancia para apertura por un gerente. |
| `manager_overdue_window_minutes` | `int` | campo | `30` | Minutos de tolerancia para un gerente con turno atrasado. |
| `require_assignment_to_open` | `bool` | campo | `False` | Exige asignación de personal para abrir un turno. |
| `worker_open_window_minutes` | `int` | campo | `5` | Minutos de tolerancia para apertura por un trabajador. |
| `worker_overdue_window_minutes` | `int` | campo | `5` | Minutos de tolerancia para un trabajador con turno atrasado. |

### `ShiftScheduleEntry`

Nota del código fuente: A named shift window for a store on a specific day of the week. BR-SC-01: no overlaps.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `day_of_week` | `int` | campo | `obligatorio` | Día semanal de la programación del turno. |
| `end_time` | `Time` | campo | `obligatorio` | Hora de cierre de la ventana programada. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `label` | `str` | campo | `''` | Texto breve visible para la opción. |
| `start_time` | `Time` | campo | `obligatorio` | Hora de apertura de la ventana programada. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

### `StoreUser`

Nota del código fuente: Entity: StoreUser — lives inside the Store aggregate. Role is the POS-local role; identity lives in Xolo.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `abac_policy_id` | `str \| None` | campo | `None` | Identificador de la política de permisos de Xolo. |
| `assigned_at` | `datetime` | campo | `None` | Fecha de asignación a la tienda. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `first_name` | `str` | campo | `''` | Nombre de pila de la persona. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `is_active` | `bool` | calculado | `calculado` | Indica si el registro puede usarse. |
| `last_name` | `str` | campo | `''` | Apellido de la persona. |
| `role` | `StoreRole` | campo | `obligatorio` | Rol que define los permisos en la tienda. |
| `status` | `StoreUserStatus` | campo | `StoreUserStatus.ACTIVE` | Estado actual del ciclo de vida. |
| `store_id` | `UUID` | campo | `obligatorio` | Tienda a la que pertenece el registro. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `user_profile_id` | `UUID` | campo | `obligatorio` | Perfil local del usuario asociado. |
| `username` | `str` | campo | `obligatorio` | Nombre de acceso del usuario. |

### `Store`

Nota del código fuente: Aggregate Root: Store. BR-US-02: Each store must have exactly one owner.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `address` | `str` | campo | `obligatorio` | Dirección física o de contacto. |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `name` | `str` | campo | `obligatorio` | Nombre visible del registro. |
| `phone` | `str \| None` | campo | `None` | Número telefónico de contacto. |
| `shift_settings` | `ShiftSettings` | campo | `None` | Reglas de apertura y cierre de turnos. |
| `status` | `StoreStatus` | campo | `StoreStatus.ACTIVE` | Estado actual del ciclo de vida. |
| `tax_config` | `TaxConfig` | campo | `None` | Tasa y reglas de cálculo de impuestos de la tienda. |
| `timezone` | `str` | campo | `'America/Mexico_City'` | Zona horaria usada para horarios e informes. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |
| `users` | `list[StoreUser]` | campo | `calculado` | Personal asignado a la tienda. |

## `shared/domain/base/aggregate.py`

### `AggregateRoot`

Nota del código fuente: Base for all Aggregate Roots. Holds pending domain events.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | heredado | `generado` | Fecha de creación en UTC. |
| `id` | `UUID` | heredado | `generado` | Identificador único de la entidad. |
| `updated_at` | `datetime` | heredado | `generado` | Fecha de la última modificación en UTC. |

## `shared/domain/base/domain_event.py`

### `DomainEvent`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `event_id` | `UUID` | campo | `generado` | Identificador único del evento. |
| `occurred_at` | `datetime` | campo | `generado` | Fecha en que ocurrió el evento. |

## `shared/domain/base/entity.py`

### `Entity`

Nota del código fuente: Base for all Entities. Identity by id; timestamps updated on mutation.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `created_at` | `datetime` | campo | `None` | Fecha de creación en UTC. |
| `id` | `UUID` | campo | `None` | Identificador único de la entidad. |
| `updated_at` | `datetime` | campo | `None` | Fecha de la última modificación en UTC. |

## `shared/domain/base/value_object.py`

### `ValueObject`

Nota del código fuente: Base for all value objects. Frozen dataclass — equality by value, immutable.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |

## `shared/domain/value_objects.py`

### `StoreStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | valor enum | `—` | Valor permitido de `StoreStatus`: 'ACTIVE'. |
| `INACTIVE` | `'INACTIVE'` | valor enum | `—` | Valor permitido de `StoreStatus`: 'INACTIVE'. |

### `StoreRole`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `MANAGER` | `'MANAGER'` | valor enum | `—` | Valor permitido de `StoreRole`: 'MANAGER'. |
| `OWNER` | `'OWNER'` | valor enum | `—` | Valor permitido de `StoreRole`: 'OWNER'. |
| `WORKER` | `'WORKER'` | valor enum | `—` | Valor permitido de `StoreRole`: 'WORKER'. |

### `StoreUserStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | valor enum | `—` | Valor permitido de `StoreUserStatus`: 'ACTIVE'. |
| `INACTIVE` | `'INACTIVE'` | valor enum | `—` | Valor permitido de `StoreUserStatus`: 'INACTIVE'. |

### `ShiftStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `CLOSED` | `'CLOSED'` | valor enum | `—` | Valor permitido de `ShiftStatus`: 'CLOSED'. |
| `OPEN` | `'OPEN'` | valor enum | `—` | Valor permitido de `ShiftStatus`: 'OPEN'. |

### `ShiftSnapshotTrigger`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `AUTO_CLOSE` | `'AUTO_CLOSE'` | valor enum | `—` | Valor permitido de `ShiftSnapshotTrigger`: 'AUTO_CLOSE'. |
| `MANUAL` | `'MANUAL'` | valor enum | `—` | Valor permitido de `ShiftSnapshotTrigger`: 'MANUAL'. |
| `SCHEDULED` | `'SCHEDULED'` | valor enum | `—` | Valor permitido de `ShiftSnapshotTrigger`: 'SCHEDULED'. |
| `SHIFT_CLOSE` | `'SHIFT_CLOSE'` | valor enum | `—` | Valor permitido de `ShiftSnapshotTrigger`: 'SHIFT_CLOSE'. |

### `ProductStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | valor enum | `—` | Valor permitido de `ProductStatus`: 'ACTIVE'. |
| `DISCONTINUED` | `'DISCONTINUED'` | valor enum | `—` | Valor permitido de `ProductStatus`: 'DISCONTINUED'. |
| `DRAFT` | `'DRAFT'` | valor enum | `—` | Valor permitido de `ProductStatus`: 'DRAFT'. |
| `INACTIVE` | `'INACTIVE'` | valor enum | `—` | Valor permitido de `ProductStatus`: 'INACTIVE'. |

### `InventoryEventType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ADJUSTMENT` | `'ADJUSTMENT'` | valor enum | `—` | Valor permitido de `InventoryEventType`: 'ADJUSTMENT'. |
| `RESTOCK` | `'RESTOCK'` | valor enum | `—` | Valor permitido de `InventoryEventType`: 'RESTOCK'. |
| `SALE` | `'SALE'` | valor enum | `—` | Valor permitido de `InventoryEventType`: 'SALE'. |
| `TRANSFER` | `'TRANSFER'` | valor enum | `—` | Valor permitido de `InventoryEventType`: 'TRANSFER'. |
| `VOID` | `'VOID'` | valor enum | `—` | Valor permitido de `InventoryEventType`: 'VOID'. |

### `InventoryEventStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `FAILED` | `'FAILED'` | valor enum | `—` | Valor permitido de `InventoryEventStatus`: 'FAILED'. |
| `PENDING` | `'PENDING'` | valor enum | `—` | Valor permitido de `InventoryEventStatus`: 'PENDING'. |
| `PROCESSED` | `'PROCESSED'` | valor enum | `—` | Valor permitido de `InventoryEventStatus`: 'PROCESSED'. |

### `SaleStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `COMPLETED` | `'COMPLETED'` | valor enum | `—` | Valor permitido de `SaleStatus`: 'COMPLETED'. |
| `REFUNDED` | `'REFUNDED'` | valor enum | `—` | Valor permitido de `SaleStatus`: 'REFUNDED'. |
| `VOIDED` | `'VOIDED'` | valor enum | `—` | Valor permitido de `SaleStatus`: 'VOIDED'. |

### `PaymentMethod`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `CARD` | `'CARD'` | valor enum | `—` | Valor permitido de `PaymentMethod`: 'CARD'. |
| `CASH` | `'CASH'` | valor enum | `—` | Valor permitido de `PaymentMethod`: 'CASH'. |
| `OTHER` | `'OTHER'` | valor enum | `—` | Valor permitido de `PaymentMethod`: 'OTHER'. |
| `TRANSFER` | `'TRANSFER'` | valor enum | `—` | Valor permitido de `PaymentMethod`: 'TRANSFER'. |

### `PaymentStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `COMPLETED` | `'COMPLETED'` | valor enum | `—` | Valor permitido de `PaymentStatus`: 'COMPLETED'. |
| `FAILED` | `'FAILED'` | valor enum | `—` | Valor permitido de `PaymentStatus`: 'FAILED'. |
| `REFUNDED` | `'REFUNDED'` | valor enum | `—` | Valor permitido de `PaymentStatus`: 'REFUNDED'. |

### `InvoiceStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ISSUED` | `'ISSUED'` | valor enum | `—` | Valor permitido de `InvoiceStatus`: 'ISSUED'. |
| `VOID` | `'VOID'` | valor enum | `—` | Valor permitido de `InvoiceStatus`: 'VOID'. |

### `PromotionType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `FIXED_AMOUNT` | `'FIXED_AMOUNT'` | valor enum | `—` | Valor permitido de `PromotionType`: 'FIXED_AMOUNT'. |
| `PERCENTAGE` | `'PERCENTAGE'` | valor enum | `—` | Valor permitido de `PromotionType`: 'PERCENTAGE'. |

### `PromotionStatus`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `ACTIVE` | `'ACTIVE'` | valor enum | `—` | Valor permitido de `PromotionStatus`: 'ACTIVE'. |
| `EXPIRED` | `'EXPIRED'` | valor enum | `—` | Valor permitido de `PromotionStatus`: 'EXPIRED'. |
| `INACTIVE` | `'INACTIVE'` | valor enum | `—` | Valor permitido de `PromotionStatus`: 'INACTIVE'. |

### `BarcodeType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `EAN_13` | `'EAN_13'` | valor enum | `—` | Valor permitido de `BarcodeType`: 'EAN_13'. |
| `UPC_A` | `'UPC_A'` | valor enum | `—` | Valor permitido de `BarcodeType`: 'UPC_A'. |

### `DiscountType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `FIXED_AMOUNT` | `'FIXED_AMOUNT'` | valor enum | `—` | Valor permitido de `DiscountType`: 'FIXED_AMOUNT'. |
| `PERCENTAGE` | `'PERCENTAGE'` | valor enum | `—` | Valor permitido de `DiscountType`: 'PERCENTAGE'. |

### `InventoryType`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `PER_VARIANT` | `'per_variant'` | valor enum | `—` | Valor permitido de `InventoryType`: 'per_variant'. |
| `SHARED` | `'shared'` | valor enum | `—` | Valor permitido de `InventoryType`: 'shared'. |

### `InventoryScope`



| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `PRODUCT` | `'product'` | valor enum | `—` | Valor permitido de `InventoryScope`: 'product'. |
| `VARIANT` | `'variant'` | valor enum | `—` | Valor permitido de `InventoryScope`: 'variant'. |

### `Money`

Nota del código fuente: Non-negative monetary amount with currency.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `amount` | `Decimal` | campo | `obligatorio` | Importe monetario de la operación. |
| `currency` | `str` | campo | `'USD'` | Código de la moneda utilizada. |

### `SKU`

Nota del código fuente: Unique variant identifier. Always uppercase, alphanumeric + hyphens, 3–30 chars.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `value` | `str` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |

### `UPC`

Nota del código fuente: Universal Product Code. Accepts UPC-A (12 digits) or EAN-13 (13 digits). barcode_type is auto-detected from length.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `barcode_type` | `BarcodeType` | campo | `field(init=False)` | Formato del código de barras. |
| `value` | `str` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |

### `Slug`

Nota del código fuente: URL-safe category identifier. Lowercase alphanumeric + hyphens.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `value` | `str` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |

### `StockLevel`

Nota del código fuente: Current stock state for an inventory item.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `is_low_stock` | `bool` | calculado | `calculado` | Indica si la cantidad está en el punto de reorden o por debajo. |
| `quantity_on_hand` | `int` | campo | `obligatorio` | Unidades físicas disponibles; nunca puede ser negativa. |
| `reorder_point` | `int` | campo | `obligatorio` | Umbral de unidades que activa una alerta de reposición. |

### `SaleTotals`

Nota del código fuente: Immutable sale totals. Invariant: total == subtotal - discount_total + tax_total.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `discount_total` | `Money` | campo | `obligatorio` | Suma de descuentos aplicados. |
| `subtotal` | `Money` | campo | `obligatorio` | Importe antes de descuentos e impuestos. |
| `tax_total` | `Money` | campo | `obligatorio` | Suma de impuestos aplicados. |
| `total` | `Money` | campo | `obligatorio` | Importe final de la operación. |

### `DiscountValue`

Nota del código fuente: Promotion discount — percentage (0–100) or fixed amount (> 0).

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `type` | `DiscountType` | campo | `obligatorio` | Clase de registro o aviso. |
| `value` | `Decimal` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |

### `PersonName`

Nota del código fuente: Human name part with basic normalization.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `value` | `str` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |

### `EmailAddress`

Nota del código fuente: Normalized email address.

| Atributo | Tipo o valor | Clase | Inicial | Significado |
| --- | --- | --- | --- | --- |
| `value` | `str` | campo | `obligatorio` | Valor primitivo validado por el objeto de valor. |
