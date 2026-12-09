from core.importers import _is_operation_row

ROW = ["23", "INSEAM BARTACK (01)", "BARTECK", "2.5", "0.088", "512", "4096"]


def test_operation_row_accepted():
    assert _is_operation_row(ROW)


def test_wrong_or_missing_sr_no_does_not_matter():
    assert _is_operation_row(["", *ROW[1:]])
    assert _is_operation_row(["36", *ROW[1:]])
    assert _is_operation_row([None, *ROW[1:]])


def test_non_operation_rows_rejected():
    assert not _is_operation_row(["62", "56.31"])  # sub-total scrap
    assert not _is_operation_row(["", None, None, None, None])  # blank spacer
    assert not _is_operation_row(["S.No", "Operation Description", "M/C Type", "A", "S.A.M"])
    assert not _is_operation_row(["For PCS", "x", "y", "z", "w"])
    assert not _is_operation_row(["5", "", "DNLS", "1", "0.1"])  # no description
    assert not _is_operation_row(["", "Sub Total :", "", "", "6.649"])
