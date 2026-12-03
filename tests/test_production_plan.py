from bakery_ops.production_plan import RecipeBatch

def test_prices_a_bakery_batch():
    batch = RecipeBatch("Croissant de almendra", 24, 72000, 36000, 12000)
    assert batch.unit_price() == 7500.0
    assert batch.production_summary()["batch_revenue"] == 180000.0