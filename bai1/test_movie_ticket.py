import pytest
from movie_ticket import calculate_ticket_price


class TestMovieTicket:


    # Test cases for rạp Beta
    def test_beta_9(self):
        assert calculate_ticket_price("Beta", 9) == 450

    def test_beta_10(self):
        assert calculate_ticket_price("Beta", 10) == 475

    def test_beta_19(self):
        assert calculate_ticket_price("Beta", 19) == 902.5

    def test_beta_20(self):
        assert calculate_ticket_price("Beta", 20) == 900

    def test_beta_49(self):
        assert calculate_ticket_price("Beta", 49) == 2205

    def test_beta_50(self):
        assert calculate_ticket_price("Beta", 50) == 2000

    # Test cases for Lotte
    def test_lotte_9(self):
        assert calculate_ticket_price("Lotte", 9) == 900

    def test_lotte_10(self):
        assert calculate_ticket_price("Lotte", 10) == 950

    def test_lotte_19(self):
        assert calculate_ticket_price("Lotte", 19) == 1805

    def test_lotte_20(self):
        assert calculate_ticket_price("Lotte", 20) == 1800

    def test_lotte_49(self):
        assert calculate_ticket_price("Lotte", 49) == 4410

    def test_lotte_50(self):
        assert calculate_ticket_price("Lotte", 50) == 4250

    # Test cases for CGV
    def test_cgv_9(self):
        assert calculate_ticket_price("CGV", 9) == 1800

    def test_cgv_10(self):
        assert calculate_ticket_price("CGV", 10) == 1900

    def test_cgv_19(self):
        assert calculate_ticket_price("CGV", 19) == 3610

    def test_cgv_20(self):
        assert calculate_ticket_price("CGV", 20) == 3600

    def test_cgv_49(self):
        assert calculate_ticket_price("CGV", 49) == 8820

    def test_cgv_50(self):
        assert calculate_ticket_price("CGV", 50) == 8500

    # Test cases invalid
    def test_invalid_cinema(self):
        assert calculate_ticket_price("Galaxy", 10) == "Invalid"

    def test_negative_quantity(self):
        assert calculate_ticket_price("Beta", -1) == "Invalid"

    def test_zero_quantity(self):
        assert calculate_ticket_price("Beta", 0) == "Invalid"

    def test_overflow_quantity(self):
        assert calculate_ticket_price("Beta", 150) == "Invalid"


# Test cases dựa trên bảng quyết định
class TestDecisionTable:

    def test_decision_table_beta_negative(self):
        assert calculate_ticket_price("Beta", -1) == "Invalid"

    def test_decision_table_beta_5(self):
        assert calculate_ticket_price("Beta", 5) == 250

    def test_decision_table_beta_15(self):
        assert calculate_ticket_price("Beta", 15) == 712.5

    def test_decision_table_beta_30(self):
        assert calculate_ticket_price("Beta", 30) == 1350

    def test_decision_table_beta_75(self):
        assert calculate_ticket_price("Beta", 75) == 3000

    def test_decision_table_lotte_negative(self):
        assert calculate_ticket_price("Lotte", -1) == "Invalid"

    def test_decision_table_lotte_5(self):
        assert calculate_ticket_price("Lotte", 5) == 500

    def test_decision_table_lotte_15(self):
        assert calculate_ticket_price("Lotte", 15) == 1425

    def test_decision_table_lotte_30(self):
        assert calculate_ticket_price("Lotte", 30) == 2700

    def test_decision_table_lotte_75(self):
        assert calculate_ticket_price("Lotte", 75) == 6375

    def test_decision_table_cgv_negative(self):
        assert calculate_ticket_price("CGV", -1) == "Invalid"

    def test_decision_table_cgv_5(self):
        assert calculate_ticket_price("CGV", 5) == 1000

    def test_decision_table_cgv_15(self):
        assert calculate_ticket_price("CGV", 15) == 2850

    def test_decision_table_cgv_30(self):
        assert calculate_ticket_price("CGV", 30) == 5400

    def test_decision_table_cgv_75(self):
        assert calculate_ticket_price("CGV", 75) == 12750


if __name__ == "__main__":
    pytest.main([__file__, "-v"])