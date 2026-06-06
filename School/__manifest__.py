# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name' : 'School',
    'version' : '17.0.0.0.1',
    'depends': ['base','sale'],

    'data': [
'security\security.xml',
'security\ir.model.access.csv',
'views\menus.xml',
'views\Students_child.xml',
'views\course.xml',
'views/teacher.xml',
'views\inhirted_view.xml',
'reports\pdf_reports.xml',
    ],
'assets': {
    'web.assets_backend': [
        'School/static/src/css/student.css',
    ],
},
    'installable': True,
    'application': True,

    'license': 'LGPL-3',
}
