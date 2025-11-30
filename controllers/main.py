from odoo import http


class Books(http.Controller):
    @http.route("/library/books", type="http", auth="public", website=True)
    def list(self, **kwargs):
        book_model = http.request.env["library.book"].sudo()
        books = book_model.search([])
        return http.request.render(
            "library_app.book_list_template",
            {"books": books},
        )