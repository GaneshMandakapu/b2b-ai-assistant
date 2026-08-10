def get_order_status(order_id: str) -> dict:
    """Mocks a HubSpot/ERP API call to fetch order status."""
    mock_database = {
        "ORD-12345": {"status": "Shipped", "tracking_link": "https://track.flaschenland.de/12345"},
        "ORD-99999": {"status": "Processing", "tracking_link": None}
    }
    
    if order_id in mock_database:
        return mock_database[order_id]
    return {"error": "Order not found in CRM"}
