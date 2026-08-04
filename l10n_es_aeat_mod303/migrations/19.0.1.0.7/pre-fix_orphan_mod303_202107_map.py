from logging import getLogger

_logger = getLogger(__name__)


def migrate(cr, version):
    cr.execute("""
        SELECT res_id FROM ir_model_data
        WHERE model = 'l10n.es.aeat.map.tax' AND module = 'l10n_es_aeat_mod303' AND name = 'aeat_mod303_202107_map'
    """)
    row = cr.fetchone()
    if not row:
        _logger.info(
            'l10n_es_aeat_mod303: aeat_mod303_202107_map no existe, nada que arreglar'
        )
        return

    map_id = row[0]

    cr.execute("DELETE FROM l10n_es_aeat_map_tax_line WHERE map_parent_id = %s", (map_id,))
    cr.execute("""
        DELETE FROM ir_model_data
        WHERE model = 'l10n.es.aeat.map.tax.line'
          AND res_id NOT IN (SELECT id FROM l10n_es_aeat_map_tax_line)
    """)
    cr.execute("DELETE FROM l10n_es_aeat_map_tax WHERE id = %s", (map_id,))
    cr.execute("""
        DELETE FROM ir_model_data
        WHERE model = 'l10n.es.aeat.map.tax' AND module = 'l10n_es_aeat_mod303' AND name = 'aeat_mod303_202107_map'
    """)
    _logger.info(
        'l10n_es_aeat_mod303: borrado mapeo huérfano aeat_mod303_202107_map (id=%s) y sus líneas, '
        'plantilla del periodo 2021-07/2022-12 que ya no existe en las XML del módulo',
        map_id,
    )
