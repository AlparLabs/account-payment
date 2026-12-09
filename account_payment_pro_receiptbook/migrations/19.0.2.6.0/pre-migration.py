import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """Poner Argentina a RECIBOS X y ORDEN DE PAGO X, que se crearon sin país.

    En 19.0 country_id termina siendo obligatorio en l10n_latam.document.type y,
    con estos dos registros vacíos, Odoo no puede crear el NOT NULL y loguea
    'column "country_id" ... contains null values' en cada actualización.
    """
    cr.execute(
        """
        UPDATE l10n_latam_document_type dt
           SET country_id = c.id
          FROM ir_model_data imd, res_country c
         WHERE imd.model = 'l10n_latam.document.type'
           AND imd.module = 'account_payment_pro_receiptbook'
           AND imd.name IN ('dc_recibo_x', 'dc_orden_pago_x')
           AND imd.res_id = dt.id
           AND dt.country_id IS NULL
           AND c.code = 'AR'
        """
    )
    _logger.info("account_payment_pro_receiptbook pre-migration: %s tipos de documento con país AR", cr.rowcount)
