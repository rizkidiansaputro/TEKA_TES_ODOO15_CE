# -*- coding: utf-8 -*-
# from odoo import http


# class TekaCertification(http.Controller):
#     @http.route('/teka_certification/teka_certification', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/teka_certification/teka_certification/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('teka_certification.listing', {
#             'root': '/teka_certification/teka_certification',
#             'objects': http.request.env['teka_certification.teka_certification'].search([]),
#         })

#     @http.route('/teka_certification/teka_certification/objects/<model("teka_certification.teka_certification"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('teka_certification.object', {
#             'object': obj
#         })
