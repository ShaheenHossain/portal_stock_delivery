{
    'name': 'Portal: My Delivery Orders',
    'version': '17.0.1.0.0',
    'summary': 'Show delivery orders in portal and allow PDF download',
    'category': 'Website',
    'author': 'Eagle ERP',
    'license': 'LGPL-3',
    'depends': ['base', 'portal', 'website', 'stock', 'sale', 'l10n_din5008_stock'],
    'data': [
        'security/portal_stock_delivery_security.xml',
        'security/ir.model.access.csv',
        'views/portal_stock_delivery_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
