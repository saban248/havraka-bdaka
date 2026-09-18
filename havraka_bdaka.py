from flask import render_template

from cards import ApiCards
from ptc import havrakab, RoutePages, ServerConfig, special_things, havrakab_db


@havrakab.route(RoutePages.home.path, methods=['GET'])
@havrakab.route("/", methods=['GET'])
def home():
    return render_template("/home/home.html",
                           company_name=ServerConfig.COMPANY_NAME,
                           cards=ApiCards.get_cards().all(),
                           special_things=special_things)





if __name__ == "__main__":
    with havrakab.app_context():
        havrakab_db.create_all()

    havrakab.run(host="0.0.0.0", port=80, debug=True)