# -*- coding: utf-8 -*-
{
    'name': "TEKA Production Certification",

    'summary': """
        Manage Production Employee Certification integrated with MRP""",

    'description': """
        Employee Certification
    """,

    'author': "Rizki Dian Saputro",
    'website': "http://www.urbusiness.co.id",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Human Resources',
    'version': '15.0.1.0.0',

    # any module necessary for this one to work correctly
    'depends': ['base','hr','mrp'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/certification_views.xml',
        'views/mrp_production_views.xml',
        'views/hr_employee_views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        # 'demo/demo.xml',
    ],
    'installable': True,
    'application': False,
}
