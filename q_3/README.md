@celery_app.task(bind=True, name="process_order_workflow")
def process_order_workflow(self, order_id: int):
    # Multi-stage order processing:
    # Stage 1: Validate order and inventory (20%)
    # Stage 2: Process payment (40%)
    # Stage 3: Notify restaurant (60%)
    # Stage 4: Assign delivery partner (80%)
    # Stage 5: Send confirmations (100%)

@celery_app.task(name="update_order_status")
def update_order_status(order_id: int, status: str, metadata: dict):
    # Real-time order status updates
    # Trigger notifications to customer and restaurant
    # Update delivery tracking