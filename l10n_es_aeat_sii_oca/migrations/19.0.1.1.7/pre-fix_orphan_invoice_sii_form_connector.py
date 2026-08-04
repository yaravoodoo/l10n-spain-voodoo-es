from logging import getLogger

_logger = getLogger(__name__)


def migrate(cr, version):
    cr.execute("""
        SELECT res_id FROM ir_model_data
        WHERE model = 'ir.ui.view' AND module = 'l10n_es_aeat_sii_oca' AND name = 'invoice_sii_form_connector'
    """)
    row = cr.fetchone()
    if not row:
        _logger.info(
            'l10n_es_aeat_sii_oca: invoice_sii_form_connector no existe, nada que arreglar'
        )
        return

    view_id = row[0]
    cr.execute("DELETE FROM ir_ui_view WHERE id = %s", (view_id,))
    cr.execute("""
        DELETE FROM ir_model_data
        WHERE model = 'ir.ui.view' AND module = 'l10n_es_aeat_sii_oca' AND name = 'invoice_sii_form_connector'
    """)
    _logger.info(
        'l10n_es_aeat_sii_oca: borrada vista huérfana invoice_sii_form_connector (id=%s), '
        'referenciaba invoice_jobs_ids de una integración connector/queue_job ya retirada',
        view_id,
    )
