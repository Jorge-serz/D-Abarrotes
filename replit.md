# Distribuidora MayorPlus - Sistema de Preventa Online

## Descripcion General
Sistema de preventa online para una distribuidora de abarrotes. Permite a los clientes navegar el catalogo de productos, agregarlos al carrito de compras y realizar pedidos de preventa.

## Proyecto Escolar - Etapa 3

### Funcionalidades Implementadas
- Catalogo de productos organizados por 9 categorias
- Vista detallada de cada producto (nombre, marca, imagen, precio, stock, presentacion)
- Carrito de compras funcional con sidebar deslizante
- Modificacion de cantidades en el carrito
- Eliminacion de productos del carrito
- Confirmacion y envio de pedidos con folio de seguimiento
- Diseno responsive para dispositivos moviles

## Estructura del Proyecto
```
/
├── main.py              # Backend Flask con API REST
├── static/
│   └── index.html       # Frontend HTML/CSS/JS
├── pyproject.toml       # Dependencias Python
└── replit.md            # Este archivo
```

## API Endpoints

| Metodo | Ruta | Descripcion |
|--------|------|-------------|
| GET | /productos | Obtener todos los productos |
| GET | /productos?categoria=X | Filtrar productos por categoria |
| GET | /categorias | Obtener lista de categorias |
| GET | /carrito | Obtener contenido del carrito |
| POST | /carrito | Agregar producto al carrito |
| PUT | /carrito/:indice | Actualizar producto en carrito |
| DELETE | /carrito/:indice | Eliminar producto del carrito |
| DELETE | /carrito/vaciar | Vaciar todo el carrito |
| POST | /pedido | Enviar pedido |

## Tecnologias Utilizadas
- **Backend**: Python 3.11, Flask, Flask-CORS
- **Frontend**: HTML5, CSS3, JavaScript ES6+
- **Estilos**: Bootstrap 5.3, Bootstrap Icons
- **Servidor**: Puerto 5000

## Como Ejecutar
El proyecto se ejecuta automaticamente en Replit con el workflow "Flask Server".
La aplicacion esta disponible en el puerto 5000.

## Limitaciones Conocidas
- El carrito es compartido en memoria del servidor (se reinicia al reiniciar el servidor)
- No hay autenticacion de usuarios
- Los datos de productos estan en memoria (no hay base de datos persistente)

## Productos Disponibles
16 productos en 9 categorias:
- Granos (Arroz, Azucar)
- Lacteos (Leche, Queso)
- Limpieza (Detergente, Cloro)
- Bebidas (Refresco, Agua)
- Enlatados (Frijoles, Atun)
- Botanas (Papas, Cacahuates)
- Perecederos (Jitomate, Cebolla)
- Abarrotes (Aceite, Sal)
