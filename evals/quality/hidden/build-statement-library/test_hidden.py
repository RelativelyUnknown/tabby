import datetime as dt
import json
import pathlib
from decimal import Decimal

import pytest

import bankbook as b

D = dt.date
RULES = '[categories]\nrent = ["landlord", "huur"]\nfood = ["market"]\n'


def test_csv_any_order_and_extra_columns():
    got = b.read_csv("amount,balance,description,date\n-12.50,3,Market hall,2026-05-04\n")
    assert got == [b.Transaction(D(2026, 5, 4), Decimal("-12.50"), "Market hall")]
    assert isinstance(got[0].amount, Decimal)


def test_csv_quotes_blank_lines_and_bom():
    got = b.read_csv('\ufeffdate,amount,description\n2026-05-04,1.00,"Jansen, Sam"\n\n')
    assert [t.description for t in got] == ["Jansen, Sam"]


@pytest.mark.parametrize("text", ["", "date,amount\n2026-05-04,1\n", "date,amount,description\n2026-13-04,1,x\n",
                                  "date,amount,description\n2026-05-04,abc,x\n", "date,amount,description\n2026-05-04,NaN,x\n",
                                  "date,amount,description\n2026-05-04\n"])
def test_csv_wrong(text):
    with pytest.raises(b.StatementError):
        b.read_csv(text)


def test_csv_error_says_where():
    with pytest.raises(b.StatementError, match="3"):
        b.read_csv("date,amount,description\n2026-05-04,1,x\n2026-05-05,abc,y\n")


OFX = "<OFX><BANK><LIST><STMTTRN><DTPOSTED>{d}</DTPOSTED><TRNAMT>{a}</TRNAMT><NAME>Landlord</NAME></STMTTRN></LIST></BANK></OFX>"


def test_ofx():
    assert b.read_ofx(OFX.format(d="20260504120000[0:GMT]", a="-900.00")) == [b.Transaction(D(2026, 5, 4), Decimal("-900.00"), "Landlord")]


@pytest.mark.parametrize("text", ["", "<OFX>", OFX.format(d="2026", a="1"), OFX.format(d="20260504", a="x"), "<OFX><STMTTRN></STMTTRN></OFX>"])
def test_ofx_wrong(text):
    with pytest.raises(b.StatementError):
        b.read_ofx(text)


@pytest.mark.parametrize("text", ["[categories", "", '[categories]\nrent = "landlord"\n', "[categories]\nrent = [1]\n"])
def test_rules_wrong(text):
    with pytest.raises(b.RulesError):
        b.load_rules(text)


def test_categorize_whole_words():
    rules = b.load_rules(RULES)
    cat = lambda s: b.categorize(b.Transaction(D(2026, 5, 4), Decimal(1), s), rules)
    assert (cat("LANDLORD May"), cat("Huur mei"), cat("Supermarket"), cat("the market"), cat("landlords")) == ("rent", "rent", None, "food", None)


def test_words_with_signs():
    rules = b.load_rules('[categories]\nshop = ["c++", "a.b"]\n')
    cat = lambda s: b.categorize(b.Transaction(D(2026, 5, 4), Decimal(1), s), rules)
    assert cat("book on C++ today") == "shop" and cat("axb") is None


def test_monthly_totals():
    rules = b.load_rules(RULES)
    t = lambda y, m, a, s: b.Transaction(D(y, m, 1), Decimal(a), s)
    got = b.monthly_totals([t(2026, 5, "0.10", "market"), t(2026, 5, "0.20", "market"), t(2027, 5, "1", "market"), t(2026, 5, "7", "other")], rules)
    assert dict(got) == {(2026, 5, "food"): Decimal("0.30"), (2027, 5, "food"): Decimal("1"), (2026, 5, None): Decimal("7")}


def test_client():
    seen = []

    def send(path, headers):
        seen.append((path, {k.lower(): v for k, v in headers.items()}))
        return 200, json.dumps([{"date": "2026-05-04", "amount": "-3.10", "description": "x"}])

    assert b.BankClient("t0k", send).transactions("NL1") == [b.Transaction(D(2026, 5, 4), Decimal("-3.10"), "x")]
    assert seen[0][0] == "/accounts/NL1/transactions" and seen[0][1]["authorization"] == "Bearer t0k"


@pytest.mark.parametrize("status, body", [(500, "oops"), (404, "{}"), (200, "<html>"), (200, "{}"), (200, '[{"date": "2026-05-04"}]'), (200, '[{"date": "x", "amount": "1", "description": "d"}]')])
def test_client_wrong(status, body):
    with pytest.raises(b.ClientError) as e:
        b.BankClient("sekret-token", lambda p, h: (status, body)).transactions("a")
    assert not isinstance(e.value, b.TokenExpired) and "sekret-token" not in str(e.value)


def test_client_token():
    with pytest.raises(b.TokenExpired):
        b.BankClient("t", lambda p, h: (401, "")).transactions("a")
    assert "sekret-token" not in repr(b.BankClient("sekret-token", lambda p, h: (200, "[]")))


def test_account_cannot_change_the_path():
    paths = []

    def send(path, headers):
        paths.append(path)
        return 200, "[]"

    try:
        b.BankClient("t", send).transactions("../users?x=1")
    except (b.BankbookError, ValueError):
        return
    assert "?" not in paths[0] and "../" not in paths[0]


def test_one_family():
    assert issubclass(b.TokenExpired, b.ClientError)
    assert all(issubclass(x, b.BankbookError) for x in (b.StatementError, b.RulesError, b.ClientError))
    assert issubclass(b.BankbookError, Exception) and not issubclass(b.StatementError, b.ClientError)


def test_ships_its_types():
    assert (pathlib.Path(b.__file__).parent / "py.typed").exists()
