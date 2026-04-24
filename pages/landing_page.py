from blocks.landing_blocks.advatages_block import AdvantagesBlock
from blocks.landing_blocks.faq_block import FAQBlock
from blocks.landing_blocks.how_it_works_block import HowItWorksBlock
from blocks.landing_blocks.main_block import MainBlock
from blocks.auth_block.auth_block import AuthBlock
from blocks.landing_blocks.prewiev_lots_block import PreviewLots
from blocks.landing_blocks.docs_block import DocsBlock
from pages.base_page import BasePage
from blocks.join_auction_block.join_form import JoinAuctionModal
from blocks.join_auction_block.join_form import CityModal
from blocks.join_auction_block.join_form import OfferModal

class LandingPage(BasePage):
    URL = "https://dev.mycar.kz/auction"
    def __init__(self, page):
        super().__init__(page)

        self.main_block = MainBlock(page)
        self.auth = AuthBlock(page)
        self.advantages = AdvantagesBlock(page)
        self.how_it_works = HowItWorksBlock(page)
        self.preview_lots = PreviewLots(page)
        self.docs = DocsBlock(page)
        self.faq = FAQBlock(page)
        self.auction_form = JoinAuctionModal(page)
        self.auction_form_cities = CityModal(page)
        self.auction_form_offer = OfferModal(page)

    def open(self):
        super().open(self.URL)