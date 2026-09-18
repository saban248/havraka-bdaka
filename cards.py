from typing import Union

from ptc import havrakab_db, havrakab

unknown = 'unknown'

class Cards(havrakab_db.Model):
    __tablename__ = "cards"
    key = havrakab_db.Column(havrakab_db.Integer, nullable=False, primary_key=True)
    card_id = havrakab_db.Column(havrakab_db.String(16), nullable=False)
    state   = havrakab_db.Column(havrakab_db.Integer, nullable=False)
    title   = havrakab_db.Column(havrakab_db.String(100), nullable=False)
    off     = havrakab_db.Column(havrakab_db.Boolean, default=False)
    off_price = havrakab_db.Column(havrakab_db.Integer, nullable=False)
    img_path = havrakab_db.Column(havrakab_db.String(248), nullable=False)
    description = havrakab_db.Column(havrakab_db.String(5000), nullable=False)
    whatsapp_text = havrakab_db.Column(havrakab_db.String, nullable=False)
    whatsapp_link = havrakab_db.Column(havrakab_db.String, nullable=False)
    phone = havrakab_db.Column(havrakab_db.String, nullable=False)



class ApiCards:

    @staticmethod
    def get_cards(source:bool = True, **kwargs) -> Union[Cards, list[Union[dict, Cards]]]:
        cards = Cards.query.filter_by(**kwargs)
        if source:
            return cards
        for card in cards:del card.__dict__["_sa_instance_state"]

        return cards