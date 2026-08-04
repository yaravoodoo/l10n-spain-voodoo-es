from logging import getLogger

_logger = getLogger(__name__)


def migrate(cr, version):
    cr.execute("""
        SELECT udt_name FROM information_schema.columns
        WHERE table_name = 'res_partner' AND column_name = 'not_in_mod347'
    """)
    row = cr.fetchone()
    if not row:
        _logger.info('l10n_es_aeat_mod347: res_partner.not_in_mod347 no existe, nada que arreglar')
        return

    current_type = row[0]
    if current_type == 'jsonb':
        _logger.info('l10n_es_aeat_mod347: res_partner.not_in_mod347 ya es jsonb, nada que hacer')
        return

    cr.execute("SELECT count(*) FROM res_partner WHERE not_in_mod347 IS TRUE")
    true_count = cr.fetchone()[0]
    if true_count:
        _logger.warning(
            'l10n_es_aeat_mod347: %s partners tienen not_in_mod347=true; se perderá ese dato '
            'al convertir la columna a jsonb (no hay mapeo directo boolean->company_dependent '
            'genérico). Revisar manualmente si aplica.',
            true_count,
        )

    cr.execute("""
        ALTER TABLE res_partner
        ALTER COLUMN not_in_mod347 TYPE jsonb USING NULL
    """)
    _logger.info(
        'l10n_es_aeat_mod347: res_partner.not_in_mod347 convertido de %r a jsonb (%s filas con true perdidas)',
        current_type, true_count,
    )
