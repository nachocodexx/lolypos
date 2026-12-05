#!/usr/bin/env python3
"""Generate bilingual domain field inventories directly from executable models."""
import argparse
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "lolypos/src/lolypos"
EXCLUDED = {"__init__.py", "repository.py", "exceptions.py", "authorization.py"}
GLOSSARY = {
    "id": ("Identificador único de la entidad.", "Unique entity identifier."),
    "created_at": ("Fecha de creación en UTC.", "Creation time in UTC."),
    "updated_at": ("Fecha de la última modificación en UTC.", "Last update time in UTC."),
    "event_id": ("Identificador único del evento.", "Unique event identifier."),
    "occurred_at": ("Fecha en que ocurrió el evento.", "Time when the event occurred."),
    "store_id": ("Tienda a la que pertenece el registro.", "Store that owns this record."),
    "scope_id": ("Identificador del producto o variante del inventario.", "Inventory product or variant identifier."),
    "inventory_scope": ("Indica si el inventario pertenece a un producto o a una variante.", "Whether inventory belongs to a product or variant."),
    "stock": ("Cantidad disponible y punto de reorden agrupados.", "Available quantity and reorder point grouped together."),
    "quantity_on_hand": ("Unidades físicas disponibles; nunca puede ser negativa.", "Physical units available; cannot be negative."),
    "reorder_point": ("Umbral de unidades que activa una alerta de reposición.", "Unit threshold that triggers a replenishment alert."),
    "quantity_delta": ("Cambio de unidades que aplica el evento al inventario.", "Unit change applied to inventory by this event."),
    "qty_on_hand": ("Unidades disponibles después del cambio.", "Units available after the change."),
    "new_qty": ("Nueva cantidad disponible después del evento.", "New available quantity after the event."),
    "safety_stock": ("Reserva mínima deseada de unidades.", "Desired minimum reserve of units."),
    "units_per_pack": ("Unidades base consumidas por una variante vendida.", "Base units consumed by one sold variant."),
    "pack_quantity": ("Cantidad de unidades contenidas en el paquete.", "Number of units in the package."),
    "price": ("Precio de venta de la variante.", "Variant selling price."),
    "cost": ("Costo de adquisición o producción.", "Acquisition or production cost."),
    "unit_price": ("Precio de venta por unidad de línea.", "Selling price per line item unit."),
    "amount": ("Importe monetario de la operación.", "Monetary amount of the operation."),
    "currency": ("Código de la moneda utilizada.", "Code of the currency used."),
    "subtotal": ("Importe antes de descuentos e impuestos.", "Amount before discounts and taxes."),
    "discount_total": ("Suma de descuentos aplicados.", "Sum of applied discounts."),
    "tax_total": ("Suma de impuestos aplicados.", "Sum of applied taxes."),
    "total": ("Importe final de la operación.", "Final amount of the operation."),
    "status": ("Estado actual del ciclo de vida.", "Current lifecycle state."),
    "is_active": ("Indica si el registro puede usarse.", "Whether the record can be used."),
    "is_blocked": ("Indica si el cliente está bloqueado.", "Whether the customer is blocked."),
    "name": ("Nombre visible del registro.", "Display name of the record."),
    "title": ("Título breve visible para el usuario.", "Short title shown to the user."),
    "description": ("Explicación visible para el usuario.", "Explanation shown to the user."),
    "sku": ("Código interno único de la variante.", "Unique internal variant code."),
    "upc": ("Código de barras del producto o variante.", "Product or variant barcode."),
    "barcode_type": ("Formato del código de barras.", "Barcode format."),
    "product_id": ("Producto al que pertenece el registro.", "Product that owns this record."),
    "variant_id": ("Variante a la que pertenece el registro.", "Variant that owns this record."),
    "customer_id": ("Cliente asociado a la operación.", "Customer associated with the operation."),
    "sale_id": ("Venta asociada al registro.", "Sale associated with the record."),
    "shift_id": ("Turno asociado al registro.", "Shift associated with the record."),
    "user_id": ("Usuario destinatario o responsable.", "Recipient or responsible user."),
    "user_profile_id": ("Perfil local del usuario asociado.", "Associated local user profile."),
    "notification_id": ("Notificación vinculada al destinatario.", "Notification linked to the recipient."),
    "seen_at": ("Fecha en que el destinatario abrió la bandeja.", "Time the recipient opened the inbox."),
    "read_at": ("Fecha en que el destinatario marcó el aviso como leído.", "Time the recipient marked the alert as read."),
    "delivered_at": ("Fecha en que el aviso llegó a la bandeja.", "Time the alert reached the inbox."),
    "resolved_at": ("Fecha en que dejó de existir la condición de alerta.", "Time the alert condition ceased."),
    "importance": ("Nivel de prioridad visual del aviso.", "Visual priority level of the alert."),
    "destination": ("Ruta opcional para atender el aviso.", "Optional route for addressing the alert."),
    "metadata": ("Datos adicionales estructurados del aviso.", "Additional structured alert data."),
    "source": ("Origen del evento o movimiento.", "Origin of the event or transaction."),
    "type": ("Clase de registro o aviso.", "Kind of record or alert."),
    "role": ("Rol que define los permisos en la tienda.", "Role defining permissions in the store."),
    "method": ("Método utilizado para realizar el pago.", "Method used to make the payment."),
    "payment_method": ("Método elegido para pagar la venta.", "Method chosen to pay for the sale."),
    "quantity": ("Número de unidades de la línea.", "Number of units in the line item."),
    "balance_owed": ("Saldo pendiente de pago del cliente.", "Customer's outstanding balance."),
    "rate": ("Tasa aplicada al cálculo.", "Rate used in the calculation."),
    "size_value": ("Magnitud numérica del tamaño.", "Numeric size magnitude."),
    "size_unit": ("Unidad de medida del tamaño.", "Unit of measure for size."),
    "weight_kg": ("Peso en kilogramos.", "Weight in kilograms."),
    "opening_cash": ("Efectivo contado al abrir el turno.", "Cash counted when opening the shift."),
    "closing_cash": ("Efectivo contado al cerrar el turno.", "Cash counted when closing the shift."),
}

for entry in """
abac_policy_id|Identificador de la política de permisos de Xolo.|Identifier of the Xolo access policy.
accent_color|Color de acento elegido para la interfaz.|Accent color selected for the interface.
action_label|Texto del enlace que abre la acción sugerida.|Label of the link to the suggested action.
address|Dirección física o de contacto.|Physical or contact address.
appearance|Preferencias visuales del perfil.|Profile display preferences.
assigned_at|Fecha de asignación a la tienda.|Time of assignment to the store.
base_unit_label|Nombre de la unidad base del inventario compartido.|Name of the shared inventory base unit.
brand_id|Marca asociada al producto.|Brand associated with the product.
bucket_minutes|Duración en minutos de cada intervalo de la gráfica.|Minutes represented by each chart bucket.
cart_remove_item|Permiso para omitir la confirmación al quitar un artículo.|Whether to skip confirmation when removing a cart item.
catalog_management|Permiso para gestionar el catálogo.|Permission to manage the catalog.
category_id|Categoría principal asociada al producto.|Primary category associated with the product.
category_ids|Categorías asignadas al registro.|Categories assigned to the record.
close_shift|Permiso para omitir la confirmación de cierre de turno.|Whether to skip shift closing confirmation.
closed_by_system|Indica si el sistema cerró el turno automáticamente.|Whether the system closed the shift automatically.
closed_by_user_profile_id|Perfil del usuario que cerró el turno.|Profile of the user who closed the shift.
code|Código identificador que puede ingresar el usuario.|User-entered identifying code.
compact_mode|Activa una distribución visual más compacta.|Enables a more compact display layout.
completed|Indica si terminó el tutorial o proceso.|Whether the tutorial or process is complete.
completed_at|Fecha en que terminó el proceso.|Time when the process completed.
confirmation_preferences|Preferencias para pedir confirmación antes de acciones.|Preferences for confirmations before actions.
container_type|Tipo de recipiente usado para empacar la variante.|Container used to package the variant.
context|Contexto de dominio que originó la notificación.|Domain context that produced the notification.
cost_price|Costo unitario usado para calcular el margen.|Unit cost used in margin calculations.
create_sale|Permiso para registrar ventas.|Permission to record sales.
day_of_week|Día semanal de la programación del turno.|Weekday of the shift schedule.
default_format|Formato preferido para exportar datos.|Preferred data export format.
default_view|Presentación preferida del catálogo.|Preferred catalog display.
delete_product|Permiso para omitir la confirmación al descontinuar.|Whether to skip discontinuation confirmation.
discount|Descuento aplicado a la línea o promoción.|Discount applied to the line or promotion.
email|Correo electrónico de contacto.|Contact email address.
end_date|Última fecha de vigencia.|Last active date.
end_time|Hora de cierre de la ventana programada.|Scheduled window closing time.
ended_at|Fecha y hora reales de finalización.|Actual ending time.
enforce_open_window|Exige abrir el turno dentro de la ventana programada.|Requires opening a shift within its scheduled window.
enforce_overdue|Activa el control de turnos atrasados.|Enables overdue shift enforcement.
event_type|Tipo de movimiento de inventario.|Inventory movement type.
expense_id|Gasto que originó el evento.|Expense that produced the event.
exploration|Preferencias de navegación y búsqueda.|Browsing and search preferences.
exportation|Preferencias para exportar datos.|Data export preferences.
external_user_id|Identificador del usuario en Xolo.|User identifier in Xolo.
first_name|Nombre de pila de la persona.|Person's given name.
font_size|Tamaño base de letra en píxeles.|Base font size in pixels.
general|Preferencias generales de idioma, moneda y zona horaria.|General language, currency, and timezone preferences.
getting_started|Estado del tutorial inicial.|State of the getting started tutorial.
icon_name|Nombre del icono mostrado en el catálogo.|Name of the icon shown in the catalog.
image_url|Dirección de la imagen del registro.|URL of the record image.
include_headers|Incluye encabezados en archivos exportados.|Whether exported files include headers.
include_metadata|Incluye metadatos en archivos exportados.|Whether exported files include metadata.
interaction|Preferencias de interacción y confirmación.|Interaction and confirmation preferences.
inv_event_id|Evento de inventario que produjo el resultado.|Inventory event that produced the result.
inventory_scope_id|Producto o variante que posee el inventario.|Product or variant that owns the inventory.
inventory_type|Indica si las variantes comparten inventario o tienen existencias propias.|Whether variants share inventory or hold separate stock.
invoice|Factura vinculada con la venta.|Invoice associated with the sale.
invoice_number|Número legible y único de la factura.|Readable unique invoice number.
is_enabled|Indica si la opción está habilitada.|Whether the option is enabled.
is_inclusive|Indica si el impuesto ya está incluido en el precio.|Whether tax is already included in the price.
is_low_stock|Indica si la cantidad está en el punto de reorden o por debajo.|Whether quantity is at or below the reorder point.
is_system|Indica si el registro fue creado por el sistema.|Whether the system created the record.
issued_at|Fecha de emisión de la factura.|Invoice issue time.
items|Líneas que componen la venta o colección.|Line items in the sale or collection.
label|Texto breve visible para la opción.|Short visible label for the option.
language|Idioma preferido del usuario.|User's preferred language.
last_name|Apellido de la persona.|Person's family name.
manager_open_window_minutes|Minutos de tolerancia para apertura por un gerente.|Minutes of opening tolerance for a manager.
manager_overdue_window_minutes|Minutos de tolerancia para un gerente con turno atrasado.|Minutes of overdue tolerance for a manager.
material|Material del recipiente o empaque.|Container or packaging material.
max_uses_total|Número máximo de usos permitidos de la promoción.|Maximum number of promotion uses.
min_sale_amount|Importe mínimo de venta requerido por la promoción.|Minimum sale amount required by the promotion.
notes|Notas libres registradas por el usuario.|Free-form notes entered by the user.
onboarding|Estado de los tutoriales de incorporación.|State of onboarding tutorials.
open_shift|Permiso para omitir la confirmación de apertura.|Whether to skip shift opening confirmation.
packaging|Descripción del empaque de la variante.|Variant packaging specification.
page_size|Número preferido de resultados por página.|Preferred number of results per page.
params|Identificadores necesarios para construir la ruta interna.|Identifiers needed to build the internal route.
parent_id|Categoría superior de la jerarquía.|Parent category in the hierarchy.
payment|Pago asociado a la venta.|Payment associated with the sale.
phone|Número telefónico de contacto.|Contact phone number.
processed_at|Fecha en que se procesó el movimiento.|Time when the movement was processed.
promotion_id|Promoción aplicada al registro.|Promotion applied to the record.
recorded_at|Fecha en que se registró la operación.|Time when the operation was recorded.
recorded_by_profile_id|Perfil del usuario que registró la operación.|Profile of the user who recorded the operation.
reference|Referencia externa o texto de conciliación.|External reference or reconciliation text.
reference_id|Identificador del registro relacionado.|Identifier of the related record.
reference_type|Tipo del registro relacionado.|Type of the related record.
require_assignment_to_open|Exige asignación de personal para abrir un turno.|Requires staff assignment to open a shift.
resource_id|Identificador del recurso que originó el evento.|Identifier of the resource that produced the event.
resource_type|Tipo del recurso que originó el evento.|Type of the resource that produced the event.
route|Nombre de la ruta interna de destino.|Name of the internal destination route.
schedule_entry_id|Entrada del horario asignada al turno.|Schedule entry assigned to the shift.
settings|Configuración completa del perfil o tienda.|Complete profile or store settings.
shift_management|Permiso para administrar turnos.|Permission to manage shifts.
shift_settings|Reglas de apertura y cierre de turnos.|Rules for opening and closing shifts.
show_inactive_items|Incluye registros inactivos en búsquedas.|Whether searches include inactive records.
skipped|Indica si se omitió el paso o tutorial.|Whether the step or tutorial was skipped.
slug|Identificador textual estable usado en rutas y búsquedas.|Stable textual identifier used in routes and searches.
snapshot_at|Fecha en que se tomó la captura de inventario.|Time when the inventory snapshot was taken.
start_date|Primera fecha de vigencia.|First active date.
start_time|Hora de apertura de la ventana programada.|Scheduled window opening time.
started_at|Fecha y hora reales de inicio.|Actual starting time.
stock_replenishment|Permiso para reabastecer inventario.|Permission to replenish inventory.
stock_update|Permiso para omitir la confirmación de ajuste de stock.|Whether to skip stock adjustment confirmation.
tax_config|Tasa y reglas de cálculo de impuestos de la tienda.|Store tax rate and calculation rules.
theme|Tema visual claro u oscuro.|Light or dark visual theme.
timezone|Zona horaria usada para horarios e informes.|Timezone used for schedules and reports.
total_cash|Efectivo total calculado para el turno.|Total cash calculated for the shift.
total_expenses|Suma de gastos del turno.|Sum of shift expenses.
total_price|Importe final de la línea después de cálculos.|Final line item amount after calculations.
total_sales|Suma de ventas del turno.|Sum of shift sales.
total_transactions|Número de operaciones del turno.|Number of shift transactions.
totals|Desglose de subtotal, descuentos, impuestos y total.|Breakdown of subtotal, discounts, taxes, and total.
transaction_type|Tipo de movimiento de crédito del cliente.|Kind of customer credit transaction.
triggered_by|Origen que solicitó la captura de inventario.|Source that requested the inventory snapshot.
update_product|Permiso para omitir confirmación al editar productos.|Whether to skip confirmation when editing products.
used_count|Número de veces que se usó la promoción.|Number of times the promotion was used.
username|Nombre de acceso del usuario.|User's sign-in name.
users|Personal asignado a la tienda.|Staff assigned to the store.
value|Valor primitivo validado por el objeto de valor.|Primitive value validated by the value object.
variants|Variantes que pertenecen al producto.|Variants belonging to the product.
voided_by_profile_id|Perfil del usuario que anuló la venta.|Profile of the user who voided the sale.
worker_gate_refresh_interval_seconds|Segundos entre consultas de disponibilidad del turno.|Seconds between shift availability checks.
worker_open_window_minutes|Minutos de tolerancia para apertura por un trabajador.|Minutes of opening tolerance for a worker.
worker_overdue_window_minutes|Minutos de tolerancia para un trabajador con turno atrasado.|Minutes of overdue tolerance for a worker.
worker_profile_id|Perfil del trabajador asignado.|Profile of the assigned worker.
""".strip().splitlines():
    key, spanish_meaning, english_meaning = entry.split("|", 2)
    GLOSSARY[key] = (spanish_meaning, english_meaning)


def attributes(node: ast.ClassDef) -> list[tuple[str, str, str, str]]:
    found = {}
    is_enum = any("Enum" in ast.unparse(base) for base in node.bases)
    for statement in node.body:
        if is_enum and isinstance(statement, ast.Assign):
            for target in statement.targets:
                if isinstance(target, ast.Name) and not target.id.startswith("_"):
                    found[target.id] = (ast.unparse(statement.value), "enum", "—")
        if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name) and not statement.target.id.startswith("_"):
            default = ast.unparse(statement.value) if statement.value else "required"
            if default.startswith("field(default_factory="):
                default = "generated"
            found[statement.target.id] = (ast.unparse(statement.annotation), "field", default)
        if isinstance(statement, ast.FunctionDef) and any(isinstance(d, ast.Name) and d.id == "property" for d in statement.decorator_list):
            found[statement.name] = (ast.unparse(statement.returns) if statement.returns else "computed", "property", "computed")
        if isinstance(statement, ast.FunctionDef) and statement.name == "__init__":
            params = {arg.arg: ast.unparse(arg.annotation) if arg.annotation else "value" for arg in statement.args.args}
            defaults = {arg.arg: "required" for arg in statement.args.args}
            for arg, value in zip(statement.args.args[-len(statement.args.defaults):], statement.args.defaults) if statement.args.defaults else []:
                defaults[arg.arg] = ast.unparse(value)
            for item in ast.walk(statement):
                if isinstance(item, (ast.Assign, ast.AnnAssign)):
                    targets = item.targets if isinstance(item, ast.Assign) else [item.target]
                    for target in targets:
                        if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "self" and not target.attr.startswith("_"):
                            kind = ast.unparse(item.annotation) if isinstance(item, ast.AnnAssign) else params.get(target.attr, "value")
                            found[target.attr] = (kind, "field", defaults.get(target.attr, "computed"))
    bases = {ast.unparse(base).split("[")[0] for base in node.bases}
    if "AggregateRoot" in bases or "Entity" in bases:
        for name, typ in (("id", "UUID"), ("created_at", "datetime"), ("updated_at", "datetime")):
            found.setdefault(name, (typ, "inherited", "generated"))
    if "DomainEvent" in bases:
        for name, typ in (("event_id", "UUID"), ("occurred_at", "datetime")):
            found.setdefault(name, (typ, "inherited", "generated"))
    return [(name, *details) for name, details in sorted(found.items())]


def render(language: str) -> str:
    spanish = language == "es"
    lines = ["# Referencia de modelos de dominio" if spanish else "# Domain model reference", "",
             "Campos públicos declarados en los modelos del dominio y sus clases base. Las interfaces de repositorio, DTO y documentos Mongo se documentan por separado." if spanish else "Public fields declared by domain models and their base classes. Repository interfaces, DTOs and Mongo documents are documented separately.", ""]
    paths = sorted(p for p in SOURCE.rglob("*.py") if "/domain/" in str(p) and p.name not in EXCLUDED)
    for path in paths:
        classes = [n for n in ast.parse(path.read_text()).body if isinstance(n, ast.ClassDef)]
        if not classes:
            continue
        relative = path.relative_to(SOURCE)
        lines += [f"## `{relative}`", ""]
        for cls in classes:
            fields = attributes(cls)
            source_note = (ast.get_docstring(cls) or "").replace("\n", " ")
            if spanish and source_note:
                source_note = f"Nota del código fuente: {source_note}"
            lines += [f"### `{cls.name}`", "", source_note, "",
                      "| Atributo | Tipo o valor | Clase | Inicial | Significado |" if spanish else "| Attribute | Type or value | Kind | Initial | Meaning |",
                      "| --- | --- | --- | --- | --- |"]
            for name, typ, kind, default in fields:
                meaning = GLOSSARY.get(name)
                if kind == "enum":
                    meaning = (f"Valor permitido de `{cls.name}`: {typ}.", f"Allowed `{cls.name}` value: {typ}.")
                elif meaning is None:
                    human = name.replace("_", " ")
                    meaning = (f"Valor de {human} para este modelo.", f"{human.capitalize()} value for this model.")
                label = {"field": "campo", "property": "calculado", "inherited": "heredado", "enum": "valor enum"}[kind] if spanish else kind
                safe_type = typ.replace("|", "\\|")
                initial = {"required": "obligatorio", "generated": "generado", "computed": "calculado"}.get(default, default) if spanish else default
                lines.append(f"| `{name}` | `{safe_type}` | {label} | `{initial}` | {meaning[0 if spanish else 1]} |")
            lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    for language in ("es", "en"):
        destination = ROOT / "docs" / language / "domain" / "reference.md"
        content = render(language)
        if options.check:
            if not destination.exists() or destination.read_text() != content:
                raise SystemExit(f"Domain reference is stale: {destination}")
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content)


if __name__ == "__main__":
    main()
