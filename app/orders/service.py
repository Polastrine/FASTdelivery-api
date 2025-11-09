class OrderService:
    
    def get_orders(self):
        return {"message": "List of orders"}
    
    def create_order(self, order_data):
        return {"message": "Order created", "order_data": order_data}