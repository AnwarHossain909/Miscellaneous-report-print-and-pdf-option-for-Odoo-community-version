{
    'name': 'Journal Entries Report',
    'version': '18.0.1.0',
    'sequence': -100,
    'summary': 'Print PDF for Miscellaneous Operations Journal Entries',
    'category': 'Accounting',
    'author': 'Anwar Hossain Saidee',
    'depends': ['account'],
    'data': [
        'views/misc_journal_entry_button.xml',
        'report/misc_report_action.xml',
        'report/misc_report_template.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}