# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class PortalStockDelivery(http.Controller):

    @http.route(['/my/delivery_orders'], type='http', auth="user", website=True)
    def portal_delivery_orders(self, **kw):
        """Portal page: list of delivery orders for logged-in user"""
        partner = request.env.user.partner_id

        delivery_orders = request.env['stock.picking'].sudo().search([
            ('sale_id.partner_id', '=', partner.id),
            ('state', 'not in', ['cancel'])
        ], order="scheduled_date desc")

        return request.render('portal_stock_delivery.portal_stock_delivery_orders_page', {
            'delivery_orders': delivery_orders
        })

    @http.route(['/my/delivery_orders/<int:picking_id>'], type='http', auth="user", website=True)
    def portal_delivery_order_detail(self, picking_id, **kw):
        """Detailed page for a single delivery order"""
        partner = request.env.user.partner_id
        picking = request.env['stock.picking'].sudo().browse(picking_id)

        # Security check
        if not picking.exists() or picking.sale_id.partner_id.id != partner.id:
            return request.redirect('/my/delivery_orders')

        return request.render('portal_stock_delivery.portal_stock_delivery_order_detail', {
            'picking': picking
        })

    @http.route(['/my/delivery_orders/<int:picking_id>/pdf'], type='http', auth="user", website=True)
    def portal_delivery_order_pdf(self, picking_id, **kw):
        """Return the delivery slip PDF for a picking"""
        partner = request.env.user.partner_id
        picking = request.env['stock.picking'].sudo().browse(picking_id)

        # Security check
        if not picking.exists() or picking.sale_id.partner_id.id != partner.id:
            return request.redirect('/my/delivery_orders')

        # Use the superuser to generate the PDF (bypasses permission issues)
        pdf = request.env['ir.actions.report'].with_user(1)._render_qweb_pdf(
            'stock.report_deliveryslip', [picking.id]
        )[0]

        pdfhttpheaders = [
            ('Content-Type', 'application/pdf'),
            ('Content-Length', len(pdf)),
        ]
        return request.make_response(pdf, headers=pdfhttpheaders)
