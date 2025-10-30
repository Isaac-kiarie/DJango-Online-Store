from Store.models import Product


class Cart():
    def __init__(self, request):
        self.session = request.session

        # get the current session key if it exists 
        cart =  self.session.get('session_key')

        # If the user is new, no session key! Create One!
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {}

        # Make sure the cart is available on all the pages of the site
        self.cart = cart 

    def add(self, product, quantity):
        product_id = str(product.id)
        product_qty = str(quantity)

        # Logic
        if product_id in self.cart:
            pass
        else:
            #self.cart[product_id] = {'price' : str(product.price)}
            self.cart[product_id] = int(product_qty)

        self.session.modified = True

    def __len__(self):
        return len(self.cart)

    def get_prods(self):
        # Get ids from the cart.
        prods_id = self.cart.keys()
        # Use id to lookup products in the Id.
        products = Product.objects.filter(id__in=prods_id)
        # return the looked up Products 
        return products
    
    def get_quants(self):
        quantities = self.cart
        return quantities 
    
    def update(self, product, quantity):
        product_id = str(product)
        product_qty = int(quantity)

        # our cart looks like this {'4': 3, '5' : 3 }

        # Get our cart 
        get_cart = self.cart

        # Update Cart by finding it's position
        get_cart[product_id] = product_qty

        self.session.modified = True

        updated = self.cart
        return updated


