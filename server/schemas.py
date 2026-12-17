from marshmallow import fields

from server.extensions import ma
from server.models import (
    CollectionUnit,
    CuratorialUnitDefinition,
    Division,
    GeographicOrigin,
    GeologicalTimePeriod,
    LibraryAndArchivesFunction,
    StorageContainer,
    StorageRoom,
    Users,
)


class GeographicOriginDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = GeographicOrigin

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    geographic_origin_id = fields.String()
    geographic_origin_name = fields.String()

    def get_label(self, obj):
        return obj.geographic_origin_name

    def get_value(self, obj):
        return obj.geographic_origin_id


class GeologicalTimePeriodDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = GeologicalTimePeriod

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    geological_time_period_id = fields.String()
    period_name = fields.String()

    def get_label(self, obj):
        return obj.period_name

    def get_value(self, obj):
        return obj.geological_time_period_id


class DivisionDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = Division

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    division_id = fields.String()
    division_name = fields.String()

    def get_label(self, obj):
        return obj.division_name

    def get_value(self, obj):
        return obj.division_id


class StorageContainerDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = StorageContainer

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    storage_container_id = fields.String()
    container_name = fields.String()

    def get_label(self, obj):
        return obj.container_name

    def get_value(self, obj):
        return obj.storage_container_id


class StorageRoomDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = StorageRoom

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    storage_room_id = fields.String()
    room_code = fields.String()

    def get_label(self, obj):
        return obj.room_code

    def get_value(self, obj):
        return obj.storage_room_id


class CuratorialUnitDefinitionDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = CuratorialUnitDefinition

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    curatorial_unit_definition_id = fields.String()
    description = fields.String()

    def get_label(self, obj):
        return obj.description

    def get_value(self, obj):
        return obj.curatorial_unit_definition_id


class LibraryAndArchivesFunctionDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = LibraryAndArchivesFunction

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    library_and_archives_function_id = fields.String()
    function_name = fields.String()

    def get_label(self, obj):
        return obj.function_name

    def get_value(self, obj):
        return obj.library_and_archives_function_id


class UsersDDSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema to be used in dropdown fields."""

    class Meta:
        model = Users

    label = fields.Method('get_label')
    value = fields.Method('get_value')
    display_name = fields.String()
    user_id = fields.String()

    def get_label(self, obj):
        return obj.display_name

    def get_value(self, obj):
        return obj.user_id


class UnitByUsersSchema(ma.SQLAlchemyAutoSchema):
    """Creates a schema for the units by users endpoint."""

    class Meta:
        model = CollectionUnit

    last_rescored = fields.Date(load_default=None)
    last_assessed = fields.Date(load_default=None)
    division_name = fields.String(attribute='section.division.division_name')
    section_name = fields.String(attribute='section.section_name')
