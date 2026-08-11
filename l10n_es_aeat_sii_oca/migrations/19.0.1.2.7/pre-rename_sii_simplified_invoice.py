from logging import getLogger

_logger = getLogger(__name__)


def migrate(cr, version):
    cr.execute("""
        SELECT column_name FROM information_schema.columns
        WHERE table_name = 'res_partner' AND column_name = 'sii_simplified_invoice'
    """)
    if not cr.fetchone():
        _logger.info(
            'l10n_es_aeat_sii_oca: res_partner.sii_simplified_invoice no existe, nada que renombrar'
        )
        return

    cr.execute("""
        SELECT column_name FROM information_schema.columns
        WHERE table_name = 'res_partner' AND column_name = 'aeat_simplified_invoice'
    """)
    if cr.fetchone():
        _logger.info(
            'l10n_es_aeat_sii_oca: res_partner.aeat_simplified_invoice ya existe, '
            'copiando valores de sii_simplified_invoice en vez de renombrar'
        )
        cr.execute("""
            UPDATE res_partner SET aeat_simplified_invoice = sii_simplified_invoice
            WHERE sii_simplified_invoice IS TRUE AND aeat_simplified_invoice IS NOT TRUE
        """)
        return

    cr.execute("ALTER TABLE res_partner RENAME COLUMN sii_simplified_invoice TO aeat_simplified_invoice")
    _logger.info(
        'l10n_es_aeat_sii_oca: renombrada res_partner.sii_simplified_invoice a aeat_simplified_invoice '
        '(la OCA renombro este campo; sin este paso se pierde el valor en la migracion)'
    )
