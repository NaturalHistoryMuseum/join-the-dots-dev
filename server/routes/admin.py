from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from server.database import db
from server.extensions import cache
from server.models import (
    BibliographicLevel,
    Building,
    Category,
    Criterion,
    CuratorialUnitDefinition,
    Department,
    Division,
    Floor,
    GeographicOrigin,
    GeologicalTimePeriod,
    ItemType,
    LibraryAndArchivesFunction,
    PreservationMethod,
    Rank,
    Section,
    Site,
    StorageContainer,
    StorageRoom,
    Taxon,
)
from server.utils import require_admin
from sqlalchemy import update

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/update-metadata', methods=['POST'])
@jwt_required()
@require_admin
def update_metadata():
    """Update the metadata and options for all tables in the database."""
    data = request.get_json()
    # loop through each change
    for change in data:
        table = change['table']
        row = change['row']
        field = change['field']
        value = change['value']
        # find the right table in the tables matrix to get the model and id_field
        t = next((t for t in tables_matrix if t['table'] == table), None)
        if t and t['model']:
            # update row in the database
            db.session.execute(
                update(t['model'])
                .where(getattr(t['model'], t['id_field']) == row[t['id_field']])
                .values({field: value})
            )
        else:
            return jsonify({'message': 'Table not valid.', 'success': False}), 400

    # commit all changes and clear cache so tables are updated in front end
    db.session.commit()
    cache.clear()

    return jsonify(
        {'message': 'All changes have been applied successfully.', 'success': True}
    )


tables_matrix = [
    {'table': 'rank', 'model': Rank, 'id_field': 'rank_id'},
    {'table': 'criterion', 'model': Criterion, 'id_field': 'criterion_id'},
    {'table': 'category', 'model': Category, 'id_field': 'category_id'},
    {'table': 'section', 'model': Section, 'id_field': 'section_id'},
    {'table': 'division', 'model': Division, 'id_field': 'division_id'},
    {'table': 'department', 'model': Department, 'id_field': 'department_id'},
    {
        'table': 'geological_time_period',
        'model': GeologicalTimePeriod,
        'id_field': 'geological_time_period_id',
    },
    {
        'table': 'geographic_origin',
        'model': GeographicOrigin,
        'id_field': 'geographic_origin_id',
    },
    {
        'table': 'library_and_archives_function',
        'model': LibraryAndArchivesFunction,
        'id_field': 'library_and_archives_function_id',
    },
    {
        'table': 'storage_container',
        'model': StorageContainer,
        'id_field': 'storage_container_id',
    },
    {
        'table': 'curatorial_unit_definition',
        'model': CuratorialUnitDefinition,
        'id_field': 'curatorial_unit_definition_id',
    },
    {
        'table': 'bibliographic_level',
        'model': BibliographicLevel,
        'id_field': 'bibliographic_level_id',
    },
    {'table': 'item_type', 'model': ItemType, 'id_field': 'item_type_id'},
    {
        'table': 'preservation_method',
        'model': PreservationMethod,
        'id_field': 'preservation_method_id',
    },
    {'table': 'taxon', 'model': Taxon, 'id_field': 'taxon_id'},
    {
        'table': 'storage_room',
        'model': StorageRoom,
        'id_field': 'storage_room_id',
    },
    {'table': 'floor', 'model': Floor, 'id_field': 'floor_id'},
    {'table': 'building', 'model': Building, 'id_field': 'building_id'},
    {'table': 'site', 'model': Site, 'id_field': 'site_id'},
]
