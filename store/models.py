# la fimalidad de este codigo es crear un modelo de base de datos
# para una tienda online, donde se pueden crear productos, colecciones, promociones, clientes,
# ordenes de compra, items de orden, carritos de compra, items de carrito y
# direcciones de envio.
#product: representa un producto en la tienda
#collection: representa una coleccion de productos
#promotion: representa una promocion que se puede aplicar a un producto
#customer: representa un cliente de la tienda
#order: representa una orden de compra realizada por un cliente
#orderitem: representa un item de una orden de compra
#cart: representa un carrito de compra
#cartitem: representa un item de un carrito de compra
#address: representa una direccion de envio de un cliente
#y cada clase tiene sus atributos y relaciones con otras clases
###################################################################################################



from django.db import models

# Create your models here.

#estas clases representan los modelos de la base de datos
#cada clase representa una tabla en la base de datos
#cada atributo de la clase representa una columna en la tabla
#por ejemplo, la clase Promotion representa una tabla llamada promotion
#con las columnas description y discount

class Promotion(models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()


class Collection(models.Model):
    title = models.CharField(max_length=255)
    featured_product = models.ForeignKey('Product', on_delete=models.SET_NULL, null=True, related_name='+')

    #collection => product 





    #el titulo define el maximo de caracteres en 255
    #el campo de texto no tiene limite de caracteres 
    # porque es un campo de texto largo
    #el precio tiene un maximo de 6 digitos y 2 decimales
    #por ejemplo: 9999.99
    #el inventario es un campo entero que representa la cantidad de productos
    #la fecha de creacion se establece automaticamente al crear el producto
    #el campo collection es una clave foranea que hace referencia a la clase collection
    #on_delete=models.PROTECT significa que no se puede eliminar una coleccion
    #si hay productos asociados a esa coleccion
class Product(models.Model):
    title = models.CharField(max_length=255) 
    description = models.TextField()
    price= models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField()
    last_update = models.DateTimeField(auto_now=True)

    
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT,
    )
    #el campo promotion es una clave foranea que hace referencia a la clase Promotion
    #on_delete=models.SET_NULL significa que si se elimina una promocion
    #el campo promotion se establece en nulo
    #esto es util para evitar que se eliminen promociones con productos asociados
    #y asi no se pierda la relacion entre productos y promociones
    promotion = models.ManyToManyField(Promotion)


class Customer(models.Model):
    #el nombre, apellido, telefono tienen un maximo de 255 caracteres
    #el email es un campo unico que no se puede repetir
    #la fecha de nacimiento puede ser nula
    #no se necesita el campo id porque django lo crea automaticamente
    #utilizo choices para definir las opciones de membresia y sus valores para la base de datos
    #por ejemplo si elijo 'B' se guardara como 'B' en la base de datos
    #pero en la interfaz de usuario se mostrara como 'Bronze'
    #esto es util para mostrar opciones mas faciles para el usuario
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_GOLD = 'G'

    MEMBERSHIP_CHOICES = [
        (MEMBERSHIP_BRONZE, 'Bronze'),
        (MEMBERSHIP_SILVER, 'Silver'),
        (MEMBERSHIP_GOLD, 'Gold'),
    ]
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=255)
    birth_date = models.DateField(null=True)
    membership = models.CharField(max_length=1,choices=MEMBERSHIP_CHOICES, default=MEMBERSHIP_BRONZE)

#esta clase representa una orden de compra y tiene un estado de pago
class Order(models.Model):
    #lo mismo sucede aca con el estado de pago
    #se define un estado de pago con 3 opciones
    #pendiente, completado y fallido
    #cada opcion tiene un valor y una descripcion
    #por ejemplo si elijo 'P' se guardara como 'P' en la database
    #pero en la interfaz de usuario se mostrara como 'Pending'
    PAYMENT_STATUS_PENDING = 'P'
    PAYMENT_STATUS_COMPLETE = 'C'
    PAYMENT_STATUS_FAILED = 'F'
    PAYMENT_STATUS_CHOICES = [
        (PAYMENT_STATUS_PENDING, 'Pending'),
        (PAYMENT_STATUS_COMPLETE, 'Complete'),
        (PAYMENT_STATUS_FAILED, 'Failed'),
    ]
    #placed_at es un campo de fecha y hora que se establece automaticamente al crear la orden
    #payment_status es un campo de texto que representa el estado de pago
    #se define con las opciones de estado de pago
    placed_at = models.DateTimeField(auto_now_add=True)
    payment_status = models.CharField(
        max_length=1, choices=PAYMENT_STATUS_CHOICES, default=PAYMENT_STATUS_PENDING)
    #el campo customer es una clave foranea que hace referencia a la clase Customer
    #on_delete=models.PROTECT significa que no se puede eliminar un cliente
    #si hay ordenes asociadas a ese cliente
    #esto es util para evitar que se eliminen clientes con ordenes pendientes
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,)
    ###################################################################################################
    ##esta clase representa un item de la orden de compra
    #tiene una relacion de muchos a uno con la clase Order
    #es decir, una orden puede tener muchos items
    #y un item pertenece a una sola orden
    #tiene una relacion de muchos a uno con la clase Product
    #es decir, un producto puede estar en muchos items
    #y un item pertenece a un solo producto

    #el campo order es una clave foranea que hace referencia a la clase Order
    #on_delete=models.CASCADE significa que si se elimina la orden
    #se eliminan todos los items asociados a esa orden
    #el campo product es una clave foranea que hace referencia a la clase Product
    #on_delete=models.PROTECT significa que no se puede eliminar un producto
    #si hay items asociados a ese producto
    #tiene un campo quantity que representa la cantidad de productos en el item
    #positiveintegerfield significa que solo se permiten numeros enteros positivos
    #tiene un campo unit_price que representa el precio unitario del producto en el item
    #el precio unitario se guarda en la base de datos como un decimal con 6 digits y 2 decimales
    #por ejemplo: 9999.99
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=6, decimal_places=2)


    #el campo created_at es un campo de fecha y hora que se establece automaticamente al crear el carrito
class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)


    #el campo cart es una clave foranea que hace referencia a la clase cart
    #on_delete=models.CASCADE significa que si se elimina el carrito
    #se eliminan todos los items asociados a ese carrito
    #el campo product es una clave foranea que hace referencia a la clase Product
    #on_delete=models.PROTECT significa que no se puede eliminar un producto
    #si hay items asociados a ese producto
class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()





    #foreign key es una relacion de uno a muchos
    #una direccion pertenece a un cliente
    #y un cliente puede tener muchas direcciones
    #ond_delete=models.CASCADE significa que si se elimina el cliente
    #se eliminan todas las direcciones asociadas a ese cliente
class Address(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    customer = models.ForeignKey(
        Customer, on_delete=models.CASCADE)
