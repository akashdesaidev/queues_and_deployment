@celery_app.task(bind=True, name="analyze_menu_performance")
def analyze_menu_performance(self, restaurant_id: int, date_range: dict):
    # Multi-step analysis:
    # Step 1: Gather menu item data (25%)
    # Step 2: Calculate popularity metrics (50%)
    # Step 3: Generate pricing recommendations (75%)
    # Step 4: Create performance report (100%)